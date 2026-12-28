# -*- coding: utf-8 -*-
"""Catalog integrity: what the app is allowed to assume about its data."""
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from support import ROOT  # noqa: F401  (repo on sys.path)


import app

REQUIRED = ("id", "name", "scientific_name", "edibility", "cap", "gills",
            "stem", "spore_print", "habitat", "substrate", "ecology",
            "season", "distribution", "description")
EDIBILITY = {"choice", "edible", "unknown", "inedible", "poisonous", "deadly"}


class Catalog(unittest.TestCase):
    def test_counts_and_unique_ids(self):
        self.assertEqual(300, len(app.SPECIES))
        ids = [s["id"] for s in app.SPECIES]
        names = [s["scientific_name"] for s in app.SPECIES]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(names), len(set(names)))

    def test_required_fields(self):
        for s in app.SPECIES:
            for key in REQUIRED:
                with self.subTest(id=s["id"], field=key):
                    self.assertIn(key, s)
                    self.assertNotIn(s[key], (None, "", [], {}))

    def test_edibility_vocabulary(self):
        bad = [(s["id"], s["edibility"]) for s in app.SPECIES
               if s["edibility"] not in EDIBILITY]
        self.assertEqual([], bad)

    def test_every_species_has_an_image_on_disk(self):
        with open(os.path.join(ROOT, "images", "manifest.json"), encoding="utf-8") as f:
            manifest = json.load(f)
        self.assertEqual([], [s["id"] for s in app.SPECIES if s["id"] not in manifest])
        absent = [m["file"] for m in manifest.values()
                  if not os.path.isfile(os.path.join(ROOT, "images", m["file"]))]
        self.assertEqual([], absent)

    def test_lookalike_shape(self):
        for s in app.SPECIES:
            for la in s.get("lookalikes") or []:
                with self.subTest(id=s["id"]):
                    self.assertTrue(la.get("name"))
                    self.assertTrue(la.get("distinguish"))

    # These five have no look-alike entry yet. Their proposed entries were
    # withheld pending factual review, so this is the exact set allowed to be
    # empty -- any other species losing its look-alikes fails this test.
    HELD_WITHOUT_LOOKALIKES = {
        "gyroporus-borealis",
        "gyroporus-lacteus",
        "gyroporus-longicystidiatus",
        "gyroporus-mcnabbii",
        "gyroporus-phaeocyanescens",
    }

    def test_only_the_held_records_lack_lookalikes(self):
        missing = {s["id"] for s in app.SPECIES if not s.get("lookalikes")}
        self.assertEqual(self.HELD_WITHOUT_LOOKALIKES, missing)


if __name__ == "__main__":
    unittest.main()
