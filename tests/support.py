# -*- coding: utf-8 -*-
"""Shared helpers for the Spore Drop Index test suite.

Tests run against the repository they live in, using only the standard
library (``python -m unittest discover -s tests``).
"""
import json
import os
import socket
import subprocess
import sys
import time
import unittest
import urllib.error
import urllib.request
import uuid

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def wait_for(url, timeout=30.0):
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=2):
                return True
        except Exception:
            time.sleep(0.15)
    return False


class ServerTestCase(unittest.TestCase):
    """Boots app.py once per class on a free port."""

    @classmethod
    def setUpClass(cls):
        cls.port = free_port()
        cls.base = "http://127.0.0.1:%d" % cls.port
        env = dict(os.environ)
        env.pop("DATABASE_URL", None)   # exercise the file-backed path
        env.pop("GEMINI_API_KEY", None)  # exercise the local matcher
        cls.proc = subprocess.Popen(
            [sys.executable, "app.py", "--host", "127.0.0.1", "--port", str(cls.port)],
            cwd=ROOT, env=env,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        )
        if not wait_for(cls.base + "/api/facets"):
            out, err = cls.proc.communicate(timeout=10)
            raise RuntimeError("server did not start: %s" % (err or out)[-2000:])

    @classmethod
    def tearDownClass(cls):
        cls.proc.terminate()
        try:
            cls.proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            cls.proc.kill()

    def get(self, path, headers=None):
        req = urllib.request.Request(self.base + path, headers=headers or {})
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return resp.status, resp.read(), dict(resp.headers)
        except urllib.error.HTTPError as e:
            return e.code, e.read(), dict(e.headers)

class InProcessServerTestCase(unittest.TestCase):
    """Runs the real handler in THIS process (thread), so a test can stub the
    Gemini transport and still exercise the full request path, fallbacks and
    enrichment. No network, no API key, no credits."""

    @classmethod
    def setUpClass(cls):
        import threading

        import app

        cls.app = app
        # The identify endpoints are metered (see app.IDENTIFY_WINDOWS). Other
        # test modules are about the answer, not the allowance, so lift the
        # limit here; test_identify_rate_limit installs its own tight windows.
        cls._saved_windows = app.IDENTIFY_WINDOWS
        app.IDENTIFY_WINDOWS = app._ClientWindows(((60, 1000), (3600, 10000)))
        cls.addClassCleanup(lambda: setattr(app, "IDENTIFY_WINDOWS",
                                            cls._saved_windows))
        cls.port = free_port()
        cls.base = "http://127.0.0.1:%d" % cls.port
        cls.httpd = app.ThreadingHTTPServer(("127.0.0.1", cls.port), app.Handler)
        cls.thread = threading.Thread(target=cls.httpd.serve_forever, daemon=True)
        cls.thread.start()
        if not wait_for(cls.base + "/api/facets"):
            raise RuntimeError("in-process server did not start")

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()
        cls.httpd.server_close()

    @staticmethod
    def multipart(items, boundary=None):
        """items: [(field_name, filename_or_None, bytes_or_str), ...]"""
        boundary = boundary or ("----test" + uuid.uuid4().hex)
        body = b""
        for name, filename, payload in items:
            body += ("--%s\r\n" % boundary).encode()
            if filename:
                body += ('Content-Disposition: form-data; name="%s"; filename="%s"\r\n'
                         'Content-Type: image/jpeg\r\n\r\n' % (name, filename)).encode()
            else:
                body += ('Content-Disposition: form-data; name="%s"\r\n\r\n' % name).encode()
            body += payload if isinstance(payload, bytes) else payload.encode()
            body += b"\r\n"
        body += ("--%s--\r\n" % boundary).encode()
        return body, boundary

    def post_photos(self, blobs, angles=None, filename="photo.jpg", opener=None):
        """POST one or more photos, with an angle label per photo when given.

        `opener` lets a test keep its own HTTP client working while the app's
        outbound transport is stubbed."""
        opener = opener or urllib.request.urlopen
        items = []
        for i, blob in enumerate(blobs):
            items.append(("images", "%s%d" % (filename, i) if i else filename, blob))
            if angles is not None:
                items.append(("angles", None, angles[i] if i < len(angles) else "any"))
        body, boundary = self.multipart(items)
        req = urllib.request.Request(
            self.base + "/api/identify", data=body,
            headers={"Content-Type": "multipart/form-data; boundary=" + boundary},
        )
        try:
            with opener(req, timeout=120) as r:
                return r.status, json.loads(r.read())
        except urllib.error.HTTPError as e:
            return e.code, e.read()

    @staticmethod
    def dummy_key(value="test-key-not-real"):
        """Context manager: set GEMINI_API_KEY for the block, restore after."""
        class _Env:
            def __enter__(self_inner):
                self_inner.saved = os.environ.get("GEMINI_API_KEY")
                os.environ["GEMINI_API_KEY"] = value
                return self_inner
            def __exit__(self_inner, *exc):
                if self_inner.saved is None:
                    os.environ.pop("GEMINI_API_KEY", None)
                else:
                    os.environ["GEMINI_API_KEY"] = self_inner.saved
                return False
        return _Env()
