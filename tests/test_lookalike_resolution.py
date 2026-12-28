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
import random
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
        self.assertEqual((None, ("agaricus",)), app._RESOLVER.resolve("Agaricus species", "x"))
        # A species we do not carry at all: no link, no invented genus page.
        self.assertEqual((None, ()),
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
                if la["name"] in GROUP_LABELS:
                    continue          # curated groups are covered by GroupLabels
                link, genera = resolver.resolve(la["name"], s["id"])
                if link or genera:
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
    """Broad group labels browse a genus and never open one species: "Young
    Amanita" is not Amanita virosa, and "Gyromitra (False morels)" is not one
    false morel. A group that spans several genera browses all of them."""

    MIXED = {
        "Puffballs": ("calvatia", "lycoperdon"),
        "Young Armillaria / Clitocybe": ("armillaria", "clitocybe"),
        "Hygrocybe / waxcaps": ("hygrocybe", "gliophorus"),
        "Infundibulicybe / Lepista species": ("infundibulicybe", "clitocybe"),
    }
    # Groups we cannot represent with the genera we carry: no browse at all,
    # rather than implying one genus stands for the whole group.
    NOT_REPRESENTABLE = ("Tylopilus / bitter boletes",)

    def test_every_group_label_returns_no_link(self):
        for label in GROUP_LABELS:
            with self.subTest(label=label):
                for page in ("some-other-species", "amanita-muscaria", "gyromitra-esculenta"):
                    link, _ = app._RESOLVER.resolve(label, page)
                    self.assertIsNone(link, "%r linked to %s" % (label, link))

    def test_named_review_cases_browse_their_genus(self):
        for label, genera in (("Gyromitra (False morels)", ("gyromitra",)),
                              ("Amanita (white species)", ("amanita",)),
                              ("Young Amanita", ("amanita",)),
                              ("Young Amanita eggs", ("amanita",))):
            with self.subTest(label=label):
                self.assertEqual((None, genera),
                                 app._RESOLVER.resolve(label, "some-other-species"))

    def test_mixed_groups_browse_every_genus_they_cover(self):
        for label, genera in self.MIXED.items():
            with self.subTest(label=label):
                self.assertEqual((None, genera),
                                 app._RESOLVER.resolve(label, "some-other-species"))

    def test_a_group_we_cannot_represent_offers_nothing(self):
        for label in self.NOT_REPRESENTABLE:
            with self.subTest(label=label):
                self.assertEqual((), GROUP_LABELS[label])
                self.assertEqual((None, ()),
                                 app._RESOLVER.resolve(label, "some-other-species"))

    def test_every_group_label_browses_a_genus_we_carry(self):
        for label, genera in GROUP_LABELS.items():
            with self.subTest(label=label):
                for genus in genera:
                    self.assertTrue(app._RESOLVER.genera.get(genus),
                                    "%r browses a genus not in the catalog" % label)
                self.assertEqual((None, genera),
                                 app._RESOLVER.resolve(label, "some-other-species"))

    def test_no_browse_when_only_this_page_is_in_the_genus(self):
        # Gyromitra holds one species; on that page there is nothing to browse.
        self.assertEqual((None, ()),
                         app._RESOLVER.resolve("Gyromitra (False morels)", "gyromitra-esculenta"))
        self.assertEqual((None, ()),
                         app._RESOLVER.resolve("Sarcoscypha (scarlet cup)", "sarcoscypha-austriaca"))

    def test_a_mixed_group_drops_only_the_genus_that_is_this_page(self):
        # Hygrocybe holds a single species, so from that page the waxcap group
        # still offers its other genus.
        self.assertEqual((None, ("gliophorus",)),
                         app._RESOLVER.resolve("Hygrocybe / waxcaps", "hygrocybe-conica"))
        # From a Lycoperdon page both genera still have something to show,
        # because Lycoperdon itself holds a second species.
        self.assertEqual((None, ("calvatia", "lycoperdon")),
                         app._RESOLVER.resolve("Puffballs", "lycoperdon-perlatum"))

    def test_catalog_group_labels_never_become_links(self):
        bad = [(s["id"], la["name"]) for s in SPECIES
               for la in (s.get("lookalikes") or [])
               if la["name"] in GROUP_LABELS and app._resolve_lookalike(la["name"], s["id"])]
        self.assertEqual([], bad)

    def test_api_payload_offers_browse_not_link(self):
        """Every curated group label that the catalog uses: the payload must
        carry no link and exactly the genera that are browseable from that
        page. All 27 labels are checked, not just the first one found."""
        seen, problems = set(), []
        for s in SPECIES:
            labels = [la["name"] for la in (s.get("lookalikes") or [])
                      if la["name"] in GROUP_LABELS]
            if not labels:
                continue
            rec = app.with_image(s)          # the real API payload shape
            for label in labels:
                seen.add(label)
                entry = next(x for x in rec["lookalikes"] if x["name"] == label)
                expected = [g for g in GROUP_LABELS[label]
                            if app._RESOLVER._browseable(g, s["id"])]
                if entry.get("link") is not None:
                    problems.append((s["id"], label, "linked", entry.get("link")))
                if entry.get("browse", []) != expected:
                    problems.append((s["id"], label, "browse", entry.get("browse"), expected))
        self.assertEqual([], problems)
        self.assertEqual(set(GROUP_LABELS), seen,
                         "these curated labels are never exercised: %s"
                         % sorted(set(GROUP_LABELS) - seen))


def catalogue_orders():
    """The catalogue row orders the resolver has to agree on.

    "file" is data/species.py as written; "name" is what data/db.py asks
    Postgres for (ORDER BY name), which is what production serves; the rest are
    plausible variants and shuffles, to catch anything that still leans on
    iteration order.
    """
    orders = {
        "file": list(SPECIES),
        "name": sorted(SPECIES, key=lambda s: s["name"]),
        "name_lower": sorted(SPECIES, key=lambda s: s["name"].lower()),
        "id": sorted(SPECIES, key=lambda s: s["id"]),
        "reversed": list(reversed(SPECIES)),
    }
    for seed in range(5):
        shuffled = list(SPECIES)
        random.Random(seed).shuffle(shuffled)
        orders["shuffle-%d" % seed] = shuffled
    return orders


class OmphalotusLabel(unittest.TestCase):
    """Regression: "Omphalotus (jack-o'-lantern)" used to open one of the two
    Omphalotus species, and *which* one depended on the catalogue row order."""

    LABEL = "Omphalotus (jack-o'-lantern)"

    def test_it_is_a_curated_group_label(self):
        self.assertEqual(("omphalotus",), GROUP_LABELS[self.LABEL])

    def test_the_catalogue_actually_uses_this_label(self):
        used = {la["name"] for s in SPECIES for la in (s.get("lookalikes") or [])}
        self.assertIn(self.LABEL, used, "the regression would be vacuous")

    def test_it_browses_the_genus_and_never_opens_one_species(self):
        pages = [None] + [s["id"] for s in SPECIES if s["id"].startswith("omphalotus")]
        pages += ["pleurotus-ostreatus", "laetiporus-sulphureus"]
        for page in pages:
            with self.subTest(page=page):
                link, genera = app._RESOLVER.resolve(self.LABEL, page)
                self.assertIsNone(link)
                self.assertIn("omphalotus", genera)

    def test_the_browse_reaches_the_species_the_label_used_to_flip_between(self):
        genus = app._RESOLVER.genera["omphalotus"]
        self.assertGreaterEqual(len(genus), 2, "browsing one species is pointless")
        for sid in ("omphalotus-illudens", "omphalotus-olearius"):
            self.assertIn(sid, genus)

    def test_it_resolves_identically_in_every_catalogue_order(self):
        for order, species in catalogue_orders().items():
            with self.subTest(order=order):
                r = app._Resolver(species)
                self.assertEqual((None, ("omphalotus",)),
                                 r.resolve(self.LABEL, "pleurotus-ostreatus"))

    def test_it_no_longer_manufactures_dangerous_pairs(self):
        """The label used to link four pages to omphalotus-olearius."""
        pages = [s["id"] for s in SPECIES
                 if any(la["name"] == self.LABEL for la in (s.get("lookalikes") or []))]
        self.assertGreaterEqual(len(pages), 1)
        for page in pages:
            with self.subTest(page=page):
                entry = next(la for la in next(s for s in SPECIES if s["id"] == page)["lookalikes"]
                             if la["name"] == self.LABEL)
                self.assertIsNone(app._resolve_lookalike(entry["name"], page))


class OrderIndependence(unittest.TestCase):
    """Nothing the resolver answers may depend on the catalogue row order: the
    file, a Postgres result set and a shuffled list must all agree, or the same
    deploy would link different species depending on its data source."""

    @classmethod
    def setUpClass(cls):
        cls.orders = catalogue_orders()
        cls.resolvers = {name: app._Resolver(rows) for name, rows in cls.orders.items()}

    def test_the_lookup_tables_are_identical_in_every_order(self):
        ref = self.resolvers["file"]
        for name, r in self.resolvers.items():
            with self.subTest(order=name):
                self.assertEqual(ref.sci, r.sci)
                self.assertEqual(ref.terms, r.terms)
                self.assertEqual(ref.genera, r.genera)

    def test_every_label_resolves_identically_in_every_order(self):
        labels = [(s["id"], la["name"])
                  for s in SPECIES for la in (s.get("lookalikes") or [])]
        self.assertGreater(len(labels), 500, "catalogue labels missing")
        results = {name: [list(r.resolve(n, sid)) for sid, n in labels]
                   for name, r in self.resolvers.items()}
        ref = results["file"]
        for name, res in results.items():
            with self.subTest(order=name):
                self.assertEqual(ref, res)

    def test_an_ambiguous_term_goes_to_the_species_that_owns_the_name(self):
        """20 terms are claimed by two species. Where one of them carries the
        term as its name and the other only as an alias, the name wins -- in
        every order, and not because a row happened to be read first."""
        expectations = {
            "deadly galerina": "galerina-marginata",     # alias of G. autumnalis
            "false morel": "gyromitra-esculenta",        # alias of Verpa bohemica
            "witches butter": "exidia-glandulosa",       # alias of Trametes gibbosa
            "destroying angel": "amanita-bisporigera",   # alias of A. virosa
            "magic mushroom": "psilocybe-cubensis",      # alias of P. semilanceata
        }
        for name, r in self.resolvers.items():
            with self.subTest(order=name):
                for term, expected in expectations.items():
                    self.assertEqual(expected, r.terms[term])

    def test_a_pure_name_collision_is_still_decided_the_same_way(self):
        """Some terms are genuinely two species' names ("deadly webcap" is both
        C. rubellus' and C. orellanus' name). The data cannot settle it, so the
        rule must at least settle it identically every time."""
        for name, r in self.resolvers.items():
            with self.subTest(order=name):
                self.assertEqual("cortinarius-orellanus", r.terms["deadly webcap"])

    def test_every_group_label_never_links_to_a_species_in_any_order(self):
        # Full sweep (every page) in the file order; a sample of pages elsewhere,
        # so the invariant is checked exhaustively without a slow test.
        pages = [None] + [s["id"] for s in SPECIES]
        sample = [None, "gyromitra-esculenta", "omphalotus-illudens", "amanita-muscaria"]
        for order, r in self.resolvers.items():
            for label in GROUP_LABELS:
                for page in (pages if order == "file" else sample):
                    link, genera = r.resolve(label, page)
                    if link is not None:
                        self.fail("%r linked to %s on %s (%s order)"
                                  % (label, link, page, order))
                    self.assertIsInstance(genera, tuple)

    def test_resolve_always_returns_a_tuple_of_genera(self):
        """The contract is (id or None, tuple) -- never a bare None."""
        for order, r in self.resolvers.items():
            for s in SPECIES:
                for la in (s.get("lookalikes") or []):
                    _, genera = r.resolve(la["name"], s["id"])
                    if not isinstance(genera, tuple):
                        self.fail("%r returned genera=%r (%s order)"
                                  % (la["name"], genera, order))
        for blank in ("", "   ", "---", "!!!"):
            for order, r in self.resolvers.items():
                with self.subTest(order=order, label=blank):
                    self.assertEqual((None, ()), r.resolve(blank, "amanita-muscaria"))

    def test_the_served_pair_membership_is_identical_in_every_order(self):
        """The dangerous-pair set the API derives is the resolver's output seen
        downstream: same membership, whichever order the rows arrive in."""
        saved = list(app.SPECIES)

        def canonical(rows):
            app.SPECIES[:] = rows
            app._RESOLVER.__init__(app.SPECIES)
            return {frozenset((p["a"]["id"], p["b"]["id"]))
                    for p in app.build_lookalike_pairs()}

        self.addCleanup(lambda: (app.SPECIES.__setitem__(slice(None), saved),
                                 app._RESOLVER.__init__(app.SPECIES)))
        ref = canonical(list(SPECIES))
        self.assertTrue(ref, "no dangerous pairs found")
        for name, rows in self.orders.items():
            with self.subTest(order=name):
                self.assertEqual(ref, canonical(list(rows)))


if __name__ == "__main__":
    unittest.main()
