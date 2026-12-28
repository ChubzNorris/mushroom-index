# -*- coding: utf-8 -*-
"""Traits a photo often misses, normalised so answers can rerank a shortlist.

Each trait is {"match": [...], "near": [...]}: `match` counts as agreement,
`near` counts as neither agreement nor conflict. Anything we have not recorded
is left out, so a gap in the data never counts against a species.
"""

QUESTIONS = [
    {"key": "spore_print", "label": "Spore print color", "options": [
        ["white", "White or cream"], ["yellow", "Yellow or ochre"],
        ["pink", "Pink"], ["brown", "Brown or olive-brown"],
        ["rusty", "Rusty brown"], ["purple", "Purple-brown"],
        ["black", "Black"], ["green", "Green"], ["lilac", "Lilac-gray"]]},
    {"key": "ring", "label": "Ring on the stem", "options": [
        ["yes", "Yes"], ["no", "No"]]},
    {"key": "volva", "label": "Cup at the base", "options": [
        ["yes", "Yes"], ["no", "No, I dug up the base"]]},
    {"key": "bruising", "label": "Color when bruised or cut", "options": [
        ["blue", "Blue"], ["red", "Pink or red"], ["yellow", "Yellow"],
        ["black", "Black"], ["brown", "Brown"]]},
    {"key": "substrate", "label": "Growing on", "options": [
        ["ground", "Soil or leaf litter"], ["wood", "Wood, stump or tree"],
        ["woodchips", "Wood chips"], ["dung", "Dung"]]},
    {"key": "tree", "label": "Nearest tree", "options": []},  # filled by app.py
]

# record value -> (match groups, near groups)
_SPORE = {
    "white": (["white"], []), "cream": (["white"], ["yellow"]),
    "pinkish-cream": (["pink", "white"], []),
    "yellow": (["yellow"], ["white"]), "pale-yellow": (["yellow"], ["white"]),
    "pale yellow": (["yellow"], ["white"]), "ochre": (["yellow"], ["rusty", "brown"]),
    "yellow-brown": (["yellow", "brown"], ["rusty"]),
    "pink": (["pink"], []), "pinkish brown": (["pink"], ["brown"]),
    "brown": (["brown"], ["rusty", "purple"]),
    "dark brown": (["brown"], ["purple", "black"]),
    "cinnamon-brown": (["brown"], ["rusty"]),
    "olive": (["brown"], []), "olive-brown": (["brown"], []),
    "rust": (["rusty"], ["brown"]), "rusty-brown": (["rusty"], ["brown"]),
    "rusty-orange": (["rusty"], ["brown"]),
    "purple-brown": (["purple"], ["black", "brown"]),
    "dark purple-brown": (["purple"], ["black", "brown"]),
    "purple-black": (["purple", "black"], []),
    "black": (["black"], ["purple"]), "blackish": (["black"], ["purple"]),
    "green": (["green"], []), "lilac-gray": (["lilac"], ["white"]),
}
_SUBSTRATE = {
    "ground": (["ground"], []), "soil": (["ground"], []),
    "litter": (["ground"], ["woodchips"]), "leaf litter": (["ground"], ["woodchips"]),
    "sand": (["ground"], []), "sandy soil": (["ground"], []),
    "compost": (["ground"], ["dung", "woodchips"]),
    "deadwood": (["wood"], ["woodchips", "ground"]),
    "buried wood": (["wood", "ground"], ["woodchips"]),
    "roots": (["wood", "ground"], []),
    "woodchips": (["woodchips"], ["wood", "ground"]),
    "woodchip": (["woodchips"], ["wood", "ground"]),
    "dung": (["dung"], ["ground"]),
}
# Rings that are thin or drop off: "no" is never evidence against these.
_RING_VARIES = {
    "galerina-marginata", "galerina-autumnalis", "agaricus-campestris",
    "tricholoma-matsutake", "pholiotina-rugosa", "psilocybe-stuntzii",
    "lepiota-brunneoincarnata", "lepiota-subincarnata",
}

# Only where the species notes describe it. Milk color is not bruising.
_BRUISING = {}
for _c, _ids in {
    "blue": """psilocybe-cubensis psilocybe-semilanceata psilocybe-cyanescens
        psilocybe-azurescens psilocybe-caerulescens psilocybe-baeocystis
        psilocybe-ovoideocystidiata psilocybe-stuntzii psilocybe-allenii
        psilocybe-weraroa psilocybe-serbica panaeolus-cyanescens
        pluteus-salicinus boletus-bicolor boletus-luridiformis
        boletus-sensibilis imleria-badia gyroporus-cyanescens gyroporus-lacteus
        gyroporus-phaeocyanescens""",
    "yellow": "agaricus-xanthodermus agaricus-arvensis",
    "red": "amanita-rubescens inocybe-erubescens daedaleopsis-confragosa",
    "black": """meripilus-giganteus meripilus-sumstinei hygrocybe-conica
        russula-nigricans leccinum-aurantiacum""",
    "brown": "ganoderma-applanatum paxillus-involutus cortinarius-traganus",
}.items():
    for _i in _ids.split():
        _BRUISING.setdefault(_i, []).append(_c)
_BRUISING["leccinum-aurantiacum"].append("red")
_BRUISING["chlorophyllum-brunneum"] = ["yellow", "red"]

HARDWOODS = {"oak", "birch", "beech", "aspen", "poplar", "willow", "hazel",
             "chestnut", "maple", "alder", "hickory", "tanoak", "madrone",
             "eucalyptus"}
CONIFERS = {"pine", "fir", "spruce", "hemlock", "larch", "cedar", "douglas-fir"}


def _t(pair):
    return {"match": pair[0], "near": pair[1]}


def traits_for(s):
    out = {}
    sp = _SPORE.get(s.get("spore_print"))
    if sp:
        out["spore_print"] = _t(sp)
    stem = s.get("stem") or {}
    ring, volva = stem.get("ring"), stem.get("volva")
    if s["id"] in _RING_VARIES:
        out["ring"] = _t((["yes"], ["no"]))
    elif ring is not None:
        # Rings fall off, so "no ring" never rules a ringed species out.
        out["ring"] = _t((["yes"], ["no"]) if ring else (["no"], []))
    if volva is not None:
        # Cups stay in the soil, so "no cup" never rules one out either.
        out["volva"] = _t((["yes"], ["no"]) if volva else (["no"], []))
    if s["id"] == "amerenia-smithiana":  # swollen, rooting base, no clean cup
        out["volva"] = _t(([], ["yes", "no"]))
    br = _BRUISING.get(s["id"])
    if br:
        out["bruising"] = _t((br, []))
    sub = _SUBSTRATE.get(s.get("substrate"))
    if sub:
        out["substrate"] = _t(sub)
    hosts = set(s.get("host_trees") or [])
    if s.get("ecology") == "mycorrhizal" and hosts:
        # A recorded group ("hardwoods") expands to its species, so answering
        # with any of them is agreement. The reverse is a near miss, not a
        # conflict: "hardwoods" when we recorded only oak.
        match = set(hosts)
        if "hardwoods" in hosts:
            match |= HARDWOODS
        if "conifers" in hosts:
            match |= CONIFERS
        near = set()
        if (hosts & HARDWOODS) and "hardwoods" not in hosts:
            near.add("hardwoods")
        if (hosts & CONIFERS) and "conifers" not in hosts:
            near.add("conifers")
        out["tree"] = _t((sorted(match), sorted(near - match)))
    return out
