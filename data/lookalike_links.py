# -*- coding: utf-8 -*-
"""Resolve free-text lookalike labels to species ids or a genus to browse.

Safety rule: a label that names an exact species must never open a different
one. If that species is not in the index we offer its genus, not a guess.
"""
import re

# Old names, spellings and synonyms -> the id we carry.
SYNONYMS = {
    "lepista nuda": "clitocybe-nuda",
    "clitocybe gibba": "infundibulicybe-gibba",
    "psilocybe cynescens": "psilocybe-cyanescens",
    "auricularia polytricha": "auricularia-cornea",
    "gomphus floccosus": "turbinellus-floccosus",
    "amanita smithiana": "amerenia-smithiana",
    "panaeolus foenisecii": "panaeolus-cinctulus-foenisecii",
    "leccinum scabrum": "leccinum-scrobum",
    "piptoporus betulinus": "fomitopsis-betulina",
}

# Group labels. Each maps to the genera the label covers, so a group browses
# every genus it names and never opens one species: "Young Amanita" must not
# open Amanita virosa as though it were the answer. A label that names several
# genera, or a group that spans them ("Puffballs" = Calvatia + Lycoperdon),
# lists all of them rather than implying one genus stands for the whole group.
# An empty tuple is deliberate: the group cannot be represented by any genus we
# carry ("bitter boletes" outside Tylopilus are not in the index), so the label
# is left with no link and no browse instead of a misleading destination. The
# entry also stops the common-name fallback from linking such a label to one
# species by accident.
GROUP_LABELS = {
    "Amanita 'egg'": ("amanita",),
    "Amanita (white species)": ("amanita",),
    "Amanita 'egg' (young death cap/destroying angel)": ("amanita",),
    "Amanita buttons (destroying angel etc.)": ("amanita",),
    "Young Amanita": ("amanita",),
    "Young Amanita eggs": ("amanita",),
    "Armillaria species": ("armillaria",),
    "Clustered Polyporus (Meripilus)": ("meripilus",),
    "Crepidotus species": ("crepidotus",),
    "Edible Russulas (e.g. R. cyanoxantha)": ("russula",),
    "Gymnopilus species": ("gymnopilus",),
    "Gyromitra (False morels)": ("gyromitra",),
    "Hygrocybe / waxcaps": ("hygrocybe", "gliophorus"),
    "Infundibulicybe / Lepista species": ("infundibulicybe", "clitocybe"),
    "Inocybe species": ("inocybe",),
    "Omphalotus (jack-o'-lantern)": ("omphalotus",),
    "Omphalotus species (Jack-o'-lanterns)": ("omphalotus",),
    "Other Pholiota (e.g. P. aurivella, P. squarrosa)": ("pholiota",),
    "Other birch conks (Fomitopsis, Piptoporus)": ("fomitopsis",),
    "Other gray Tricholoma": ("tricholoma",),
    "Phallus species": ("phallus",),
    "Pleurotus (oysters)": ("pleurotus",),
    "Puffballs": ("calvatia", "lycoperdon"),
    "Sarcoscypha (scarlet cup)": ("sarcoscypha",),
    "Scleroderma (earthballs)": ("scleroderma",),
    "Tylopilus / bitter boletes": (),
    "Young Agaricus": ("agaricus",),
    "Young Armillaria / Clitocybe": ("armillaria", "clitocybe"),
}

GENUS_WORDS = {
    "russulas": "russula", "milkcaps": "lactarius", "corals": "ramaria",
    "truffles": "tuber", "waxcaps": "hygrocybe",
}
_NOT_EPITHET = {
    "species", "group", "corals", "eggs", "buttons", "spp", "waxcaps",
    "smut", "russulas", "tricholoma", "lactarius", "mycena",
}


def slug(s):
    return re.sub(r"[^a-z0-9]+", " ", str(s).lower()).strip()


def _has(term, text):
    # Both are slugs, so padding with spaces gives whole-word matching.
    return " " + term + " " in " " + text + " "


class Resolver:
    """Resolve labels to ids or genera, deterministically.

    Two species can legitimately claim the same term -- "deadly galerina" is
    both Galerina marginata's name and G. autumnalis' alias -- so *which* one a
    lookup table ends up pointing at must not depend on the order rows arrive
    in. A file, a Postgres result set and a shuffled list must all resolve every
    label identically, or the same deploy would link different species
    depending on its data source. Every table below is therefore built in an
    explicit total order: species by id, a species' own name ahead of another
    species' alias, then the term itself.
    """

    def __init__(self, species):
        self._cache = {}
        # ids are unique, so this sort is total: every table below is built in
        # the same order whatever order the catalogue is in.
        rows = sorted(species, key=lambda s: s["id"])
        self.ids = {s["id"] for s in rows}
        self.sci, self.terms, self.genera = {}, {}, {}
        for s in rows:
            self.sci.setdefault(slug(s["scientific_name"]), s["id"])
            g = slug(s["scientific_name"]).split()[0]
            self.genera.setdefault(g, []).append(s["id"])
        for k, v in sorted(SYNONYMS.items()):
            if v in self.ids:
                self.sci.setdefault(k, v)

        # Common-name claims. 22 terms are claimed by more than one species --
        # "deadly galerina" is Galerina marginata's name and G. autumnalis'
        # alias; "deadly webcap" is the name of *both* Cortinarius species. A
        # term is only turned into a species link when the data settles it:
        #
        #   * one species carries it as its own name  -> that species (a name
        #     beats another species' alias; this is the legitimate priority);
        #   * otherwise the data cannot name one species -> `ambiguous`, and the
        #     label offers every genus its claimants sit in, or refuses when
        #     there is no genus to offer. Never an arbitrary species.
        claims = {}
        for s in rows:
            g = slug(s["scientific_name"]).split()[0]
            claims.setdefault(slug(s["name"]), []).append((True, g, s["id"]))
            for a in sorted(s.get("aliases") or []):
                claims.setdefault(slug(a), []).append((False, g, s["id"]))
        self.ambiguous = {}
        # term -> every species that claims it. The pair builder uses this so a
        # label the resolver will not pin on one species still compares against
        # all of the candidates the data offers.
        self.term_claimants = {}
        for term, claimants in sorted(claims.items()):
            if len(term) < 4:
                continue
            self.term_claimants[term] = tuple(sorted({sid for _n, _g, sid in claimants}))
            owners = sorted({sid for is_name, _g, sid in claimants if is_name})
            if len(owners) == 1:
                self.terms[term] = owners[0]
                continue
            if not owners and len({sid for _n, _g, sid in claimants}) == 1:
                self.terms[term] = claimants[0][2]
                continue
            self.ambiguous[term] = tuple(sorted({g for _n, g, _sid in claimants}))

    def resolve(self, name, source_id=None):
        """Return (species_id or None, tuple of genera to browse).

        Exactly one of the two is ever populated: a label that names a species
        links to it, and a label that names a group links to nothing and
        browses the genera it covers.
        """
        key = (name, source_id)
        if key not in self._cache:
            self._cache[key] = self._resolve(name, source_id)
        return self._cache[key]

    def _resolve(self, name, source_id):
        n = slug(name)
        if not n:
            # A label with no alphanumerics: nothing to link and nothing to
            # browse. Still a tuple, so every caller can unpack the same way.
            return None, ()

        def ok(sid):
            return sid in self.ids and sid != source_id

        # 1) Scientific names always beat common names: "Gyromitra esculenta
        #    (False morel)" must not match the alias "morel".
        #    The ordering is explicit -- earliest occurrence in the label, then
        #    the longest term, then the term itself -- so the answer cannot
        #    depend on the iteration order of self.sci.
        hits = [t for t in self.sci if _has(t, n) and ok(self.sci[t])]
        if hits:
            return self.sci[min(hits, key=lambda t: (n.index(t), -len(t), t))], ()
        # 2) Curated group labels browse every genus they cover, minus any that
        #    would only show this page. They never link to one species.
        group = GROUP_LABELS.get(name)
        if group is not None:
            return None, tuple(g for g in group if self._browseable(g, source_id))
        genus = self._genus(n, source_id)
        # 3) An exact species we do not carry: genus only, never a guess.
        m = re.match(r"([A-Z][a-z]+) ([a-z]{4,})\b", name)
        if m and m.group(2) not in _NOT_EPITHET and self._latin(m.group(1)):
            return None, (genus,) if genus else ()
        if slug(name).split()[0] in self._EXTRA:
            return None, (genus,) if genus else ()
        # 4) Exact or longest whole-phrase common name.
        #    Longest term wins; equal-length terms are decided by earliest
        #    occurrence in the label and then by the term itself, never by
        #    dictionary order. A term the data cannot settle contributes the
        #    genera its claimants sit in, and never one of the species.
        match = self._term_match(n, source_id)
        if match:
            _term, sid, genera = match
            if sid is not None:
                return sid, ()
            return None, tuple(g for g in genera if self._browseable(g, source_id))
        # 5) Genus groups. A label naming a genus we carry is browsed as that
        #    genus; it is never turned into a link to one of its species.
        return None, (genus,) if genus else ()

    # Genera used in labels that have no species in the index.
    _EXTRA = {"astraeus", "cerioporus", "aleuria", "dacrymyces", "mutinus",
              "tricholomopsis", "clavaria", "pisolithus", "elaphomyces"}

    def _term_match(self, n, source_id=None):
        """Best whole-phrase term match: (term, species_id or None, genera).

        `source_id=None` disables the self-exclusion, so a caller can ask which
        terms a label matches without hiding the page it is shown on.
        """
        candidates = []
        for t, sid in self.terms.items():
            if _has(t, n) and (source_id is None or (sid in self.ids and sid != source_id)):
                candidates.append(((-len(t), n.index(t), t), t, sid, ()))
        for t, genera in self.ambiguous.items():
            if _has(t, n):
                candidates.append(((-len(t), n.index(t), t), t, None, genera))
        if not candidates:
            return None
        _key, term, sid, genera = min(candidates, key=lambda c: c[0])
        return term, sid, genera

    def claimants(self, name):
        """Every species that claims the term this label matched, sorted.

        The candidates behind a group or ambiguous label. Empty when the label
        names no term we carry, so a caller can tell "these species claim this
        name" from "this name means nothing to us".
        """
        n = slug(name)
        if not n:
            return ()
        match = self._term_match(n, None)
        if not match:
            return ()
        return self.term_claimants.get(match[0], ())

    def _latin(self, word):
        w = word.lower()
        return w in self.genera or w in self._EXTRA

    def _browseable(self, genus, source_id):
        """True when browsing `genus` shows something other than this page."""
        return any(i != source_id for i in self.genera.get(genus, []))

    def _genus(self, n, source_id):
        for w in n.split():
            g = GENUS_WORDS.get(w, w)
            if any(i != source_id for i in self.genera.get(g, [])):
                return g
        return None
