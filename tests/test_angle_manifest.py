# -*- coding: utf-8 -*-
"""The optional per-angle photo manifest must never break the app.

images/angles.json is optional: absent is normal, and any other problem
(malformed JSON, wrong shape, unusable entry) is ignored with a warning rather
than trusted. These tests cover the loader directly and, separately, prove the
app still imports and starts with a broken manifest in place.
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from support import ROOT  # noqa: E402

import app  # noqa: E402

MANIFEST = os.path.join(ROOT, "images", "angles.json")
REAL_IMAGE = "amanita-muscaria.jpg"          # exists in images/


class Loader(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()

    def write(self, text):
        path = os.path.join(self.dir, "angles.json")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text if isinstance(text, str) else json.dumps(text))
        return path

    def test_absent_file_is_empty(self):
        self.assertEqual({}, app._load_angles(os.path.join(self.dir, "nope.json")))

    def test_malformed_json_is_ignored(self):
        self.assertEqual({}, app._load_angles(self.write("{ this is not json")))

    def test_truncated_json_is_ignored(self):
        self.assertEqual({}, app._load_angles(self.write('{"a": {"gills":')))

    def test_non_object_top_level_is_ignored(self):
        for bad in ([], "a string", 7):
            with self.subTest(bad=bad):
                self.assertEqual({}, app._load_angles(self.write(bad)))

    def test_non_dict_species_value_is_dropped(self):
        path = self.write({"amanita-muscaria": ["gills"]})
        self.assertEqual({}, app._load_angles(path))

    def test_unknown_angle_is_dropped(self):
        path = self.write({"amanita-muscaria": {"top": {"file": REAL_IMAGE}}})
        self.assertEqual({}, app._load_angles(path))

    def test_metadata_must_be_an_object(self):
        path = self.write({"amanita-muscaria": {"gills": REAL_IMAGE}})
        self.assertEqual({}, app._load_angles(path))

    def test_missing_or_blank_file_is_dropped(self):
        path = self.write({"amanita-muscaria": {"gills": {}, "cap": {"file": "   "}}})
        self.assertEqual({}, app._load_angles(path))

    def test_file_outside_images_is_dropped(self):
        path = self.write({"amanita-muscaria": {"gills": {"file": "../../app.py"}}})
        self.assertEqual({}, app._load_angles(path))

    def test_file_that_does_not_exist_is_dropped(self):
        path = self.write({"amanita-muscaria": {"gills": {"file": "ghost.jpg"}}})
        self.assertEqual({}, app._load_angles(path))

    def test_partly_usable_species_keeps_only_the_good_angle(self):
        path = self.write({"amanita-muscaria": {
            "gills": {"file": REAL_IMAGE, "credit": "A. Person",
                      "license": "CC BY-SA", "source_url": "https://example.invalid/x"},
            "cap": {"file": "ghost.jpg"},
        }})
        got = app._load_angles(path)
        self.assertEqual({"amanita-muscaria"}, set(got))
        self.assertEqual(["gills"], list(got["amanita-muscaria"]))
        self.assertEqual({"file": REAL_IMAGE, "credit": "A. Person",
                          "license": "CC BY-SA", "source_url": "https://example.invalid/x"},
                         got["amanita-muscaria"]["gills"])

    def test_missing_attribution_is_neutral_never_invented(self):
        path = self.write({"amanita-muscaria": {"gills": {"file": REAL_IMAGE}}})
        entry = app._load_angles(path)["amanita-muscaria"]["gills"]
        self.assertEqual({"file": REAL_IMAGE, "credit": app.UNKNOWN_CREDIT,
                          "license": app.UNKNOWN_LICENSE, "source_url": ""}, entry)
        for invented in ("iNaturalist", "CC", "CC BY"):
            self.assertNotIn(invented, entry["credit"] + entry["license"])

    def test_blank_attribution_is_neutral(self):
        path = self.write({"amanita-muscaria": {"gills": {
            "file": REAL_IMAGE, "credit": "   ", "license": ""}}})
        entry = app._load_angles(path)["amanita-muscaria"]["gills"]
        self.assertEqual(app.UNKNOWN_CREDIT, entry["credit"])
        self.assertEqual(app.UNKNOWN_LICENSE, entry["license"])

    def test_recorded_attribution_is_kept_verbatim(self):
        path = self.write({"amanita-muscaria": {"gills": {
            "file": REAL_IMAGE, "credit": " A. Person ", "license": "CC BY-SA 4.0"}}})
        entry = app._load_angles(path)["amanita-muscaria"]["gills"]
        self.assertEqual("A. Person", entry["credit"])
        self.assertEqual("CC BY-SA 4.0", entry["license"])

    def test_only_http_and_https_source_urls_survive(self):
        for good in ("https://example.org/a", "http://example.org/a"):
            with self.subTest(url=good):
                path = self.write({"amanita-muscaria": {"gills": {
                    "file": REAL_IMAGE, "source_url": good}}})
                entry = app._load_angles(path)["amanita-muscaria"]["gills"]
                self.assertEqual(good, entry["source_url"])

    def test_unsafe_or_malformed_urls_are_dropped(self):
        for bad in ("javascript:alert(1)", "JavaScript:alert(1)",
                    "data:text/html;base64,xHlz", "file:///etc/passwd",
                    "ftp://example.org/x", "vbscript:msgbox",
                    "//evil.example/x",          # protocol relative
                    "example.org/no-scheme", "/relative/path",
                    "https://", "http:/bare", "   ", 0, None, ["https://x"]):
            with self.subTest(url=bad):
                self.assertEqual("", app._safe_source_url(bad))
                path = self.write({"amanita-muscaria": {"gills": {
                    "file": REAL_IMAGE, "source_url": bad}}})
                entry = app._load_angles(path)["amanita-muscaria"]["gills"]
                self.assertEqual("", entry["source_url"])

    def test_a_photo_with_no_url_still_loads(self):
        path = self.write({"amanita-muscaria": {"gills": {"file": REAL_IMAGE}}})
        self.assertIn("gills", app._load_angles(path)["amanita-muscaria"])

    def test_shipped_checkout_has_no_manifest(self):
        # The app must be perfectly happy without one.
        self.assertEqual({}, app._load_angles())
        self.assertEqual({}, app.ANGLE_PHOTOS)


class StartupResilience(unittest.TestCase):
    """With a broken manifest in place, importing the app must still succeed."""

    def setUp(self):
        if os.path.exists(MANIFEST):
            self.skipTest("a real images/angles.json exists; not overwriting it")

    def import_app_with(self, text):
        with open(MANIFEST, "w", encoding="utf-8") as f:
            f.write(text if isinstance(text, str) else json.dumps(text))
        try:
            proc = subprocess.run(
                [sys.executable, "-c",
                 "import app; print('STARTED', len(app.ANGLE_PHOTOS))"],
                cwd=ROOT, capture_output=True, text=True,
            )
        finally:
            os.remove(MANIFEST)
        return proc

    def test_the_manifest_is_cleaned_up(self):
        self.import_app_with({"amanita-muscaria": {"gills": {"file": REAL_IMAGE}}})
        self.assertFalse(os.path.exists(MANIFEST))

    def test_invalid_json_still_starts(self):
        proc = self.import_app_with("{ not json at all ")
        self.assertIn("STARTED 0", proc.stdout)
        self.assertIn("not valid JSON", proc.stderr)

    def test_wrong_shape_still_starts(self):
        proc = self.import_app_with({"amanita-muscaria": "gills"})
        self.assertIn("STARTED 0", proc.stdout)

    def test_top_level_list_still_starts(self):
        proc = self.import_app_with([{"amanita-muscaria": {"gills": {"file": REAL_IMAGE}}}])
        self.assertIn("STARTED 0", proc.stdout)

    def test_a_valid_manifest_is_loaded(self):
        proc = self.import_app_with({"amanita-muscaria": {"gills": {"file": REAL_IMAGE}}})
        self.assertIn("STARTED 1", proc.stdout)

    def test_entries_for_unknown_species_are_harmless(self):
        proc = self.import_app_with({"no-such-species": {"gills": {"file": REAL_IMAGE}}})
        self.assertIn("STARTED 1", proc.stdout)


class AttributionHelper(unittest.TestCase):
    """The shared rule: a missing value never becomes a guessed one."""

    def test_missing_values_fall_back_to_neutral_labels(self):
        self.assertEqual(app.UNKNOWN_CREDIT, app._attribution({}, "credit", app.UNKNOWN_CREDIT))
        self.assertEqual(app.UNKNOWN_LICENSE,
                         app._attribution({"license": "   "}, "license", app.UNKNOWN_LICENSE))
        self.assertEqual(app.UNKNOWN_SOURCE,
                         app._attribution({"source": None}, "source", app.UNKNOWN_SOURCE))
        self.assertEqual(app.UNKNOWN_SOURCE,
                         app._attribution({"source": 7}, "source", app.UNKNOWN_SOURCE))

    def test_recorded_values_are_trimmed_and_kept(self):
        self.assertEqual("A. Person", app._attribution({"credit": " A. Person "},
                                                        "credit", app.UNKNOWN_CREDIT))

    def test_the_neutral_labels_do_not_name_a_source_or_licence(self):
        for label in (app.UNKNOWN_CREDIT, app.UNKNOWN_LICENSE, app.UNKNOWN_SOURCE):
            for invented in ("iNaturalist", "CC BY", "CC0", "Public domain", "licensed under"):
                self.assertNotIn(invented, label)


if __name__ == "__main__":
    unittest.main()
