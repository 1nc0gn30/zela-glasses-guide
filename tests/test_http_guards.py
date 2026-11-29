"""Loopback guards for the Zela Glasses Guide server (GET-only daemon).

Live-server tests run on an ephemeral port (never :8144): Host allowlisting,
trusted-origin CORS echo, static traversal safety, and neutral banners.
"""
import http.client
import json
import sys
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from server import ZelaGuideHandler, _is_trusted_host

GUARD_PORT = 18241


def _raw(method, target, host="127.0.0.1", origin=None):
    conn = http.client.HTTPConnection("127.0.0.1", GUARD_PORT, timeout=10.0)
    hdrs = {"Host": host}
    if origin is not None:
        hdrs["Origin"] = origin
    try:
        conn.request(method, target, headers=hdrs)
        resp = conn.getresponse()
        payload = resp.read()
        headers = dict(resp.getheaders())
        status = resp.status
    except (BrokenPipeError, ConnectionResetError, http.client.HTTPException, OSError):
        status, payload, headers = "TRANSPORT-REFUSED", b"", {}
    conn.close()
    return status, headers, payload


class TestZelaHelpers(unittest.TestCase):
    def test_trusted_hosts(self):
        self.assertTrue(_is_trusted_host("127.0.0.1:18241"))
        self.assertTrue(_is_trusted_host("localhost"))
        self.assertTrue(_is_trusted_host("[::1]:18241"))
        self.assertFalse(_is_trusted_host("evil.example"))
        self.assertFalse(_is_trusted_host("8.8.8.8"))
        self.assertFalse(_is_trusted_host(""))
        self.assertFalse(_is_trusted_host(None))


class TestZelaLiveGuards(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.httpd = ThreadingHTTPServer(("127.0.0.1", GUARD_PORT), ZelaGuideHandler)
        cls.thread = threading.Thread(target=cls.httpd.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()

    def test_evil_host_403(self):
        status, _, _ = _raw("GET", "/health", host="evil.example")
        self.assertEqual(status, 403)
        # OPTIONS has no handler -> 501 from stdlib, but Host gate runs first
        # only on do_GET; untouched methods keep stock behavior.

    def test_health_ok(self):
        status, _, payload = _raw("GET", "/health")
        self.assertEqual(status, 200)
        data = json.loads(payload.decode())
        self.assertTrue(data["ok"])
        self.assertEqual(data["tool"], "zela-glasses-guide")

    def test_status_and_config_ok(self):
        status, _, payload = _raw("GET", "/api/status")
        self.assertEqual(status, 200)
        self.assertIn("scenes_count", payload.decode())
        status, _, payload = _raw("GET", "/api/config")
        self.assertEqual(status, 200)
        self.assertIn("port: 8766", payload.decode())

    def test_static_traversal_safe(self):
        status, _, payload = _raw("GET", "/../../etc/passwd")
        self.assertIn(status, (403, 404))
        self.assertNotIn(b"root:x:", payload)

    def test_no_directory_listing(self):
        status, _, payload = _raw("GET", "/assets/")
        self.assertIn(status, (403, 404))
        self.assertNotIn(b"Directory listing", payload)

    def test_banner_and_security_headers(self):
        status, headers, _ = _raw("GET", "/health")
        self.assertEqual(status, 200)
        self.assertTrue(headers.get("Server", "").startswith("ZelaGuide"))
        self.assertEqual(headers.get("Access-Control-Allow-Origin"), "http://127.0.0.1")
        self.assertEqual(headers.get("Vary"), "Origin")
        self.assertIn("nosniff", headers.get("X-Content-Type-Options", ""))
        self.assertIn("frame-ancestors", headers.get("Content-Security-Policy", ""))

    def test_trusted_origin_echoed(self):
        _, headers, _ = _raw("GET", "/api/presets", origin="http://localhost:3000")
        self.assertEqual(headers.get("Access-Control-Allow-Origin"), "http://localhost:3000")


if __name__ == "__main__":
    unittest.main()
