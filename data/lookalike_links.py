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

# Group labels with one obvious representative in the index.
LABELS = {
    "Amanita 'egg'": "amanita-phalloides",
    "Amanita (white species)": "amanita-virosa",
    "Armillaria species": "armillaria-mellea",
    "Clustered Polyporus (Meripilus)": "meripilus-giganteus",
    "Crepidotus species": "crepidotus-mollis",
    "Edible Russulas (e.g. R. cyanoxantha)": "russula-cyanoxantha",
    "Gymnopilus species": "gymnopilus-junonius",
    "Gyromitra (False morels)": "gyromitra-esculenta",
    "Hygrocybe / waxcaps": "hygrocybe-conica",
    "Infundibulicybe / Lepista species": "infundibulicybe-gibba",
    "Inocybe species": "inocybe-erubescens",
    "Omphalotus species (Jack-o'-lanterns)": "omphalotus-olearius",
    "Other birch conks (Fomitopsis, Piptoporus)": "fomitopsis-betulina",
    "Other gray Tricholoma": "tricholoma-terreum",
    "Other Pholiota (e.g. P. aurivella, P. squarrosa)": "pholiota-squarrosa",
    "Phallus species": "phallus-impudicus",
    "Pleurotus (oysters)": "pleurotus-ostreatus",
    "Puffballs": "lycoperdon-perlatum",
    "Sarcoscypha (scarlet cup)": "sarcoscypha-austriaca",
    "Scleroderma (earthballs)": "scleroderma-citrinum",
    "Tylopilus / bitter boletes": "tylopilus-felleus",
    "Young Agaricus": "agaricus-campestris",
    "Young Amanita": "amanita-virosa",
    "Young Amanita eggs": "amanita-virosa",
    "Amanita buttons (destroying angel etc.)": "amanita-bisporigera",
    "Amanita 'egg' (young death cap/destroying angel)": "amanita-phalloides",
    "Young Armillaria / Clitocybe": "armillaria-mellea",
}

GENUS_WORDS = {
    "russulas": "russula", "milkcaps": "lactarius", "corals": "ramaria",
    "truffles": "tuber", "waxcaps": "hygrocybe",
}
GENUS_REP = {
    "verpa": "verpa-bohemica", "calvatia": "calvatia-gigantea",
    "galerina": "galerina-marginata", "morchella": "morchella-esculenta",
    "psilocybe": "psilocybe-cubensis",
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
    def __init__(self, species):
        self._cache = {}
        self.ids = {s["id"] for s in species}
        self.sci, self.terms, self.genera = {}, {}, {}
        for s in species:
            self.sci.setdefault(slug(s["scientific_name"]), s["id"])
            g = slug(s["scientific_name"]).split()[0]
            self.genera.setdefault(g, []).append(s["id"])
        for s in species:
            for t in [s["name"]] + list(s.get("aliases") or []):
                if len(slug(t)) >= 4:
                    self.terms.setdefault(slug(t), s["id"])
        for k, v in SYNONYMS.items():
            if v in self.ids:
                self.sci.setdefault(k, v)

    def resolve(self, name, source_id=None):
        """Return (species_id or None, genus to browse or None)."""
        key = (name, source_id)
        if key not in self._cache:
            self._cache[key] = self._resolve(name, source_id)
        return self._cache[key]

    def _resolve(self, name, source_id):
        n = slug(name)
        if not n:
            return None, None

        def ok(sid):
            return sid in self.ids and sid != source_id

        # 1) Scientific names always beat common names: "Gyromitra esculenta
        #    (False morel)" must not match the alias "morel".
        hits = [t for t in self.sci if _has(t, n) and ok(self.sci[t])]
        if hits:
            return self.sci[min(hits, key=lambda t: (n.index(t), -len(t)))], None
        # 2) Curated group labels.
        if ok(LABELS.get(name)):
            return LABELS[name], None
        genus = self._genus(n, source_id)
        # 3) An exact species we do not carry: genus only, never a guess.
        m = re.match(r"([A-Z][a-z]+) ([a-z]{4,})\b", name)
        if m and m.group(2) not in _NOT_EPITHET and self._latin(m.group(1)):
            return None, genus
        if slug(name).split()[0] in self._EXTRA:
            return None, genus
        # 4) Exact or longest whole-phrase common name.
        hits = [t for t in self.terms if _has(t, n) and ok(self.terms[t])]
        if hits:
            return self.terms[max(hits, key=len)], None
        # 5) Genus groups.
        if genus:
            rep = GENUS_REP.get(genus)
            if ok(rep):
                return rep, None
            others = [i for i in self.genera[genus] if i != source_id]
            if len(others) == 1:
                return others[0], None
        return None, genus

    # Genera used in labels that have no species in the index.
    _EXTRA = {"astraeus", "cerioporus", "aleuria", "dacrymyces", "mutinus",
              "tricholomopsis", "clavaria", "pisolithus", "elaphomyces"}

    def _latin(self, word):
        w = word.lower()
        return w in self.genera or w in self._EXTRA

    def _genus(self, n, source_id):
        for w in n.split():
            g = GENUS_WORDS.get(w, w)
            if any(i != source_id for i in self.genera.get(g, [])):
                return g
        return None
