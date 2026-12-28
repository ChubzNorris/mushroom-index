# -*- coding: utf-8 -*-
"""Admission control for /api/identify: rate limits, concurrency, AI budget.

Everything here runs offline. The endpoint tests use the in-process server and
a stubbed transport, so no test makes a real API call or needs a real key.
"""
import http.client
import json
import os
import sys
import threading
import time
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from support import ROOT, InProcessServerTestCase  # noqa: E402

import app  # noqa: E402

IMAGE = os.path.join(ROOT, "images", "amanita-muscaria.jpg")
DUMMY_KEY = "test-key-not-real"


def gemini_reply(matches):
    return {"candidates": [{"content": {"parts": [
        {"text": json.dumps({"matches": matches})}]}}]}


class _FakeResponse:
    def __init__(self, payload):
        self._payload = json.dumps(payload).encode("utf-8")

    def read(self):
        return self._payload

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


class FakeHandler:
    """Just the parts of BaseHTTPRequestHandler that the key helper reads."""

    def __init__(self, headers=None, peer=("203.0.113.9", 51234)):
        self.headers = headers or {}
        self.client_address = peer


class ClientKey(unittest.TestCase):
    """Which address a request is metered against, and what is not trusted."""

    def test_x_real_ip_is_used_when_present(self):
        handler = FakeHandler({"X-Real-IP": "9.9.9.9",
                               "X-Forwarded-For": "1.2.3.4"})
        self.assertEqual("9.9.9.9", app._identify_client_key(handler))

    def test_cf_connecting_ip_is_used_when_no_x_real_ip(self):
        handler = FakeHandler({"CF-Connecting-IP": "9.9.9.9"})
        self.assertEqual("9.9.9.9", app._identify_client_key(handler))

    def test_forwarded_for_is_ignored_by_default(self):
        """It is client input unless something appends to it, so by default it
        is not an identity at all: every visitor shares the peer's allowance."""
        for value in ("1.2.3.4", "1.2.3.4, 9.9.9.9"):
            with self.subTest(forwarded_for=value):
                handler = FakeHandler({"X-Forwarded-For": value})
                self.assertEqual("203.0.113.9", app._identify_client_key(handler))

    def test_cycling_forwarded_for_does_not_buy_fresh_allowances(self):
        """The reported failure mode: a client varies its own X-Forwarded-For to
        get a new allowance on every request."""
        keys = {app._identify_client_key(FakeHandler({"X-Forwarded-For": ip}))
                for ip in ("1.1.1.1", "2.2.2.2", "3.3.3.3")}
        self.assertEqual({"203.0.113.9"}, keys)

    def test_forwarded_for_is_used_when_explicitly_trusted(self):
        saved = app.IDENTIFY_TRUST_FORWARDED_FOR
        app.IDENTIFY_TRUST_FORWARDED_FOR = True
        self.addCleanup(lambda: setattr(app, "IDENTIFY_TRUST_FORWARDED_FOR", saved))
        # Only the hop nearest to us, i.e. the one a proxy appended.
        handler = FakeHandler({"X-Forwarded-For": "1.2.3.4, 9.9.9.9"})
        self.assertEqual("9.9.9.9", app._identify_client_key(handler))
        # And still never the caller-supplied left-most entry.
        a = FakeHandler({"X-Forwarded-For": "1.1.1.1, 9.9.9.9"})
        b = FakeHandler({"X-Forwarded-For": "2.2.2.2, 9.9.9.9"})
        self.assertEqual(app._identify_client_key(a), app._identify_client_key(b))
        # X-Real-IP still wins when both are present.
        both = FakeHandler({"X-Real-IP": "8.8.8.8", "X-Forwarded-For": "1.2.3.4"})
        self.assertEqual("8.8.8.8", app._identify_client_key(both))

    def test_a_forged_forwarded_for_is_ignored_when_x_real_ip_is_set(self):
        a = FakeHandler({"X-Real-IP": "9.9.9.9", "X-Forwarded-For": "1.1.1.1"})
        b = FakeHandler({"X-Real-IP": "9.9.9.9", "X-Forwarded-For": "2.2.2.2"})
        self.assertEqual(app._identify_client_key(a), app._identify_client_key(b))

    def test_unparseable_headers_fall_back_to_the_socket_peer(self):
        for bad in ("not-an-ip", "999.999.999.999", "9.9.9.9:8080",
                    "9.9.9.9,10.0.0.1", "<script>", "", "   "):
            with self.subTest(value=bad):
                handler = FakeHandler({"X-Real-IP": bad})
                self.assertEqual("203.0.113.9", app._identify_client_key(handler))

    def test_an_over_long_header_is_not_an_address(self):
        handler = FakeHandler({"X-Real-IP": "9.9.9.9" + "0" * 60})
        self.assertEqual("203.0.113.9", app._identify_client_key(handler))

    def test_ipv4_mapped_ipv6_shares_the_ipv4_bucket(self):
        self.assertEqual(app._clean_ip("1.2.3.4"), app._clean_ip("::ffff:1.2.3.4"))
        self.assertEqual("1.2.3.4", app._clean_ip("1.2.3.4"))

    def test_no_headers_at_all_uses_the_peer(self):
        self.assertEqual("203.0.113.9", app._identify_client_key(FakeHandler()))

    def test_headers_are_ignored_when_proxy_trust_is_off(self):
        saved = app.IDENTIFY_TRUST_PROXY_HEADERS
        app.IDENTIFY_TRUST_PROXY_HEADERS = False
        self.addCleanup(lambda: setattr(app, "IDENTIFY_TRUST_PROXY_HEADERS", saved))
        handler = FakeHandler({"X-Real-IP": "9.9.9.9"})
        self.assertEqual("203.0.113.9", app._identify_client_key(handler))


class EnvConfig(unittest.TestCase):
    """Safe defaults, and bad configuration never breaks startup."""

    def test_bad_values_fall_back_to_the_default(self):
        os.environ["IDENTIFY_RATE_PER_MIN"] = "banana"
        try:
            self.assertEqual(5, app._env_int("IDENTIFY_RATE_PER_MIN", 5))
        finally:
            os.environ.pop("IDENTIFY_RATE_PER_MIN")

    def test_negative_values_are_floored_at_zero(self):
        os.environ["X_TEST_INT"] = "-3"
        try:
            self.assertEqual(0, app._env_int("X_TEST_INT", 7))
            self.assertEqual(0, app._env_int("X_TEST_INT", 7, high=4))
        finally:
            os.environ.pop("X_TEST_INT")

    def test_absurdly_large_values_are_clamped(self):
        os.environ["X_TEST_INT"] = "99"
        try:
            self.assertEqual(4, app._env_int("X_TEST_INT", 7, high=4))
        finally:
            os.environ.pop("X_TEST_INT")

    def test_a_clamped_concurrency_never_becomes_zero(self):
        os.environ["X_TEST_SLOTS"] = "0"
        try:
            self.assertEqual(1, app._env_int("X_TEST_SLOTS", 2, low=1))
        finally:
            os.environ.pop("X_TEST_SLOTS")

    def test_the_shipped_defaults_are_the_documented_ones(self):
        for name, expected in (("IDENTIFY_RATE_PER_MIN", 5),
                               ("IDENTIFY_RATE_PER_HOUR", 30),
                               ("IDENTIFY_MAX_CONCURRENT", 2),
                               ("IDENTIFY_DAILY_AI_BUDGET", 300)):
            with self.subTest(name=name):
                os.environ.pop(name, None)
                self.assertEqual(expected, app._env_int(name, expected))


class ClientWindows(unittest.TestCase):
    """The sliding-window limiter itself."""

    def test_the_burst_is_allowed_then_refused(self):
        w = app._ClientWindows(((60, 2),))
        self.assertEqual(0, w.retry_after("a", 1000.0))
        self.assertEqual(0, w.retry_after("a", 1000.1))
        self.assertGreater(w.retry_after("a", 1000.2), 0)

    def test_the_wait_counts_down_and_the_window_recovers(self):
        w = app._ClientWindows(((60, 1),))
        w.retry_after("a", 1000.0)
        wait = w.retry_after("a", 1030.0)
        self.assertEqual(31, wait)                      # 30s left, rounded up
        self.assertEqual(0, w.retry_after("a", 1061.0))  # window has passed

    def test_clients_have_independent_allowances(self):
        w = app._ClientWindows(((60, 1),))
        self.assertEqual(0, w.retry_after("a", 1000.0))
        self.assertGreater(w.retry_after("a", 1000.0), 0)
        self.assertEqual(0, w.retry_after("b", 1000.0))

    def test_the_hour_window_catches_a_slow_burst(self):
        w = app._ClientWindows(((60, 3), (3600, 4)))
        for i in range(4):
            self.assertEqual(0, w.retry_after("a", 1000.0 + i * 61))
        self.assertGreater(w.retry_after("a", 1000.0 + 5 * 61), 0)

    def test_a_zero_window_is_disabled(self):
        w = app._ClientWindows(((60, 0),))
        for i in range(50):
            self.assertEqual(0, w.retry_after("a", 1000.0 + i))

    def test_all_windows_disabled_never_refuses(self):
        w = app._ClientWindows(((60, 0), (3600, 0)))
        for i in range(20):
            self.assertEqual(0, w.retry_after("a", 1000.0 + i))

    def test_the_key_table_is_bounded(self):
        w = app._ClientWindows(((60, 1),), max_keys=4)
        for i in range(50):
            w.retry_after("client-%d" % i, 1000.0 + i)
        self.assertLessEqual(len(w._hits), 4)

    def test_refused_requests_are_not_counted(self):
        """A blocked client must not push its own window further out."""
        w = app._ClientWindows(((60, 1),))
        w.retry_after("a", 1000.0)
        first_wait = w.retry_after("a", 1010.0)
        for t in (1011.0, 1012.0, 1020.0):
            w.retry_after("a", t)
        self.assertLessEqual(w.retry_after("a", 1059.0), first_wait)


class DailyBudget(unittest.TestCase):
    """The paid-call budget, including its documented limits."""

    def test_calls_are_allowed_until_the_limit(self):
        b = app._DailyBudget(2)
        self.assertTrue(b.spend())
        self.assertTrue(b.spend())
        self.assertFalse(b.spend())
        self.assertEqual(0, b.remaining())

    def test_a_zero_budget_refuses_every_ai_call(self):
        b = app._DailyBudget(0)
        self.assertFalse(b.spend())
        self.assertEqual(0, b.remaining())

    def test_the_counter_resets_at_the_utc_day_boundary(self):
        now = [1_000_000.0]
        b = app._DailyBudget(1, clock=lambda: now[0])
        self.assertTrue(b.spend())
        self.assertFalse(b.spend())
        now[0] += 24 * 3600            # next UTC day
        self.assertTrue(b.spend())

    def test_remaining_reflects_a_new_day_without_spending(self):
        now = [1_000_000.0]
        b = app._DailyBudget(3, clock=lambda: now[0])
        b.spend()
        self.assertEqual(2, b.remaining())
        now[0] += 24 * 3600
        self.assertEqual(3, b.remaining())

    def test_the_counter_is_process_local_and_a_restart_clears_it(self):
        """Documented limit: a redeploy starts from a full budget again."""
        first = app._DailyBudget(1)
        self.assertTrue(first.spend())
        self.assertFalse(first.spend())
        restarted = app._DailyBudget(1)      # what a new process looks like
        self.assertTrue(restarted.spend())


class IdentifyEndpoint(InProcessServerTestCase):
    """The real handler, metered, with the upstream transport stubbed."""

    def setUp(self):
        # A handler releases its slot in a finally block, i.e. after the
        # response has been written, so a client can see a reply while the
        # handler is still running. Settle the server first: otherwise a
        # finishing handler returns a permit mid-test and the count drifts.
        self.drain()
        # Only the windows and the budget are swapped: nothing "releases" those.
        # The semaphore stays the module-level object, because a handler's
        # finally block releases whatever IDENTIFY_SLOTS points at when it runs.
        self._saved = (app.IDENTIFY_WINDOWS, app.IDENTIFY_AI_BUDGET)
        app.IDENTIFY_WINDOWS = app._ClientWindows(((60, 2), (3600, 2)))
        app.IDENTIFY_AI_BUDGET = app._DailyBudget(0)
        self.addCleanup(self._restore)
        self.real_urlopen = app._urlreq.urlopen
        self.requests = []
        app._urlreq.urlopen = self._stub
        self.addCleanup(lambda: setattr(app._urlreq, "urlopen", self.real_urlopen))
        self.saved_key = os.environ.get("GEMINI_API_KEY")
        os.environ["GEMINI_API_KEY"] = DUMMY_KEY
        self.addCleanup(self._restore_key)

    def _restore(self):
        app.IDENTIFY_WINDOWS, app.IDENTIFY_AI_BUDGET = self._saved

    def drain(self, timeout=10.0):
        """Wait until no handler is between acquiring and releasing a slot."""
        sem = app.IDENTIFY_SLOTS
        deadline = time.time() + timeout
        while time.time() < deadline:
            if getattr(sem, "_value", 1) >= getattr(sem, "_initial_value", 1):
                return
            time.sleep(0.02)
        self.fail("handlers did not release their slots within %.0fs" % timeout)

    def _restore_key(self):
        if self.saved_key is None:
            os.environ.pop("GEMINI_API_KEY", None)
        else:
            os.environ["GEMINI_API_KEY"] = self.saved_key

    def _stub(self, request, *a, **kw):
        self.requests.append(request)
        return _FakeResponse(gemini_reply([
            {"id": "amanita-muscaria", "confidence": 0.9, "reasoning": "stub"},
        ]))

    def photo_body(self):
        with open(IMAGE, "rb") as fh:
            blob = fh.read()
        return self.multipart([("images", "photo.jpg", blob)])

    def raw_post(self, body=None, boundary="----test", headers=None,
                 send_body=True, timeout=10):
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=timeout)
        self.addCleanup(conn.close)
        conn.putrequest("POST", "/api/identify")
        conn.putheader("Content-Type", "multipart/form-data; boundary=" + boundary)
        conn.putheader("Content-Length", str(len(body) if send_body else 50_000_000))
        for name, value in (headers or {}).items():
            conn.putheader(name, value)
        conn.endheaders()
        if send_body:
            conn.send(body)
        resp = conn.getresponse()
        return resp.status, dict(resp.getheaders()), resp.read()

    # -- the limits themselves -------------------------------------------
    def test_the_burst_limit_returns_429_with_json_and_retry_after(self):
        body, boundary = self.photo_body()
        first = self.raw_post(body, boundary)
        self.assertEqual(200, first[0])
        self.assertEqual(200, self.raw_post(body, boundary)[0])
        status, headers, raw = self.raw_post(body, boundary)
        self.assertEqual(429, status)
        payload = json.loads(raw)
        self.assertIn("error", payload)
        self.assertGreaterEqual(payload["retry_after"], 1)
        self.assertEqual(str(payload["retry_after"]), headers.get("Retry-After"))
        self.assertEqual("no-store", headers.get("Cache-Control"))
        self.assertTrue(headers.get("Content-Type", "").startswith("application/json"))

    def test_a_refused_request_never_reads_the_body(self):
        """Content-Length says 50MB and nothing is sent. If the handler read the
        body first this would block until the socket timed out, so a prompt 429
        is the proof that the check happens before the read."""
        body, boundary = self.photo_body()
        self.raw_post(body, boundary)
        self.raw_post(body, boundary)          # spend the allowance
        started = time.time()
        status, _, _ = self.raw_post(None, boundary, send_body=False, timeout=5)
        self.assertEqual(429, status)
        self.assertLess(time.time() - started, 4.0)

    def test_a_forged_forwarded_for_does_not_get_a_fresh_allowance(self):
        body, boundary = self.photo_body()
        for _ in range(2):
            self.raw_post(body, boundary, {"X-Real-IP": "9.9.9.9"})
        status, _, _ = self.raw_post(body, boundary, {
            "X-Real-IP": "9.9.9.9",
            "X-Forwarded-For": "1.2.3.4, 5.6.7.8",
        })
        self.assertEqual(429, status, "a forged X-Forwarded-For bought a bucket")
        status, _, _ = self.raw_post(body, boundary, {"X-Real-IP": "8.8.8.8"})
        self.assertEqual(200, status, "a different client should have its own allowance")

    def test_a_client_cannot_evade_the_limit_by_cycling_forwarded_for(self):
        body, boundary = self.photo_body()
        for ip in ("1.1.1.1", "2.2.2.2", "3.3.3.3"):
            self.raw_post(body, boundary, {"X-Forwarded-For": ip})
        status, _, _ = self.raw_post(body, boundary, {"X-Forwarded-For": "4.4.4.4"})
        self.assertEqual(429, status,
                         "cycling X-Forwarded-For bought fresh allowances")

    def test_a_full_concurrency_slot_returns_429_and_then_recovers(self):
        self.drain()
        permits = app.IDENTIFY_SLOTS._initial_value
        for _ in range(permits):          # every slot busy
            app.IDENTIFY_SLOTS.acquire()
        body, boundary = self.photo_body()
        status, headers, raw = self.raw_post(body, boundary)
        self.assertEqual(429, status)
        self.assertEqual("1", headers.get("Retry-After"))
        self.assertIn("busy", json.loads(raw)["error"].lower())
        for _ in range(permits):
            app.IDENTIFY_SLOTS.release()
        self.assertEqual(200, self.raw_post(body, boundary)[0],
                         "the slot was not released")

    def test_the_slot_is_released_after_a_bad_request(self):
        """A rejected upload must not leak a slot."""
        body, boundary = self.multipart([("images", "x.txt", b"not an image")])
        self.assertEqual(400, self.raw_post(body, boundary)[0])
        with open(IMAGE, "rb") as fh:
            good = self.multipart([("images", "photo.jpg", fh.read())])
        self.assertEqual(200, self.raw_post(good[0], good[1])[0])

    # -- the paid path ----------------------------------------------------
    def test_an_exhausted_ai_budget_uses_the_local_matcher_and_calls_nothing(self):
        app.IDENTIFY_AI_BUDGET = app._DailyBudget(0)
        body, boundary = self.photo_body()
        status, _, raw = self.raw_post(body, boundary)
        self.assertEqual(200, status)
        payload = json.loads(raw)
        self.assertEqual("local", payload["method"])
        self.assertEqual(8, len(payload["results"]))
        self.assertEqual([], self.requests, "a paid call was made with no budget")

    def test_a_healthy_budget_uses_the_ai_path(self):
        app.IDENTIFY_AI_BUDGET = app._DailyBudget(5)
        body, boundary = self.photo_body()
        status, _, raw = self.raw_post(body, boundary)
        self.assertEqual(200, status)
        payload = json.loads(raw)
        self.assertEqual("ai", payload["method"])
        self.assertGreaterEqual(len(self.requests), 1)
        self.assertLessEqual(len(self.requests), 3, "more upstream calls than expected")
        self.assertEqual(4, app.IDENTIFY_AI_BUDGET.remaining())

    def test_the_budget_is_spent_once_per_request_not_per_photo(self):
        app.IDENTIFY_AI_BUDGET = app._DailyBudget(5)
        with open(IMAGE, "rb") as fh:
            blob = fh.read()
        body, _ = self.multipart([("images", "a.jpg", blob),
                                  ("images", "b.jpg", blob),
                                  ("angles", None, "cap"),
                                  ("angles", None, "gills")])
        self.assertEqual(200, self.raw_post(body)[0])
        self.assertEqual(4, app.IDENTIFY_AI_BUDGET.remaining())

    # -- unchanged behaviour ----------------------------------------------
    def test_a_normal_identification_still_returns_the_full_payload(self):
        body, boundary = self.photo_body()
        status, _, raw = self.raw_post(body, boundary)
        self.assertEqual(200, status)
        payload = json.loads(raw)
        for key in ("results", "questions", "method", "photo_count"):
            self.assertIn(key, payload)
        self.assertEqual(1, payload["photo_count"])
        for key in ("id", "name", "scientific_name", "edibility", "similarity"):
            self.assertIn(key, payload["results"][0])

    def test_a_bad_upload_is_still_a_400_not_a_429(self):
        body, boundary = self.multipart([("images", "x.txt", b"nope")])
        self.assertEqual(400, self.raw_post(body, boundary)[0])

    def test_a_missing_content_type_is_still_a_400(self):
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=10)
        self.addCleanup(conn.close)
        conn.putrequest("POST", "/api/identify")
        conn.putheader("Content-Length", "0")
        conn.endheaders()
        self.assertEqual(400, conn.getresponse().status)


if __name__ == "__main__":
    unittest.main()
