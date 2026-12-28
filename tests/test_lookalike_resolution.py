# -*- coding: utf-8 -*-
"""Look-alike resolution: the safety rules that must never regress.

Rule 1: if a label names a species we carry, the link must be that species.
Rule 2: a label naming a deadly or poisonous species must never resolve to an
        edible one.
Rule 3: if we cannot identify the named species, link nothing (offer its
        genus) rather than guessing.
Rule 4: a species never links to itself.
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from support import ROOT  # noqa: F401  (puts the repo on sys.path)

import app
from data.lookalike_links import GROUP_LABELS, slug

SPECIES = app.SPECIES
BY_ID = {s["id"]: s for s in SPECIES}
EDIBLE = {"edible", "choice"}
DANGEROUS = {"deadly", "poisonous"}

# Every label in the catalog, with the page it belongs to.
LABELS = [
    (s["id"], la["name"])
    for s in SPECIES
    for la in (s.get("lookalikes") or [])
]


def names_in(label):
    """Species whose full scientific name appears in the label text."""
    text = slug(label)
    return [
        s["id"] for s in SPECIES
        if " " + slug(s["scientific_name"]) + " " in " " + text + " "
    ]


class NamedSpeciesWins(unittest.TestCase):
    def test_link_is_the_species_the_label_names(self):
        failures = []
        for source_id, label in LABELS:
            named = [sid for sid in names_in(label) if sid != source_id]
            if not named:
                continue
            link = app._resolve_lookalike(label, source_id)
            if link not in named:
                failures.append({
                    "page": source_id, "label": label,
                    "named": named, "linked": link,
                })
        self.assertEqual([], failures, "labels linked to a species they do not name")

    def test_never_deadly_lookalike_to_edible(self):
        failures = []
        for source_id, label in LABELS:
            named_dangerous = [
                sid for sid in names_in(label)
                if BY_ID[sid].get("edibility") in DANGEROUS
            ]
            if not named_dangerous:
                continue
            link = app._resolve_lookalike(label, source_id)
            if link and BY_ID[link].get("edibility") in EDIBLE:
                failures.append({
                    "page": source_id, "label": label,
                    "named": named_dangerous, "linked": link,
                    "linked_edibility": BY_ID[link].get("edibility"),
                })
        self.assertEqual([], failures, "deadly look-alike linked to an edible species")

    def test_no_self_links(self):
        self.assertEqual(
            [], [(sid, la["name"]) for sid, la in LABELS
                 if app._resolve_lookalike(la, sid) == sid]
        )


class Regressions(unittest.TestCase):
    """Exact labels that used to resolve to the wrong species."""

    CASES = [
        # (page, label, expected)
        ("sparassis-crispa", "Gyromitra esculenta (False morel)", "gyromitra-esculenta"),
        ("morchella-conica", "Gyromitra esculenta (False morel)", "gyromitra-esculenta"),
        ("morchella-angusticeps", "Gyromitra esculenta (False morel)", "gyromitra-esculenta"),
        ("morchella-angusticeps", "Verpa bohemica (early morel)", "verpa-bohemica"),
        ("chlorophyllum-brunneum",
         "Chlorophyllum molybdites (green-spored parasol)", "chlorophyllum-molybdites"),
        ("chlorophyllum-rhacodes",
         "Chlorophyllum molybdites (green-spored parasol)", "chlorophyllum-molybdites"),
        ("macrolepiota-excoriata",
         "Chlorophyllum molybdites (green-spored parasol)", "chlorophyllum-molybdites"),
        ("lepiota-cristata", "Lepiota brunneoincarnata (deadly parasol)",
         "lepiota-brunneoincarnata"),
        ("armillaria-mellea", "Galerina marginata (deadly galerina)", "galerina-marginata"),
        ("flammulina-velutipes", "Galerina marginata", "galerina-marginata"),
    ]

    def test_known_labels(self):
        for source_id, label, expected in self.CASES:
            with self.subTest(label=label, page=source_id):
                self.assertEqual(expected, app._resolve_lookalike(label, source_id))

    def test_unknown_species_does_not_guess(self):
        # An Agaricus we do not carry: link nothing, but offer the genus.
        self.assertEqual((None, "agaricus"), app._RESOLVER.resolve("Agaricus species", "x"))
        # A species we do not carry at all: no link, no invented genus page.
        self.assertEqual((None, None),
                         app._RESOLVER.resolve("Tricholomopsis rutilans", "x"))


class GenusBrowse(unittest.TestCase):
    def test_unresolved_labels_offer_a_genus_when_it_would_show_more(self):
        """A label naming a genus we carry must offer that genus to browse --
        unless the genus holds only the page itself, where browsing would show
        nothing new."""
        resolver = app._RESOLVER
        silent = []
        for s in SPECIES:
            for la in (s.get("lookalikes") or []):
                link, genus = resolver.resolve(la["name"], s["id"])
                if link or genus:
                    continue
                first = slug(la["name"]).split()[0]
                others = [i for i in resolver.genera.get(first, []) if i != s["id"]]
                if others:
                    silent.append((s["name"], la["name"], first, others))
        self.assertEqual([], silent)

    def test_browse_target_exists_in_catalog(self):
        for source_id, label in LABELS:
            _, genus = app._RESOLVER.resolve(label, source_id)
            if genus:
                self.assertTrue(
                    any(s["scientific_name"].lower().startswith(genus)
                        for s in SPECIES),
                    "%r offered genus %r with no species" % (label, genus),
                )

    def test_genus_filter_returns_only_that_genus(self):
        out = app.search({"q": "genus:amanita"})
        self.assertTrue(out)
        self.assertTrue(all(s["scientific_name"].lower().startswith("amanita") for s in out))

    def test_genus_filter_combines_with_other_filters(self):
        out = app.search({"q": "genus:amanita", "edibility": "deadly"})
        self.assertTrue(out)
        self.assertTrue(all(s["edibility"] == "deadly" for s in out))
        self.assertTrue(all(s["scientific_name"].lower().startswith("amanita") for s in out))


class GroupLabels(unittest.TestCase):
    """Broad group labels browse a genus. They must never open one species:
    "Young Amanita" is not Amanita virosa, and "Gyromitra (False morels)" is
    not one false morel."""

    def test_every_group_label_returns_no_link(self):
        for label in GROUP_LABELS:
            with self.subTest(label=label):
                for page in ("some-other-species", "amanita-muscaria", "gyromitra-esculenta"):
                    link, _ = app._RESOLVER.resolve(label, page)
                    self.assertIsNone(link, "%r linked to %s" % (label, link))

    def test_named_review_cases_browse_their_genus(self):
        for label, genus in (("Gyromitra (False morels)", "gyromitra"),
                             ("Amanita (white species)", "amanita"),
                             ("Young Amanita", "amanita"),
                             ("Young Amanita eggs", "amanita")):
            with self.subTest(label=label):
                self.assertEqual((None, genus),
                                 app._RESOLVER.resolve(label, "some-other-species"))

    def test_every_group_label_browses_a_genus_we_carry(self):
        for label, genus in GROUP_LABELS.items():
            with self.subTest(label=label):
                self.assertTrue(app._RESOLVER.genera.get(genus),
                                "%r browses a genus not in the catalog" % label)
                self.assertEqual((None, genus),
                                 app._RESOLVER.resolve(label, "some-other-species"))

    def test_no_browse_when_only_this_page_is_in_the_genus(self):
        # Gyromitra holds one species; on that page there is nothing to browse.
        self.assertEqual((None, None),
                         app._RESOLVER.resolve("Gyromitra (False morels)", "gyromitra-esculenta"))
        self.assertEqual((None, None),
                         app._RESOLVER.resolve("Sarcoscypha (scarlet cup)", "sarcoscypha-austriaca"))

    def test_catalog_group_labels_never_become_links(self):
        bad = [(s["id"], la["name"]) for s in SPECIES
               for la in (s.get("lookalikes") or [])
               if la["name"] in GROUP_LABELS and app._resolve_lookalike(la["name"], s["id"])]
        self.assertEqual([], bad)

    def test_api_payload_offers_browse_not_link(self):
        for s in SPECIES:
            for la in (s.get("lookalikes") or []):
                if la["name"] in GROUP_LABELS:
                    entry = next(x for x in app.with_image(s)["lookalikes"]
                                 if x["name"] == la["name"])
                    with self.subTest(page=s["id"], label=la["name"]):
                        self.assertIsNone(entry.get("link"))
                        browseable = app._RESOLVER._browseable(GROUP_LABELS[la["name"]], s["id"])
                        self.assertEqual(browseable, "browse" in entry)
                    return
        self.skipTest("no group label is used as a look-alike in this catalog")


if __name__ == "__main__":
    unittest.main()
