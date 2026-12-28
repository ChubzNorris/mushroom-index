# -*- coding: utf-8 -*-
"""Trait answers, the local photo matcher and its honesty guarantees."""
import io
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from support import ROOT  # noqa: F401

from PIL import Image
from data.traits import HARDWOODS, CONIFERS


import app
from data import traits

BY_ID = {s["id"]: s for s in app.SPECIES}


class TraitModel(unittest.TestCase):
    def test_ring_is_never_ruled_out_by_absence(self):
        # A species recorded with a ring: "no" is a near miss, not a conflict.
        t = traits.traits_for(BY_ID["amanita-muscaria"])["ring"]
        self.assertIn("yes", t["match"])
        self.assertIn("no", t["near"])

    def test_group_hosts_expand_to_species(self):
        # A recorded group ("hardwoods"/"conifers") must accept its members.
        record = next(s for s in all_species_with_groups())
        trees = record["host_trees"]
        t = traits.traits_for(record)["tree"]
        for host in members_of(trees):
            self.assertIn(host, t["match"], "%s should match %s" % (host, record["id"]))

    def test_generic_answer_is_a_near_miss_for_a_specific_record(self):
        # Species recorded as oak only: answering "hardwoods" is near, not a
        # conflict; answering "pine" is a conflict.
        oak_only = [s for s in app.SPECIES
                    if (s.get("host_trees") or []) == ["oak"]
                    and s.get("ecology") == "mycorrhizal"]
        self.assertTrue(oak_only, "no oak-only species to test")
        t = traits.traits_for(oak_only[0])["tree"]
        self.assertIn("hardwoods", t["near"])
        self.assertNotIn("pine", t["match"])
        self.assertNotIn("pine", t["near"])

    def test_options_are_values_the_traits_can_match(self):
        """Every option offered must be a value some species can agree with,
        otherwise the question is a trap."""
        offered = {q["key"]: {v for v, _ in q["options"]} for q in app.TRAIT_QUESTIONS}
        matched = {k: set() for k in offered}
        for s in app.SPECIES:
            for key, t in traits.traits_for(s).items():
                if key in matched:
                    matched[key].update(t["match"])
        for key, values in offered.items():
            if not values:
                continue
            with self.subTest(key=key):
                self.assertEqual(set(), values - matched[key])

    def test_questions_carry_host_tree_options(self):
        tree_q = [q for q in app.TRAIT_QUESTIONS if q["key"] == "tree"]
        self.assertEqual(1, len(tree_q))
        self.assertTrue(tree_q[0]["options"])
        self.assertEqual(set(app.HOST_TREE_LABELS),
                         {v for v, _ in tree_q[0]["options"]})

    def test_imported_question_list_is_not_mutated(self):
        # app.py fills the host-tree options into a copy of data/traits.QUESTIONS.
        last = traits.QUESTIONS[-1]
        self.assertEqual("tree", last["key"])
        self.assertEqual([], last["options"])


def all_species_with_groups():
    return [s for s in app.SPECIES
            if {"hardwoods", "conifers"} & set(s.get("host_trees") or [])
            and s.get("ecology") == "mycorrhizal"]


def members_of(trees):
    from data.traits import HARDWOODS, CONIFERS
    out = set()
    if "hardwoods" in trees:
        out |= {"oak", "beech"}
    if "conifers" in trees:
        out |= {"pine", "spruce"}
    return out


class LocalMatcher(unittest.TestCase):
    def test_similarity_is_bounded_and_not_always_one(self):
        """The old score rescaled so the top hit was always exactly 1.0, even
        for a photo of a shoe. A flat colour image must score low."""
        from PIL import Image
        img = Image.new("RGB", (200, 200), (17, 200, 240))
        buf = io.BytesIO()
        img.save(buf, format="JPEG")
        tmp = os.path.join(ROOT, "images", "__probe.jpg")
        with open(tmp, "wb") as f:
            f.write(buf.getvalue())
        try:
            results = app.identify_by_photo(tmp, top_n=5)
        finally:
            os.remove(tmp)
        self.assertTrue(results)
        top = results[0]["similarity"]
        self.assertLessEqual(top, 1.0)
        self.assertLess(top, 0.95, "an unrelated image still scored %.2f" % top)

    def test_exact_photo_scores_high_and_ranks_first(self):
        path = os.path.join(ROOT, "images", "amanita-muscaria.jpg")
        results = app.identify_by_photo(path, top_n=5)
        self.assertEqual("amanita-muscaria", results[0]["id"])
        self.assertGreater(results[0]["similarity"], 0.9)

    def test_angles_without_reference_photos_do_not_distort_ranking(self):
        path = os.path.join(ROOT, "images", "amanita-muscaria.jpg")
        plain = app.identify_by_photo(path, top_n=5)
        labelled = app.identify_by_photo(path, top_n=5, angles=["gills"])
        self.assertEqual([r["id"] for r in plain], [r["id"] for r in labelled])

    def test_angle_normalisation(self):
        self.assertEqual([None, None], app._normalize_angles(["nonsense"], 2))
        self.assertEqual(["gills", None], app._normalize_angles(["gills"], 2))
        self.assertEqual(["cap", "base"], app._normalize_angles(["cap", "base", "stem"], 2))


if __name__ == "__main__":
    unittest.main()
