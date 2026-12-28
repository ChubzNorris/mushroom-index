# -*- coding: utf-8 -*-
"""End-to-end HTTP checks: the API and the pages the app actually serves."""
import gzip
import json
import os
import sys
import unittest
import urllib.error
import urllib.request
import uuid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from support import ROOT, ServerTestCase  # noqa: E402



class Api(ServerTestCase):
    def get_status(self, path):
        try:
            with urllib.request.urlopen(self.base + path, timeout=30) as r:
                return r.status
        except urllib.error.HTTPError as e:
            return e.code

    def test_facets(self):
        status, body, _ = self.get("/api/facets")
        self.assertEqual(200, status)
        facets = json.loads(body)
        for key in ("edibility", "habitat", "substrate", "ecology", "spore_print",
                    "cap_color", "gill_attachment", "season", "regions", "potency"):
            self.assertIn(key, facets)
        self.assertEqual(6, len(facets["edibility"]))

    def test_species_list_is_the_whole_catalog(self):
        status, body, _ = self.get("/api/species")
        self.assertEqual(200, status)
        data = json.loads(body)
        self.assertEqual(300, len(data))
        self.assertTrue(all(s.get("image", {}).get("url") for s in data))

    def test_filters_still_work(self):
        def count(query):
            _, body, _ = self.get("/api/species?" + query)
            return len(json.loads(body))

        self.assertGreater(count("edibility=deadly"), 10)
        self.assertGreater(count("q=amanita"), 10)
        self.assertGreater(count("season=autumn"), 50)
        self.assertLess(count("edibility=deadly&habitat=grassland"),
                        count("edibility=deadly"))

    def test_genus_browse(self):
        _, body, _ = self.get("/api/species?q=genus%3Aamanita")
        data = json.loads(body)
        self.assertTrue(data)
        self.assertTrue(all(s["scientific_name"].startswith("Amanita") for s in data))

    def test_detail_and_lookalike_links(self):
        status, body, _ = self.get("/api/species/sparassis-crispa")
        self.assertEqual(200, status)
        rec = json.loads(body)
        self.assertTrue(rec["lookalikes"])
        links = {la["name"]: la.get("link") for la in rec["lookalikes"]}
        self.assertEqual("gyromitra-esculenta",
                         links.get("Gyromitra esculenta (False morel)"))

    def test_detail_offers_genus_when_species_is_absent(self):
        status, body, _ = self.get("/api/species/amanita-phalloides")
        self.assertEqual(200, status)
        rec = json.loads(body)
        label = "Agaricus species (field/button mushrooms)"
        entry = next(la for la in rec["lookalikes"] if la["name"] == label)
        self.assertIsNone(entry.get("link"))
        self.assertEqual(["agaricus"], entry.get("browse"))

    def test_dangerous_pairs(self):
        status, body, _ = self.get("/api/lookalike-pairs")
        self.assertEqual(200, status)
        pairs = json.loads(body)
        self.assertGreater(len(pairs), 100)
        for p in pairs:
            self.assertNotEqual(p["a"]["edibility"], p["b"]["edibility"])
            self.assertTrue(
                {"deadly", "poisonous"} & {p["a"]["edibility"], p["b"]["edibility"]},
                "pair without a dangerous side: %s" % p,
            )

    def test_permalink_page(self):
        status, body, _ = self.get("/species/amanita-muscaria")
        self.assertEqual(200, status)
        html = body.decode("utf-8")
        self.assertIn("Amanita muscaria", html)
        self.assertIn('property="og:image"', html)
        self.assertIn('window.__DEEPLINK_SPECIES_ID = "amanita-muscaria"', html)

    def test_unknown_paths_are_404(self):
        for path in ("/api/species/not-a-species", "/species/not-a-species",
                     "/app.py", "/data/species.py", "/images/../app.py",
                     "/images/../data/db.py", "/README.md"):
            with self.subTest(path=path):
                self.assertEqual(404, self.get_status(path))

    def test_gzip(self):
        status, body, headers = self.get("/api/species", {"Accept-Encoding": "gzip"})
        self.assertEqual(200, status)
        self.assertEqual("gzip", headers.get("Content-Encoding"))
        self.assertEqual(300, len(json.loads(gzip.decompress(body))))

    def _upload(self, blob, filename="photo.jpg"):
        boundary = "----audit" + uuid.uuid4().hex
        body = (
            ("--%s\r\nContent-Disposition: form-data; name=\"images\"; "
             "filename=\"%s\"\r\nContent-Type: image/jpeg\r\n\r\n" % (boundary, filename)).encode()
            + blob
            + ("\r\n--%s--\r\n" % boundary).encode()
        )
        req = urllib.request.Request(
            self.base + "/api/identify", data=body,
            headers={"Content-Type": "multipart/form-data; boundary=" + boundary},
        )
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.status, json.loads(r.read())
        except urllib.error.HTTPError as e:
            return e.code, e.read()

    def test_identify_local_matcher(self):
        with open(os.path.join(ROOT, "images", "amanita-muscaria.jpg"), "rb") as f:
            blob = f.read()
        status, data = self._upload(blob)
        self.assertEqual(200, status)
        self.assertEqual("local", data["method"])
        self.assertEqual(1, data["photo_count"])
        top = data["results"][0]
        self.assertEqual("amanita-muscaria", top["id"])
        self.assertLessEqual(top["similarity"], 1.0)
        self.assertGreater(top["similarity"], 0.0)
        # Payload the identify UI needs for the trait questions and warnings.
        self.assertEqual(6, len(data["questions"]))
        self.assertEqual({"spore_print", "ring", "volva", "bruising",
                          "substrate", "tree"},
                         {q["key"] for q in data["questions"]})
        self.assertIsInstance(top["traits"], dict)
        self.assertTrue(top["traits"])
        self.assertIsInstance(top["lookalikes"], list)

    def test_identify_rejects_non_image(self):
        status, _ = self._upload(b"this is not a jpeg")
        self.assertEqual(400, status)


if __name__ == "__main__":
    unittest.main()
