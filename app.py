#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Spore Drop Index - backend server.

Zero-dependency: uses only the Python standard library so it runs anywhere
`python app.py` works (Python 3.7+). Serves a small JSON search API plus the
static frontend.

API
---
GET /api/species            list/search species (query params below)
GET /api/species/<id>       full record for one species
GET /api/facets             available filter values (for building the UI)
GET /api/lookalike-pairs    dangerous cross-species lookalike pairs (safety mode)
GET /                      frontend (index.html)

Query params for /api/species (all optional, combined with AND):
    q            free text  -> matches name, scientific_name, aliases, description
    edibility    one of: deadly, poisonous, inedible, unknown, edible, choice
    habitat      forest | grassland | cultivated
    substrate     ground | deadwood | dung | compost
    ecology      mycorrhizal | saprotrophic | parasitic
    spore_print  e.g. white, brown, green, ... (exact-ish match)
    cap_color    e.g. red, brown, ... (matches any cap color)
    gill_attachment  free | attached | decurrent | pores | n/a
    season       spring | summer | autumn | winter
    potency      low | moderate | high (psychoactive species only)
    regions      north-america | europe | asia | south-america | africa |
                 oceania | global (matches ANY of comma-separated values)
    bioluminescent  true | yes | 1  (species tagged as glow / foxfire fungi)
    host_trees   oak | pine | birch | ... (mycorrhizal host trees; ANY of
                 comma-separated values). Educational associations only.
    sort         name | edibility | random
"""
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
from functools import partial
from PIL import Image, ImageFilter

# Make the data package importable regardless of where the server is launched.
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

# Catalog auto-sync: when DATABASE_URL is set, hash data/species.py and
# reload Postgres only if the file changed (or CATALOG_FORCE_SYNC=1).
# Then prefer Postgres for SPECIES; fall back to the file on any failure.
_SPECIES_SOURCE = "species.py"
_CATALOG_SYNC_STATUS = None
if os.environ.get("DATABASE_URL", "").strip():
    try:
        from data.catalog_sync import boot_sync  # noqa: E402

        _ok, _CATALOG_SYNC_STATUS = boot_sync()
        # After a real catalog rewrite, bust Cloudflare edge cache so users
        # don't keep seeing the previous species list for s-maxage.
        if _ok and (_CATALOG_SYNC_STATUS or {}).get("action") in {
            "migrated",
            "forced",
        }:
            try:
                from data.cdn_purge import purge_after_catalog_change  # noqa: E402

                purge_after_catalog_change()
            except Exception as _purge_err:  # noqa: BLE001
                sys.stderr.write(
                    "[mushroom-index] CDN purge error: %s\n" % _purge_err
                )
    except Exception as _sync_err:  # noqa: BLE001
        sys.stderr.write(
            "[mushroom-index] catalog boot_sync error: %s\n" % _sync_err
        )
try:
    from data.db import try_load_species  # noqa: E402

    SPECIES, _SPECIES_SOURCE = try_load_species()
except Exception as _db_err:  # noqa: BLE001
    from data.species import SPECIES as _FILE_SPECIES  # noqa: E402

    SPECIES = _FILE_SPECIES
    _SPECIES_SOURCE = "species.py"
    if os.environ.get("DATABASE_URL", "").strip():
        sys.stderr.write(
            "[mushroom-index] Postgres load failed (%s); using data/species.py\n"
            % _db_err
        )

# Optional image manifest (written by fetch_images.py). Maps species id ->
# {file, credit, license, source, taxon_id, matched_name}.
def _load_manifest():
    path = os.path.join(HERE, "images", "manifest.json")
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except OSError:
        return {}

MANIFEST = _load_manifest()

# Diagnostics: species present in the dataset but missing from the image
# manifest are SILENTLY dropped from /api/species (and 404 on their detail
# route). That makes "I added a species but it has no image" very hard to
# notice -- the species just disappears or shows no card. Log it loudly at
# startup instead so the next addition without running fetch_images.py /
# regenerating images/manifest.json is immediately visible.
_missing_img = [s["id"] for s in SPECIES if s["id"] not in MANIFEST]
if _missing_img:
    sys.stderr.write(
        "[mushroom-index] WARNING: %d species have no image manifest entry "
        "(excluded from API until images are fetched): %s\n"
        % (len(_missing_img), ", ".join(_missing_img))
    )


def _image_cache_bust(filename):
    """mtime so a same-path byte rewrite (PNG-as-jpg -> real JPEG) is a new URL."""
    path = os.path.join(HERE, "images", filename)
    try:
        return str(int(os.path.getmtime(path)))
    except OSError:
        return "0"


def _public_image_url(filename, origin=""):
    return "%s/images/%s?v=%s" % (origin, filename, _image_cache_bust(filename))


# Image-byte deploys don't rewrite the catalog, so the catalog-change purge
# never runs. Best-effort URL purge on boot when Cloudflare env is present.
try:
    from data.cdn_purge import configured as _cf_configured, purge_urls as _cf_purge_urls

    if _cf_configured():
        _boot_purge = _cf_purge_urls()
        sys.stderr.write("[mushroom-index] boot CDN purge: %s\n" % _boot_purge)
except Exception as _boot_purge_err:  # noqa: BLE001
    sys.stderr.write("[mushroom-index] boot CDN purge error: %s\n" % _boot_purge_err)


# --- AI-assisted identify via Gemini (optional, falls back to local) --------
# If GEMINI_API_KEY is set (Railway env var, never committed), we ask a real
# vision model to pick the closest matches from OUR dataset only -- it is
# given the species list and told to answer strictly from it, so it can't
# invent a species we don't carry. On any failure (no key, network error,
# bad response, rate limit) we fall back to the local visual-similarity
# matcher below so /api/identify never hard-fails.
import base64 as _base64
import urllib.request as _urlreq
import urllib.error as _urlerr

_GEMINI_MODEL = "gemini-3.1-flash-lite"
_GEMINI_URL = (
    "https://generativelanguage.googleapis.com/v1beta/models/"
    + _GEMINI_MODEL + ":generateContent"
)


def _gemini_api_key():
    return os.environ.get("GEMINI_API_KEY", "").strip()


def _gemini_species_catalog():
    """Compact 'id | common name | scientific name' catalog the model must
    choose from, so it can only return species we actually have."""
    return "\n".join(
        "%s | %s | %s" % (s["id"], s["name"], s["scientific_name"]) for s in SPECIES
    )


# Max photos accepted per identify request (UI + API share this intent).
IDENTIFY_MAX_PHOTOS = 5
# Soft per-photo decode budget after multipart parse (bytes).
IDENTIFY_MAX_BYTES_EACH = 8 * 1024 * 1024


def _normalize_upload_paths(upload_path_or_paths):
    """Accept a single path or a list/tuple of paths; return a non-empty list."""
    if isinstance(upload_path_or_paths, (list, tuple)):
        paths = [p for p in upload_path_or_paths if p]
    elif upload_path_or_paths:
        paths = [upload_path_or_paths]
    else:
        paths = []
    if not paths:
        raise ValueError("No upload paths")
    return paths[:IDENTIFY_MAX_PHOTOS]


def _mime_for_image_path(path):
    """Best-effort mime for Gemini inline_data; default jpeg."""
    lower = (path or "").lower()
    if lower.endswith(".png"):
        return "image/png"
    if lower.endswith(".webp"):
        return "image/webp"
    if lower.endswith(".gif"):
        return "image/gif"
    return "image/jpeg"


def identify_by_photo_ai(upload_path_or_paths, top_n=5, timeout=30):
    """Ask Gemini to rank the closest matches from our species catalog.

    Accepts one path or a list of paths (multiple angles of the same mushroom).
    Returns a list of dicts (id/name/scientific_name/edibility/confidence/
    reasoning) or raises on any failure -- caller falls back to the local
    matcher.
    """
    api_key = _gemini_api_key()
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY not set")

    paths = _normalize_upload_paths(upload_path_or_paths)
    n_photos = len(paths)

    if n_photos == 1:
        view_line = (
            "Look at the uploaded photo and pick up to " + str(top_n) + " species "
            "FROM THIS CATALOG ONLY that are the closest visual matches (cap "
            "shape/color, gills/pores, stem, habitat cues visible in the photo)."
        )
    else:
        view_line = (
            "You are given " + str(n_photos) + " photos of the SAME mushroom from "
            "different angles/distances. Use ALL of them together (cap top, gills, "
            "stem, base, habitat cues) and pick up to " + str(top_n) + " species "
            "FROM THIS CATALOG ONLY that best fit the combined evidence. Prefer "
            "matches consistent across photos over a single flattering angle."
        )

    prompt = (
        "You are assisting an EDUCATIONAL mushroom reference app. You are NOT "
        "identifying this mushroom for consumption safety -- never claim certainty "
        "and never suggest it is safe to eat. Below is a catalog of species IDs "
        "this app has entries for, one per line as 'id | common name | scientific "
        "name'. " + view_line + " Do not invent a "
        "species that is not in the catalog. If nothing in the catalog is a "
        "plausible match, return an empty list.\n\n"
        "Respond with ONLY compact JSON (no markdown fences, no prose) in this "
        "exact shape:\n"
        '{"matches": [{"id": "<catalog id>", "confidence": <0.0-1.0>, '
        '"reasoning": "<one short phrase, visible traits only>"}]}\n\n'
        "Catalog:\n" + _gemini_species_catalog()
    )

    parts = [{"text": prompt}]
    for p in paths:
        with open(p, "rb") as f:
            img_b64 = _base64.b64encode(f.read()).decode("ascii")
        parts.append({
            "inline_data": {
                "mime_type": _mime_for_image_path(p),
                "data": img_b64,
            }
        })

    # Multi-image prompts need a bit more wall time on free-tier flash models.
    if n_photos > 1:
        timeout = max(timeout, 45)

    body = json.dumps({
        "contents": [{"parts": parts}],
        "generationConfig": {
            "temperature": 0.1,
            "responseMimeType": "application/json",
        },
    }).encode("utf-8")

    req = _urlreq.Request(
        _GEMINI_URL + "?key=" + api_key,
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with _urlreq.urlopen(req, timeout=timeout) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
    except _urlerr.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:500]
        raise RuntimeError("Gemini HTTP %s: %s" % (e.code, detail))

    try:
        text = payload["candidates"][0]["content"]["parts"][0]["text"]
        parsed = json.loads(text)
        raw_matches = parsed.get("matches", [])
    except (KeyError, IndexError, ValueError) as e:
        raise RuntimeError("Unexpected Gemini response shape: %s" % e)

    by_id = {s["id"]: s for s in SPECIES}
    out = []
    for m in raw_matches[:top_n]:
        sid = m.get("id")
        s = by_id.get(sid)
        if not s:
            continue  # ignore any id Gemini hallucinated outside the catalog
        rec = {
            "id": s["id"],
            "name": s["name"],
            "scientific_name": s["scientific_name"],
            "edibility": s.get("edibility"),
            "confidence": round(float(m.get("confidence", 0)), 3),
            "reasoning": str(m.get("reasoning", ""))[:200],
        }
        img = with_image(s).get("image")
        if img:
            rec["image"] = img
        out.append(rec)
    return out


# --- Photo-based "visual similarity" matcher (local, no external API) -------
# Cheap, dependency-free features (Pillow only): an HSV colour histogram plus
# an edge-density measure. This is NOT identification -- it ranks our indexed
# photos by how much they look like the uploaded one. The UI is required to
# present results as "visually similar", never "this is species X".
import math as _math

def _photo_features(img):
    """Return {hsv: [768 ints], edge: float} for a PIL image."""
    small = img.convert("RGB").resize((64, 64))
    hsv = small.convert("HSV").histogram()  # 256*3 bins
    edge = small.convert("L").filter(ImageFilter.FIND_EDGES).histogram()
    edge_density = sum(i * c for i, c in enumerate(edge)) / float(64 * 64 * 255)
    return {"hsv": hsv, "edge": edge_density}

def _features_from_file(path):
    with open(path, "rb") as f:
        return _photo_features(Image.open(f))

def _dist(a, b):
    """Lower = more visually similar. Combines HSV histogram distance
    (chi-square) with edge-density difference."""
    ha, hb = a["hsv"], b["hsv"]
    chi = 0.0
    for x, y in zip(ha, hb):
        s = x + y
        if s:
            chi += (x - y) ** 2 / s
    chi *= 0.5  # normalise to ~[0, 1]
    edge_diff = abs(a["edge"] - b["edge"])
    return 0.85 * chi + 0.15 * min(edge_diff, 1.0)

# Precompute features for every indexed photo so an upload ranks in O(n).
_PHOTO_FEATURES = {}
for _sid, _meta in MANIFEST.items():
    _p = os.path.join(HERE, "images", _meta.get("file", ""))
    if _p and os.path.isfile(_p):
        try:
            _PHOTO_FEATURES[_sid] = _features_from_file(_p)
        except Exception:
            pass

def identify_by_photo(upload_path_or_paths, top_n=8):
    """Rank indexed species by visual similarity to one or more upload photos.

    Multiple paths are treated as different angles of the same mushroom: we
    take the *best* (lowest) distance per species across uploads, then rank.
    That rewards species that match any strong angle without averaging away
    a clear gill shot with a muddy habitat shot.
    Returns a list of dicts with id/name/edibility/similarity, best first.
    """
    paths = _normalize_upload_paths(upload_path_or_paths)
    queries = [_features_from_file(p) for p in paths]

    scored = []
    for s in SPECIES:
        f = _PHOTO_FEATURES.get(s["id"])
        if not f:
            continue
        # Best match across the user's photos (min distance).
        d = min(_dist(q, f) for q in queries)
        scored.append((d, s))
    if not scored:
        return []
    scored.sort(key=lambda t: t[0])
    lo = scored[0][0]
    hi = max(t[0] for t in scored)
    span = (hi - lo) or 1.0
    out = []
    for d, s in scored[:top_n]:
        sim = 1.0 - (d - lo) / span  # 1.0 = closest match
        rec = {
            "id": s["id"],
            "name": s["name"],
            "scientific_name": s["scientific_name"],
            "edibility": s.get("edibility"),
            "similarity": round(sim, 3),
        }
        img = with_image(s).get("image")
        if img:
            rec["image"] = img
        out.append(rec)
    return out


# --- Lookalike resolver -------------------------------------------------
# Lookalikes are stored as free-text {name, distinguish} with no id link.
# Resolve each to a species id when the named organism is in our dataset so
# the frontend can make the lookalike clickable.
import re as _re

def _slug(s):
    """Lowercase and squash non-alphanumerics to single spaces. Parenthetical
    text is KEPT (separated by spaces) so common names in lookalike labels like
    "Omphalotus (jack-o'-lantern)" or "Cantharellus (chanterelle)" still match
    our aliases ("jack o lantern", "chanterelle") instead of being discarded."""
    s = s.lower().replace('(', ' ').replace(')', ' ')
    return _re.sub(r'[^a-z0-9]+', ' ', s).strip()


def _esc_html(s):
    """Minimal HTML-attribute-safe escaping for server-side meta tag
    injection (no templating engine dependency)."""
    return (
        str(s)
        .replace("&", "&amp;")
        .replace('"', "&quot;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )

# normalized term -> species id (first definition wins)
_LOOKUP = {}
for _s in SPECIES:
    for _t in [_s['name'], _s['scientific_name']] + list(_s.get('aliases', [])):
        _LOOKUP.setdefault(_slug(_t), _s['id'])

# Canonical genus -> species id, used only when a lookalike names a genus we
# have exactly one (or one canonical) species of. Keeps "Psilocybe species",
# "Verpa species", "Young puffballs (Calvatia)", etc. clickable without
# hand-editing every lookalike entry.
_GENUS_MAP = {
    "psilocybe": "psilocybe-cubensis",
    "verpa": "verpa-bohemica",
    "calvatia": "calvatia-gigantea",
    "galerina": "galerina-marginata",
    "morchella": "morchella-esculenta",  # canonical edible morel
}


def _resolve_lookalike(name, source_id=None):
    """Return a species id if `name` clearly refers to a species we have.

    Resolution order: exact slug -> whole-word term match -> a specific
    indexed organism named inside the label -> genus-level fallback.
    `source_id` is excluded so a species never links to itself.
    """
    n = _slug(name)
    if not n:
        return None
    # 1) Exact (slug-collapsed) match on a real name / alias / scientific name.
    if n in _LOOKUP:
        return _LOOKUP[n]
    # 2) Whole-word substring on any lookup term (parenthetical common names,
    #    e.g. "(chanterelle)" or "jack-o'-lantern").
    for cand, sid in _LOOKUP.items():
        if sid != source_id and _re.search(r'\b' + _re.escape(cand) + r'\b', n):
            return sid
    # 3) The label names a specific indexed organism as a phrase
    #    ("Galerina marginata (deadly galerina)", "Agaricus campestris
    #    (field mushroom)", ...). Link to the longest matching term.
    best = None
    best_len = 0
    for sp in SPECIES:
        sid = sp["id"]
        if sid == source_id:
            continue
        for term in [sp["name"], sp["scientific_name"]] + list(sp.get("aliases", [])):
            t = _slug(term)
            if len(t) < 4:
                continue
            if _re.search(r'\b' + _re.escape(t) + r'\b', n) and len(t) > best_len:
                best = sid
                best_len = len(t)
    if best:
        return best
    # 4) Genus-level fallback for single/canonical-species genera.
    for genus, sid in _GENUS_MAP.items():
        if sid != source_id and _re.search(r'\b' + _re.escape(genus) + r'\b', n):
            return sid
    return None


# Shared-taxa deep links to mcpedia.earth (sitemap intersection).
try:
    from data.mcpedia_links import MCPEDIA_LINKS  # noqa: E402
except Exception:  # noqa: BLE001
    MCPEDIA_LINKS = {}


def with_image(s):
    """Return a copy of the species record with an `image` field attached when
    a downloaded photo exists."""
    rec = dict(s)
    meta = MANIFEST.get(s["id"])
    if meta:
        rec["image"] = {
            "url": _public_image_url(meta["file"]),
            "credit": meta.get("credit"),
            "license": meta.get("license"),
            "source": meta.get("source", "iNaturalist"),
        }
    # Make lookalikes clickable when they resolve to a species in the index.
    lookalikes = s.get("lookalikes")
    if lookalikes:
        rec["lookalikes"] = [
            dict(la, link=_resolve_lookalike(la["name"], s["id"])) for la in lookalikes
        ]
    # External collab: only species that exist on mcpedia.earth.
    mcp = MCPEDIA_LINKS.get(s["id"])
    if mcp:
        rec["mcpedia"] = {
            "url": mcp,
            "label": "More on mcpedia.earth",
        }
    return rec

# Vocabulary used for sorting edibility from safest to most dangerous.
EDIBILITY_ORDER = {
    "choice": 0, "edible": 1, "unknown": 2, "inedible": 3,
    "poisonous": 4, "deadly": 5,
}

# Human-friendly labels for edibility badges.
EDIBILITY_LABELS = {
    "choice": "Choice edible",
    "edible": "Edible",
    "unknown": "Unknown",
    "inedible": "Inedible",
    "poisonous": "Poisonous",
    "deadly": "Deadly",
}

# Vocabulary + labels for the psychoactive potency tier (subset of species).
POTENCY_ORDER = {"low": 0, "moderate": 1, "high": 2}
POTENCY_LABELS = {
    "low": "Low potency",
    "moderate": "Moderate potency",
    "high": "High potency",
}

# Controlled vocabulary + labels for the structured region filter.
REGION_LABELS = {
    "north-america": "North America",
    "europe": "Europe",
    "asia": "Asia",
    "south-america": "South America",
    "africa": "Africa",
    "oceania": "Oceania",
    "global": "Global / widespread",
}

# Boolean-ish trait facet: glow / foxfire fungi (curated tag on a subset).
BIOLUM_LABELS = {
    "true": "Bioluminescent only",
}

# Mycorrhizal host-tree associations (educational; not exclusive occurrence).
# Order controls facet chip ordering in the sidebar.
HOST_TREE_LABELS = {
    "oak": "Oak",
    "pine": "Pine",
    "birch": "Birch",
    "beech": "Beech",
    "fir": "Fir",
    "spruce": "Spruce",
    "hemlock": "Hemlock",
    "aspen": "Aspen",
    "poplar": "Poplar",
    "willow": "Willow",
    "hazel": "Hazel",
    "chestnut": "Chestnut",
    "larch": "Larch",
    "cedar": "Cedar",
    "maple": "Maple",
    "alder": "Alder",
    "hickory": "Hickory",
    "douglas-fir": "Douglas-fir",
    "tanoak": "Tanoak",
    "madrone": "Madrone",
    "eucalyptus": "Eucalyptus",
    "hardwoods": "Hardwoods (mixed)",
    "conifers": "Conifers (mixed)",
}


def _matches_filters(s, params):
    # `params` carries single string values from the query (or is {}). A key
    # absent -> None -> means "no filter on this field".

    def eq(key, species_val):
        # True when there's no filter on `key`, or the filter matches the
        # species value.
        f = params.get(key)
        return f is None or f == species_val

    def has_value(key, values):
        # `values` is a list from the species record; the filter value is a
        # single string. Absent filter (None) matches everything.
        v = params.get(key)
        return v is None or v in values

    # Text search across name / scientific / aliases / description.
    q = params.get("q")
    if q:
        q = q.lower()
        host_labels = [
            HOST_TREE_LABELS.get(t, t) for t in s.get("host_trees", [])
        ]
        haystack = " ".join([
            s["name"], s["scientific_name"],
            " ".join(s.get("aliases", [])),
            s.get("description", ""),
            " ".join(s.get("host_trees", [])),
            " ".join(host_labels),
        ]).lower()
        if q not in haystack:
            return False

    if not eq("edibility", s.get("edibility")):
        return False
    if not eq("habitat", s.get("habitat")):
        return False
    if not eq("substrate", s.get("substrate")):
        return False
    if not eq("ecology", s.get("ecology")):
        return False
    if not eq("spore_print", s.get("spore_print")):
        return False
    # Season: species stores a list of seasons it fruits in; the filter is a
    # single value that must appear in that list (bug fix -- this used to be
    # an exact `eq` against the whole list, which could never match).
    if not has_value("season", s.get("season", [])):
        return False

    # Cap color: species stores a list of colors.
    cap_colors = s.get("cap", {}).get("colors", [])
    if not has_value("cap_color", cap_colors):
        return False

    # Gill attachment.
    gill = s.get("gills", {}).get("attachment")
    g_att = params.get("gill_attachment")
    if g_att and gill != g_att:
        return False

    # Potency (psychoactive species only -- exact match, like edibility).
    if not eq("potency", s.get("potency")):
        return False

    # Regions: species stores a list; query param may be comma-separated
    # (array-style, like cap_color) -- matches if ANY requested region is
    # present on the species.
    regions_param = params.get("regions")
    if regions_param:
        requested = {r.strip() for r in regions_param.split(",") if r.strip()}
        species_regions = set(s.get("regions", []))
        if not (requested & species_regions):
            return False

    # Bioluminescent: only filter when the client asks for glow species.
    # Accept true/yes/1; anything else is ignored (no "false-only" mode).
    biolum = params.get("bioluminescent")
    if biolum is not None:
        want = str(biolum).strip().lower() in {"1", "true", "yes", "y", "on"}
        if want and not s.get("bioluminescent"):
            return False

    # Host trees: mycorrhizal associations stored as a list; query may be
    # comma-separated (OR match), same contract as regions.
    host_param = params.get("host_trees")
    if host_param:
        requested = {r.strip() for r in host_param.split(",") if r.strip()}
        species_hosts = set(s.get("host_trees", []))
        if not (requested & species_hosts):
            return False

    return True


def build_facets():
    """Derive the set of selectable filter values from the dataset."""
    def collect(key, fn):
        out = set()
        for s in SPECIES:
            out.update(fn(s))
        return sorted(out)

    facets = {
        "edibility": [{"value": k, "label": EDIBILITY_LABELS[k]} for k in EDIBILITY_ORDER],
        "habitat": collect("habitat", lambda s: [s.get("habitat")] if s.get("habitat") else []),
        "substrate": collect("substrate", lambda s: [s.get("substrate")] if s.get("substrate") else []),
        "ecology": collect("ecology", lambda s: [s.get("ecology")] if s.get("ecology") else []),
        "spore_print": collect("spore_print", lambda s: [s.get("spore_print")] if s.get("spore_print") else []),
        "cap_color": collect("cap_color", lambda s: s.get("cap", {}).get("colors", [])),
        "gill_attachment": collect("gill", lambda s: [s.get("gills", {}).get("attachment")] if s.get("gills", {}).get("attachment") else []),
        "season": sorted({se for s in SPECIES for se in s.get("season", [])}),
        "potency": [{"value": k, "label": POTENCY_LABELS[k]} for k in POTENCY_ORDER
                    if any(s.get("potency") == k for s in SPECIES)],
        "regions": [{"value": k, "label": REGION_LABELS[k]} for k in REGION_LABELS
                    if any(k in s.get("regions", []) for s in SPECIES)],
        "bioluminescent": (
            [{"value": "true", "label": BIOLUM_LABELS["true"]}]
            if any(s.get("bioluminescent") for s in SPECIES)
            else []
        ),
        "host_trees": [
            {"value": k, "label": HOST_TREE_LABELS[k]}
            for k in HOST_TREE_LABELS
            if any(k in s.get("host_trees", []) for s in SPECIES)
        ],
    }
    return facets


# Species permanently excluded (no image assets available; do not return in API responses).
_EXCLUDED_SPECIES = {
    "tricholoma-sanguifluum",
    "laccaria-bijuncta",
    "mycena-virens",
    "pleurotus-grueneri",
    "armillaria-tsugae",
    "pluteus-atramentarius",
    "panaeolus-lapponicus",
    "hygrocybe-purpurascens",
    "amanita-tenuifolia",
}


FACETS = build_facets()


# --- Dangerous lookalike pairs -------------------------------------------
# Walks every species' resolved lookalikes (see _resolve_lookalike above) and
# surfaces cross-species pairs where the safety stakes are real: the two
# species have different edibility and at least one side is poisonous/deadly.
# Pairs where both sides are in the "safe-ish" tier (edible/choice) are not
# the safety-relevant case and are skipped, as are same-edibility pairs.
_DANGEROUS_TIERS = {"poisonous", "deadly"}


def _lookalike_brief(sp):
    rec = {
        "id": sp["id"],
        "name": sp["name"],
        "scientific_name": sp["scientific_name"],
        "edibility": sp.get("edibility"),
    }
    img = with_image(sp).get("image")
    if img:
        rec["image"] = img
    return rec


def build_lookalike_pairs():
    by_id = {s["id"]: s for s in SPECIES}
    seen = set()  # unordered {id, id} pairs already emitted
    pairs = []
    for s in SPECIES:
        for la in s.get("lookalikes", []) or []:
            link = _resolve_lookalike(la["name"], s["id"])
            other = by_id.get(link)
            if not other:
                continue
            a_ed, b_ed = s.get("edibility"), other.get("edibility")
            if a_ed == b_ed:
                continue  # not a cross-tier confusion
            if not (a_ed in _DANGEROUS_TIERS or b_ed in _DANGEROUS_TIERS):
                continue  # e.g. edible vs choice -- not the safety-relevant case
            key = frozenset((s["id"], other["id"]))
            if key in seen:
                continue
            seen.add(key)
            pairs.append({
                "a": _lookalike_brief(s),
                "b": _lookalike_brief(other),
                "distinguish": la.get("distinguish", ""),
            })
    # Most dangerous first (deadly involved, then poisonous), then by name.
    def rank(p):
        eds = {p["a"]["edibility"], p["b"]["edibility"]}
        return (0 if "deadly" in eds else 1, p["a"]["name"])
    pairs.sort(key=rank)
    return pairs


def search(params):
    results = [s for s in SPECIES if _matches_filters(s, params)]
    sort = params.get("sort", "name")
    if sort == "edibility":
        results.sort(key=lambda s: EDIBILITY_ORDER.get(s.get("edibility"), 9))
    elif sort == "random":
        import random
        random.shuffle(results)
    else:  # name
        results.sort(key=lambda s: s["name"].lower())
    return results


class Handler(BaseHTTPRequestHandler):
    server_version = "SporeDropIndex/1.0"

    def _send_json(self, payload, status=200):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        accept = (self.headers.get("Accept-Encoding") or "").lower()
        use_gzip = "gzip" in accept and len(body) > 1024
        if use_gzip:
            import gzip
            import io
            buf = io.BytesIO()
            with gzip.GzipFile(fileobj=buf, mode="wb") as f:
                f.write(body)
            body = buf.getvalue()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        if use_gzip:
            self.send_header("Content-Encoding", "gzip")
            self.send_header("Vary", "Accept-Encoding")
        # Phase 3 CDN: short browser TTL, long edge TTL (Cloudflare s-maxage).
        # Catalog rewrites purge these URLs on boot (data/cdn_purge.py).
        path = self.path.split("?", 1)[0]
        if path.startswith("/api/species") or path.startswith("/api/facets") or path.startswith("/api/lookalike-pairs"):
            self.send_header(
                "Cache-Control",
                "public, max-age=60, s-maxage=3600, stale-while-revalidate=600",
            )
            self.send_header("CDN-Cache-Control", "public, max-age=3600")
        self.end_headers()
        self.wfile.write(body)

    def _send_file(self, path):
        try:
            with open(path, "rb") as f:
                body = f.read()
        except OSError:
            self.send_error(404, "Not found")
            return
        ext = os.path.splitext(path)[1]
        ctype = {
            ".html": "text/html; charset=utf-8",
            ".js": "application/javascript; charset=utf-8",
            ".css": "text/css; charset=utf-8",
            ".svg": "image/svg+xml",
            ".ico": "image/x-icon",
            ".gif": "image/gif",
            ".jpg": "image/jpeg",
            ".jpeg": "image/jpeg",
            ".png": "image/png",
            ".webp": "image/webp",
            ".json": "application/json; charset=utf-8",
        }.get(ext, "application/octet-stream")
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        # HTML short-lived (shell). JS/CSS long-lived + ?v= bust in index.html.
        # Species photos stay warm on the edge for a week.
        if ext == ".html":
            self.send_header(
                "Cache-Control",
                "public, max-age=60, s-maxage=300, must-revalidate",
            )
        elif ext in (".js", ".css"):
            # Shorter edge cache so updates propagate without manual purges.
            self.send_header("Cache-Control", "public, max-age=3600, s-maxage=3600")
            self.send_header("CDN-Cache-Control", "public, max-age=3600")
        elif ext in (".svg",):
            self.send_header(
                "Cache-Control",
                "public, max-age=86400, s-maxage=604800",
            )
        elif ext in (".jpg", ".jpeg", ".png", ".webp", ".gif"):
            self.send_header(
                "Cache-Control",
                "public, max-age=604800, s-maxage=2592000",
            )
        self.end_headers()
        self.wfile.write(body)

    def _origin(self):
        """Best-effort absolute origin for building og:image/og:url. Prefers
        the Host header (works behind Railway's proxy) over host/port."""
        host = self.headers.get("Host")
        if not host:
            host = "%s:%s" % self.server.server_address[:2]
        scheme = "https" if os.environ.get("RAILWAY_ENVIRONMENT") else "http"
        return "%s://%s" % (scheme, host)

    def _send_species_page(self, species):
        """Serve index.html with per-species <title>/meta tags swapped in via
        plain string replacement (no templating engine). The SPA's own JS/CSS
        is untouched, so app.js boots normally and opens this species'
        detail view (see app.js's DEEPLINK_SPECIES_ID / init())."""
        try:
            with open(os.path.join(HERE, "index.html"), encoding="utf-8") as f:
                html = f.read()
        except OSError:
            self.send_error(404, "Not found")
            return

        name = species.get("name", "")
        sci = species.get("scientific_name", "")
        desc = species.get("description", "") or ""
        # Keep the meta description short and punchy.
        short_desc = (desc[:197] + "...") if len(desc) > 200 else desc
        title = "%s (%s) — The Spore Drop" % (name, sci) if sci else "%s — The Spore Drop" % name

        origin = self._origin()
        _img_file = (MANIFEST.get(species["id"]) or {}).get("file") or (
            species["id"] + ".jpg"
        )
        img_url = _public_image_url(_img_file, origin)
        page_url = origin + "/species/" + species["id"]

        html = _re.sub(r"<title>.*?</title>", "<title>%s</title>" % _esc_html(title), html, count=1, flags=_re.S)

        # Replace/insert each meta tag. If the tag already exists (matched by
        # its name/property attribute), swap its content; otherwise inject it
        # right before </head>.
        def upsert_meta(html, attr, attr_value, content):
            pattern = _re.compile(
                r'<meta\s+%s="%s"[^>]*>' % (attr, _re.escape(attr_value)), _re.IGNORECASE
            )
            tag = '<meta %s="%s" content="%s" />' % (attr, attr_value, _esc_html(content))
            if pattern.search(html):
                return pattern.sub(tag, html, count=1)
            return html.replace("</head>", "  " + tag + "\n</head>", 1)

        html = upsert_meta(html, "name", "description", short_desc)
        html = upsert_meta(html, "property", "og:title", title)
        html = upsert_meta(html, "property", "og:description", short_desc)
        html = upsert_meta(html, "property", "og:image", img_url)
        html = upsert_meta(html, "property", "og:url", page_url)
        html = upsert_meta(html, "property", "og:type", "article")
        html = upsert_meta(html, "name", "twitter:card", "summary_large_image")
        html = upsert_meta(html, "name", "twitter:title", title)
        html = upsert_meta(html, "name", "twitter:description", short_desc)
        html = upsert_meta(html, "name", "twitter:image", img_url)

        # Hand the species id to the frontend so app.js's init() opens that
        # species' detail modal on load (see DEEPLINK_SPECIES_ID in app.js).
        boot_script = (
            '<script>window.__DEEPLINK_SPECIES_ID = %s;</script>\n'
            % json.dumps(species["id"])
        )
        html = html.replace("</head>", "  " + boot_script + "</head>", 1)

        body = html.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "public, max-age=60, must-revalidate")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlparse(self.path)
        route = parsed.path
        params = {k: v[0] for k, v in parse_qs(parsed.query).items()}

        if route == "/api/facets":
            return self._send_json(FACETS)

        if route == "/api/lookalike-pairs":
            return self._send_json(build_lookalike_pairs())

        if route == "/api/species":
            # Filter: only return species that have downloadable images
            return self._send_json(
                [with_image(s) for s in search(params) if MANIFEST.get(s["id"])]
            )

        if route.startswith("/api/species/"):
            sid = route[len("/api/species/"):]
            if not MANIFEST.get(sid):
                return self._send_json({"error": "no image"}, status=404)
            match = next((s for s in SPECIES if s["id"] == sid), None)
            if match:
                return self._send_json(with_image(match))
            return self._send_json({"error": "not found"}, status=404)

        # Per-species permalink: same SPA shell (index.html) with server-side
        # rewritten <title>/meta tags so link previews (Twitter/X, Discord,
        # etc.) show that species' real name/description/photo instead of
        # the generic site-wide OG tags. Does not collide with the JSON API
        # above (that's /api/species/<id>; this is /species/<id>).
        if route.startswith("/species/"):
            sid = route[len("/species/"):]
            if not MANIFEST.get(sid):
                self.send_error(404, "Not found")
                return
            match = next((s for s in SPECIES if s["id"] == sid), None)
            if not match:
                self.send_error(404, "Species not found")
                return
            return self._send_species_page(match)

        # Static files -- served from a strict whitelist so we never leak
        # source (app.py, data/*.py) or allow traversal. Images are served
        # from the images/ directory by id.
        STATIC_WHITELIST = {
            "/": "index.html",
            "/index.html": "index.html",
            "/styles.css": "styles.css",
            "/app.js": "app.js",
            "/favicon.ico": "favicon.svg",
            "/favicon.svg": "favicon.svg",
            "/og-image.png": "og-image.png",
        }
        if route in STATIC_WHITELIST:
            return self._send_file(os.path.join(HERE, STATIC_WHITELIST[route]))

        if route.startswith("/images/") and route.endswith(".jpg"):
            fname = os.path.basename(route)  # safe: strips any path
            candidate = os.path.join(HERE, "images", fname)
            if candidate.startswith(os.path.join(HERE, "images")) and os.path.isfile(candidate):
                return self._send_file(candidate)

        self.send_error(404, "Not found")

    def do_POST(self):
        parsed = urlparse(self.path)
        route = parsed.path
        if route != "/api/identify":
            return self.send_error(404, "Not found")
        tmp_paths = []
        try:
            ctype = self.headers.get("Content-Type", "")
            if "multipart/form-data" not in ctype:
                return self.send_error(400, "Expected multipart/form-data")
            # Boundary looks like: boundary=----WebKitFormBoundaryXXXX
            boundary = None
            for part in ctype.split(";"):
                part = part.strip()
                if part.startswith("boundary="):
                    boundary = part[len("boundary="):].strip().strip('"')
            if not boundary:
                return self.send_error(400, "Missing multipart boundary")
            try:
                length = int(self.headers.get("Content-Length", "0"))
            except ValueError:
                return self.send_error(400, "Bad Content-Length")
            # Cap whole request (~5 x 8MB + multipart overhead).
            max_body = IDENTIFY_MAX_PHOTOS * IDENTIFY_MAX_BYTES_EACH + 256 * 1024
            if length <= 0 or length > max_body:
                return self.send_error(400, "Bad or too-large upload")
            raw = self.rfile.read(length)
            # Split into parts on \r\n--<boundary>
            delim = ("--" + boundary).encode("utf-8")
            parts = raw.split(b"\r\n" + delim)
            # Collect image parts. Prefer name="images" / "images[]" (multi). Fall
            # back to legacy name="image" only when no multi parts were sent,
            # so clients that append both don't double-count photo 1.
            multi_blobs = []
            single_blobs = []
            for p in parts:
                if not p or p == b"--\r\n" or p == b"--":
                    continue
                # Each part: headers \r\n\r\n body, with a leading \r\n we strip.
                if p.startswith(b"\r\n"):
                    p = p[2:]
                sep = b"\r\n\r\n"
                idx = p.find(sep)
                if idx < 0:
                    continue
                header_block = p[:idx].decode("utf-8", "replace")
                body = p[idx + len(sep):]
                # Drop trailing \r\n that belongs to the boundary delimiter.
                if body.endswith(b"\r\n"):
                    body = body[:-2]
                if not body:
                    continue
                hl = header_block.lower().replace(" ", "")
                is_multi = (
                    'name="images"' in header_block
                    or 'name="images[]"' in header_block
                    or "name=images" in hl
                    or "name=images[]" in hl
                )
                is_single = (
                    'name="image"' in header_block
                    or ("name=image" in hl and "name=images" not in hl)
                )
                if is_multi:
                    if len(body) > IDENTIFY_MAX_BYTES_EACH:
                        return self.send_error(400, "One photo exceeds size limit")
                    multi_blobs.append(body)
                elif is_single:
                    if len(body) > IDENTIFY_MAX_BYTES_EACH:
                        return self.send_error(400, "One photo exceeds size limit")
                    single_blobs.append(body)
            image_blobs = multi_blobs if multi_blobs else single_blobs
            image_blobs = image_blobs[:IDENTIFY_MAX_PHOTOS]
            if not image_blobs:
                return self.send_error(400, "No image uploaded")

            import tempfile
            from PIL import UnidentifiedImageError

            for blob in image_blobs:
                fd, tmppath = tempfile.mkstemp(suffix=".jpg", prefix="id_")
                with os.fdopen(fd, "wb") as fh:
                    fh.write(blob)
                try:
                    Image.open(tmppath).verify()
                except (UnidentifiedImageError, OSError):
                    try:
                        os.remove(tmppath)
                    except OSError:
                        pass
                    return self.send_error(400, "File is not a valid image")
                tmp_paths.append(tmppath)

            method = "local"
            photo_count = len(tmp_paths)
            try:
                results = identify_by_photo_ai(tmp_paths, top_n=5)
                method = "ai"
                if not results:
                    # Empty AI result (no plausible catalog match) --
                    # still useful to fall back to visual similarity
                    # rather than showing nothing.
                    results = identify_by_photo(tmp_paths, top_n=8)
                    method = "local"
            except Exception as ai_err:  # noqa: BLE001
                sys.stderr.write(
                    "[mushroom-index] Gemini identify unavailable, "
                    "falling back to local matcher: %s\n" % ai_err
                )
                results = identify_by_photo(tmp_paths, top_n=8)

            self._send_json({
                "results": results,
                "method": method,
                "photo_count": photo_count,
            })
        except Exception as e:  # noqa: BLE001
            sys.stderr.write("[mushroom-index] identify error: %s\n" % e)
            self.send_error(500, "Identification failed")
        finally:
            for tp in tmp_paths:
                try:
                    if os.path.exists(tp):
                        os.remove(tp)
                except OSError:
                    pass

    def log_message(self, fmt, *args):  # quieter logs
        sys.stderr.write("[mushroom-index] " + (fmt % args) + "\n")


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Spore Drop Index server")
    parser.add_argument("--host", default=os.environ.get("HOST", "0.0.0.0"))
    parser.add_argument("--port", type=int,
                        default=int(os.environ.get("PORT", "8000")))
    args = parser.parse_args()

    httpd = ThreadingHTTPServer((args.host, args.port), Handler)
    url = f"http://{args.host}:{args.port}/"
    print(f"Spore Drop Index running at {url}")
    print(f"Serving {len(SPECIES)} species from {_SPECIES_SOURCE}. Press Ctrl+C to stop.")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down.")
        httpd.shutdown()


if __name__ == "__main__":
    main()
