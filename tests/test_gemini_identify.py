# -*- coding: utf-8 -*-
"""The Gemini identification path, exercised with a stubbed transport.

No test here makes a real API call or needs a real key: the key is a dummy and
urllib is replaced, so credits cannot be consumed. What is covered: the prompt
built for angle-labelled uploads, catalog-only filtering, the same-angle
refinement pass (including its failure path), malformed/unexpected responses,
and the endpoint's fallback to the local matcher.
"""
import json
import os
import re
import sys
import unittest
import urllib.error

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from support import ROOT, InProcessServerTestCase  # noqa: E402

import app  # noqa: E402

IMAGE = os.path.join(ROOT, "images", "amanita-muscaria.jpg")
SECOND_IMAGE = os.path.join(ROOT, "images", "amanita-phalloides.jpg")
DUMMY_KEY = "test-key-not-real"


def gemini_reply(matches):
    """A response in the shape the Gemini API returns."""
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


class StubbedTransport(unittest.TestCase):
    """Stubs urllib for the AI path; every test asserts nothing hit a socket."""

    def setUp(self):
        self.real_urlopen = app._urlreq.urlopen
        self.requests = []
        self.saved_key = os.environ.get("GEMINI_API_KEY")
        os.environ["GEMINI_API_KEY"] = DUMMY_KEY
        self.addCleanup(self._restore)

    def _restore(self):
        app._urlreq.urlopen = self.real_urlopen
        if self.saved_key is None:
            os.environ.pop("GEMINI_API_KEY", None)
        else:
            os.environ["GEMINI_API_KEY"] = self.saved_key

    def stub(self, payload=None, raise_exc=None):
        def fake_urlopen(req, timeout=None):
            self.requests.append(req)
            if raise_exc is not None:
                raise raise_exc
            return _FakeResponse(payload)
        app._urlreq.urlopen = fake_urlopen
        return fake_urlopen

    def sent_body(self, index=0):
        return json.loads(self.requests[index].data.decode("utf-8"))


class PromptAndParsing(StubbedTransport):
    def test_a_missing_key_is_an_error_and_no_request_is_made(self):
        os.environ.pop("GEMINI_API_KEY", None)
        with self.assertRaises(RuntimeError) as ctx:
            app.identify_by_photo_ai([IMAGE])
        self.assertIn("GEMINI_API_KEY not set", str(ctx.exception))
        self.assertEqual([], self.requests)

    def test_angle_labels_are_put_in_the_prompt(self):
        self.stub(gemini_reply([{"id": "amanita-muscaria", "confidence": 0.8,
                                 "reasoning": "red cap, white gills"}]))
        results = app.identify_by_photo_ai([IMAGE, SECOND_IMAGE], angles=["gills", "cap"])

        self.assertEqual(1, len(self.requests), "one request per first pass")
        parts = self.sent_body()["contents"][0]["parts"]
        texts = [p["text"] for p in parts if "text" in p]
        labels = [x for x in texts if x.startswith("Next photo shows: ")]
        self.assertEqual(["Next photo shows: gills or pores underneath",
                          "Next photo shows: cap from above"], labels)
        self.assertEqual(2, sum(1 for p in parts if "inline_data" in p))
        self.assertEqual(["amanita-muscaria"], [r["id"] for r in results])
        self.assertAlmostEqual(0.8, results[0]["confidence"])

    def test_unlabelled_photos_send_no_angle_line(self):
        self.stub(gemini_reply([{"id": "amanita-muscaria", "confidence": 0.5,
                                 "reasoning": "cap only"}]))
        app.identify_by_photo_ai([IMAGE], angles=[None])
        texts = [p["text"] for p in self.sent_body()["contents"][0]["parts"] if "text" in p]
        self.assertNotIn("Next photo shows", " ".join(texts))

    def test_ids_outside_the_catalog_are_dropped(self):
        self.stub(gemini_reply([
            {"id": "amanita-muscaria", "confidence": 0.7, "reasoning": "plausible"},
            {"id": "not-a-species-at-all", "confidence": 0.99, "reasoning": "invented"},
        ]))
        results = app.identify_by_photo_ai([IMAGE])
        self.assertEqual(["amanita-muscaria"], [r["id"] for r in results])

    def test_an_empty_match_list_is_returned_as_empty(self):
        self.stub(gemini_reply([]))
        self.assertEqual([], app.identify_by_photo_ai([IMAGE]))

    def test_http_error_becomes_a_runtime_error(self):
        err = urllib.error.HTTPError("http://x", 429, "rate limited", {}, None)
        err.read = lambda: b'{"error": "quota"}'
        self.stub(raise_exc=err)
        with self.assertRaises(RuntimeError) as ctx:
            app.identify_by_photo_ai([IMAGE])
        self.assertIn("Gemini HTTP 429", str(ctx.exception))
        self.assertEqual(1, len(self.requests))

    def test_malformed_body_raises(self):
        self.stub({"candidates": []})
        with self.assertRaises(RuntimeError) as ctx:
            app.identify_by_photo_ai([IMAGE])
        self.assertIn("Unexpected Gemini response shape", str(ctx.exception))

    def test_non_json_answer_raises(self):
        self.stub({"candidates": [{"content": {"parts": [{"text": "I think it is a mushroom"}]}}]})
        with self.assertRaises(RuntimeError):
            app.identify_by_photo_ai([IMAGE])

    def test_refine_with_no_matches_is_empty(self):
        self.assertEqual({}, app._refine_same_angle([], [IMAGE], ["gills"]))


class SameAngleRefinement(StubbedTransport):
    MATCHES = [{"id": "amanita-muscaria", "name": "Fly Agaric",
                "scientific_name": "Amanita muscaria", "edibility": "poisonous",
                "confidence": 0.6, "reasoning": "first pass"}]

    def setUp(self):
        super().setUp()
        self._real_refine = app._refine_same_angle

    def test_refinement_blends_scores_and_flags_the_result(self):
        self.stub(gemini_reply(self.MATCHES))
        app._refine_same_angle = lambda *a, **k: {"amanita-muscaria": (0.9, "gills match")}
        self.addCleanup(lambda: setattr(app, "_refine_same_angle", self._real_refine))
        results = app.identify_by_photo_ai([IMAGE], angles=["gills"])
        self.assertTrue(results[0]["same_angle"])
        self.assertEqual("gills match", results[0]["reasoning"])
        self.assertAlmostEqual(round((0.6 + 2 * 0.9) / 3, 3), results[0]["confidence"], places=3)

    def test_a_failed_refinement_keeps_the_first_pass(self):
        self.stub(gemini_reply(self.MATCHES))

        def boom(*a, **k):
            raise RuntimeError("second look unavailable")
        app._refine_same_angle = boom
        self.addCleanup(lambda: setattr(app, "_refine_same_angle", self._real_refine))
        results = app.identify_by_photo_ai([IMAGE], angles=["gills"])
        self.assertEqual(1, len(results))
        self.assertAlmostEqual(0.6, results[0]["confidence"])
        self.assertNotIn("same_angle", results[0])

    def test_refinement_is_skipped_when_nothing_is_labelled(self):
        self.stub(gemini_reply(self.MATCHES))

        def must_not_be_called(*a, **k):
            raise AssertionError("refinement ran with no angle labels")
        app._refine_same_angle = must_not_be_called
        self.addCleanup(lambda: setattr(app, "_refine_same_angle", self._real_refine))
        results = app.identify_by_photo_ai([IMAGE])          # no angles at all
        self.assertEqual(["amanita-muscaria"], [r["id"] for r in results])

    def test_no_reference_photos_means_no_second_request(self):
        # ANGLE_PHOTOS is empty in this checkout, so refine is a no-op.
        self.assertEqual({}, app._refine_same_angle(self.MATCHES, [IMAGE], ["gills"]))
        self.assertEqual([], self.requests)

    def test_with_reference_photos_the_same_angle_is_sent_for_comparison(self):
        saved = app.ANGLE_PHOTOS
        app.ANGLE_PHOTOS = {"amanita-muscaria": {"gills": {"file": "amanita-muscaria.jpg"}}}
        self.addCleanup(lambda: setattr(app, "ANGLE_PHOTOS", saved))
        self.stub(gemini_reply([{"id": "amanita-muscaria", "confidence": 0.95,
                                 "reasoning": "gill spacing matches"}]))
        out = app._refine_same_angle(self.MATCHES, [IMAGE], ["gills"])
        self.assertEqual(1, len(self.requests))
        texts = [p["text"] for p in self.sent_body()["contents"][0]["parts"] if "text" in p]
        body = " ".join(texts)
        self.assertIn("UPLOAD, angle: gills or pores underneath", body)
        self.assertIn("REFERENCE id=amanita-muscaria, angle: gills or pores underneath", body)
        self.assertEqual({"amanita-muscaria": (0.95, "gill spacing matches")}, out)

    FIVE = ("amanita-muscaria", "amanita-phalloides", "amanita-bisporigera",
            "amanita-caesarea", "amanita-virosa")
    ALL_ANGLES = ("cap", "gills", "stem", "base")

    def candidates(self, ids=None):
        return [{"id": i, "name": i, "scientific_name": "", "edibility": "edible"}
                for i in (ids or self.FIVE)]

    def angle_photos(self, ids, angles=None):
        angles = angles or self.ALL_ANGLES
        return {i: {a: {"file": "amanita-muscaria.jpg"} for a in angles} for i in ids}

    def reference_ids(self):
        """The candidate ids whose reference photos went into the request."""
        texts = " ".join(p["text"] for p in self.sent_body()["contents"][0]["parts"]
                         if "text" in p)
        return re.findall(r"REFERENCE id=([a-z0-9-]+), angle:", texts)

    def test_the_reference_budget_is_shared_across_candidates(self):
        """Five candidates, four angles each, twelve slots. Taking references in
        candidate order gave the first three candidates all twelve and left the
        last two with no same-angle comparison."""
        saved = app.ANGLE_PHOTOS
        app.ANGLE_PHOTOS = self.angle_photos(self.FIVE)
        self.addCleanup(lambda: setattr(app, "ANGLE_PHOTOS", saved))
        self.stub(gemini_reply([{"id": i, "confidence": 0.5, "reasoning": "x"}
                                for i in self.FIVE]))

        app._refine_same_angle(self.candidates(), [IMAGE] * 4, list(self.ALL_ANGLES))

        sent = self.reference_ids()
        counts = {i: sent.count(i) for i in self.FIVE}
        self.assertEqual(app._REFINE_MAX_REFS, len(sent), "should use the whole budget")
        for i in self.FIVE:
            self.assertGreaterEqual(counts[i], 1, "%s got no same-angle reference" % i)
        self.assertLessEqual(max(counts.values()) - min(counts.values()), 1,
                             "unfair split: %s" % counts)
        self.assertEqual([2, 2, 2, 3, 3], sorted(counts.values()))

    def test_a_tight_budget_still_covers_every_candidate(self):
        saved_photos, saved_max = app.ANGLE_PHOTOS, app._REFINE_MAX_REFS
        app.ANGLE_PHOTOS = self.angle_photos(self.FIVE)
        app._REFINE_MAX_REFS = len(self.FIVE)          # exactly one each
        self.addCleanup(lambda: setattr(app, "ANGLE_PHOTOS", saved_photos))
        self.addCleanup(lambda: setattr(app, "_REFINE_MAX_REFS", saved_max))
        self.stub(gemini_reply([{"id": i, "confidence": 0.5, "reasoning": "x"}
                                for i in self.FIVE]))

        app._refine_same_angle(self.candidates(), [IMAGE] * 4, list(self.ALL_ANGLES))

        sent = self.reference_ids()
        self.assertEqual(sorted(self.FIVE), sorted(sent))
        self.assertEqual(len(self.FIVE), len(sent))

    def test_a_budget_smaller_than_the_shortlist_never_doubles_up(self):
        saved_photos, saved_max = app.ANGLE_PHOTOS, app._REFINE_MAX_REFS
        app.ANGLE_PHOTOS = self.angle_photos(self.FIVE)
        app._REFINE_MAX_REFS = 2
        self.addCleanup(lambda: setattr(app, "ANGLE_PHOTOS", saved_photos))
        self.addCleanup(lambda: setattr(app, "_REFINE_MAX_REFS", saved_max))
        self.stub(gemini_reply([]))

        app._refine_same_angle(self.candidates(), [IMAGE] * 4, list(self.ALL_ANGLES))

        sent = self.reference_ids()
        self.assertEqual(2, len(sent))
        self.assertEqual(2, len(set(sent)), "one candidate took both slots")

    def test_a_budget_larger_than_available_sends_every_reference(self):
        ids = self.FIVE[:2]
        saved = app.ANGLE_PHOTOS
        app.ANGLE_PHOTOS = self.angle_photos(ids, angles=("cap", "gills"))
        self.addCleanup(lambda: setattr(app, "ANGLE_PHOTOS", saved))
        self.stub(gemini_reply([]))

        app._refine_same_angle(self.candidates(ids), [IMAGE, IMAGE], ["cap", "gills"])

        self.assertEqual(sorted(ids * 2), sorted(self.reference_ids()))

    def test_refiner_ignores_ids_it_did_not_send(self):
        saved = app.ANGLE_PHOTOS
        app.ANGLE_PHOTOS = {"amanita-muscaria": {"gills": {"file": "amanita-muscaria.jpg"}}}
        self.addCleanup(lambda: setattr(app, "ANGLE_PHOTOS", saved))
        self.stub(gemini_reply([
            {"id": "amanita-phalloides", "confidence": 0.9, "reasoning": "not a reference"},
            {"id": "amanita-muscaria", "confidence": 0.4, "reasoning": "is a reference"},
        ]))
        out = app._refine_same_angle(self.MATCHES, [IMAGE], ["gills"])
        self.assertEqual(["amanita-muscaria"], list(out))


class IdentifyEndpoint(InProcessServerTestCase):
    """End-to-end through the real handler, with the AI path stubbed."""

    def payload(self, method="ai", count=1):
        return [{"id": "amanita-muscaria", "name": "Fly Agaric",
                 "scientific_name": "Amanita muscaria", "edibility": "poisonous",
                 "confidence": 0.77, "reasoning": "stubbed"}]

    def test_ai_result_is_reported_as_ai_and_enriched(self):
        with self.dummy_key():
            app.identify_by_photo_ai = lambda *a, **k: self.payload()
            self.addCleanup(lambda: setattr(app, "identify_by_photo_ai", self._real_ai))
            with open(IMAGE, "rb") as f:
                blob = f.read()
            status, data = self.post_photos([blob], angles=["gills"])
            self.assertEqual(200, status)
            self.assertEqual("ai", data["method"])
            self.assertEqual("amanita-muscaria", data["results"][0]["id"])
            self.assertIn("traits", data["results"][0])
            self.assertIn("lookalikes", data["results"][0])
            self.assertEqual(6, len(data["questions"]))

    def test_ai_failure_falls_back_to_the_local_matcher(self):
        def boom(*a, **k):
            raise RuntimeError("Gemini down")
        with self.dummy_key():
            app.identify_by_photo_ai = boom
            self.addCleanup(lambda: setattr(app, "identify_by_photo_ai", self._real_ai))
            with open(IMAGE, "rb") as f:
                blob = f.read()
            status, data = self.post_photos([blob], angles=["gills"])
            self.assertEqual(200, status)
            self.assertEqual("local", data["method"])
            self.assertEqual("amanita-muscaria", data["results"][0]["id"])

    def test_a_real_network_call_would_fail_the_test(self):
        """Proves the AI path is the only thing that could reach out, and that
        its failure is contained: urlopen raises, the endpoint still answers."""
        with self.dummy_key():
            app._urlreq.urlopen = lambda *a, **k: (_ for _ in ()).throw(
                AssertionError("network access attempted"))
            self.addCleanup(lambda: setattr(app._urlreq, "urlopen", self._real_urlopen))
            with open(IMAGE, "rb") as f:
                blob = f.read()
            status, data = self.post_photos([blob], opener=self._real_urlopen)
            self.assertEqual(200, status)
            self.assertEqual("local", data["method"])

    def setUp(self):
        self._real_ai = app.identify_by_photo_ai
        self._real_urlopen = app._urlreq.urlopen

    def tearDown(self):
        app.identify_by_photo_ai = self._real_ai
        app._urlreq.urlopen = self._real_urlopen


if __name__ == "__main__":
    unittest.main()
