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


# Reference photos by angle: {species_id: {"gills": {file, credit, license,
# source_url}, ...}}. Species without a photo for an angle just lack the key.
ANGLES = ("cap", "gills", "stem", "base")
ANGLE_LABELS = {
    "cap": "cap from above", "gills": "gills or pores underneath",
    "stem": "stem", "base": "base of the stem",
}


# Attribution that is missing must never be invented: a photo with no recorded
# credit gets a neutral label, never a guessed source or licence.
UNKNOWN_CREDIT = "Credit unavailable"
UNKNOWN_LICENSE = "License unspecified"
UNKNOWN_SOURCE = "Source unavailable"


def _safe_source_url(value):
    """Return value when it is a plain http(s) URL, else "".

    A manifest is data, not trusted code: anything that is not http/https (or
    is not a URL at all) must not end up as a clickable href.
    """
    if not isinstance(value, str):
        return ""
    value = value.strip()
    if not value:
        return ""
    try:
        parts = urlparse(value)
    except ValueError:
        return ""
    if parts.scheme.lower() not in ("http", "https") or not parts.netloc:
        return ""
    return value


def _attribution(meta, key, fallback):
    value = meta.get(key)
    if isinstance(value, str) and value.strip():
        return value.strip()
    return fallback


def _load_angles(path=None):
    """Optional per-angle reference photos: {species_id: {angle: {...}}}.

    This manifest is optional, and a broken one must never stop the app from
    starting. A missing file is the normal case; invalid JSON, a wrong shape or
    an unusable entry is logged and ignored. Entries are validated here rather
    than trusted, so the rest of the app can assume every surviving entry has a
    known angle and a real image file inside images/.
    """
    def warn(msg):
        sys.stderr.write("[mushroom-index] angles.json: %s\n" % msg)

    target = path or os.path.join(HERE, "images", "angles.json")
    try:
        with open(target, encoding="utf-8") as f:
            raw = json.load(f)
    except FileNotFoundError:
        return {}          # normal: no angle photos installed
    except OSError as e:
        warn("cannot read (%s); continuing without angle photos" % e)
        return {}
    except ValueError as e:  # malformed JSON
        warn("not valid JSON (%s); continuing without angle photos" % e)
        return {}

    if not isinstance(raw, dict):
        warn("top level must be an object of species id -> angles; ignoring")
        return {}

    images_dir = os.path.join(HERE, "images")
    clean, dropped = {}, 0
    for species_id, shots in raw.items():
        if not isinstance(species_id, str) or not isinstance(shots, dict):
            dropped += 1
            continue
        entry = {}
        for angle, meta in shots.items():
            if angle not in ANGLES or not isinstance(meta, dict):
                dropped += 1
                continue
            name = meta.get("file")
            if not isinstance(name, str) or not name.strip():
                dropped += 1
                continue
            # Never let the manifest point outside images/.
            name = os.path.basename(name.strip())
            if not os.path.isfile(os.path.join(images_dir, name)):
                dropped += 1
                continue
            entry[angle] = {
                "file": name,
                "credit": _attribution(meta, "credit", UNKNOWN_CREDIT),
                "license": _attribution(meta, "license", UNKNOWN_LICENSE),
                # Non-http(s) or malformed URLs are dropped, not linked.
                "source_url": _safe_source_url(meta.get("source_url")),
            }
        if entry:
            clean[species_id] = entry

    if dropped:
        warn("ignored %d unusable %s; continuing with %d species"
             % (dropped, "entry" if dropped == 1 else "entries", len(clean)))
    return clean


ANGLE_PHOTOS = _load_angles()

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


# --- /api/identify admission control -------------------------------------
# The endpoint is unauthenticated and a single request can spend money at
# Gemini and burn real CPU in the local matcher, so it is metered *before* the
# body is read or any upstream call is made. All of the state below is
# in-process (see the notes on _ClientWindows and _DailyBudget).
import collections as _collections
import ipaddress as _ipaddress
import threading as _threading
import time as _time


def _env_int(name, default, low=0, high=10 ** 9):
    """Non-negative int from the environment, clamped; bad values fall back."""
    try:
        value = int(str(os.environ.get(name, default)).strip())
    except (TypeError, ValueError):
        return default
    return max(low, min(high, value))


# Requests allowed per client per window. A window of 0 is disabled.
IDENTIFY_RATE_PER_MIN = _env_int("IDENTIFY_RATE_PER_MIN", 5)
IDENTIFY_RATE_PER_HOUR = _env_int("IDENTIFY_RATE_PER_HOUR", 30)
# Requests allowed to run at once. This bounds CPU and the memory a request can
# hold (up to 5 x 8MB photos plus multipart overhead).
IDENTIFY_MAX_CONCURRENT = _env_int("IDENTIFY_MAX_CONCURRENT", 2, low=1)
# Paid Gemini calls allowed per UTC day. 0 refuses the AI path outright and
# leaves the free local matcher. Counted per process -- see _DailyBudget.
IDENTIFY_DAILY_AI_BUDGET = _env_int("IDENTIFY_DAILY_AI_BUDGET", 300)
# Railway's edge overwrites X-Real-IP / X-Forwarded-For on public traffic
# (caller-supplied copies are replaced, not appended), so those headers carry
# the client's address. Turn this off only if the app is reachable by some
# other route, where the socket peer is the honest answer.
IDENTIFY_TRUST_PROXY_HEADERS = str(
    os.environ.get("IDENTIFY_TRUST_PROXY_HEADERS", "1")
).strip().lower() not in ("0", "false", "no", "off")
# X-Forwarded-For is off by default: Railway rewrites it but does not guarantee
# a hop count or order, and on a deployment where nothing appends to it a
# client can put anything there. Turn it on only when a proxy you control
# appends to it -- see _identify_client_key.
IDENTIFY_TRUST_FORWARDED_FOR = str(
    os.environ.get("IDENTIFY_TRUST_FORWARDED_FOR", "0")
).strip().lower() in ("1", "true", "yes", "on")



class _ClientWindows:
    """Sliding-window request counts per client key, with bounded memory.

    In-process state: counts are per server instance, so N replicas permit
    N x the limit in aggregate. That is exact for the single-instance
    deployment this app runs and would need a shared store to scale out.
    """

    def __init__(self, windows, max_keys=10000):
        self._windows = tuple((span, cap) for span, cap in windows if cap > 0)
        self._hits = {}
        self._lock = _threading.Lock()
        self._max_keys = max_keys
        self._span = max((span for span, _ in windows), default=0)

    def retry_after(self, key, now=None):
        """0 when the request is allowed (and counted), else seconds to wait."""
        now = _time.monotonic() if now is None else now
        with self._lock:
            self._prune(now)
            hits = self._hits.get(key)
            if hits is None:
                if len(self._hits) >= self._max_keys:
                    # Table full: evict the oldest key rather than grow without
                    # bound. That fails open for one client; the alternative
                    # (unbounded memory) is worse.
                    self._hits.pop(next(iter(self._hits)), None)
                hits = self._hits[key] = _collections.deque()
            while hits and now - hits[0] > self._span:
                hits.popleft()
            for span, cap in self._windows:
                recent = [t for t in hits if now - t <= span]
                if len(recent) >= cap:
                    return max(1, int(span - (now - recent[0])) + 1)
            hits.append(now)
            return 0

    def _prune(self, now):
        """Drop clients that have been idle for a whole window."""
        if self._span == 0 or len(self._hits) < self._max_keys // 2:
            return
        for key in [k for k, h in self._hits.items()
                    if not h or now - h[-1] > self._span]:
            self._hits.pop(key, None)


class _DailyBudget:
    """Paid Gemini calls allowed per UTC day, counted in this process.

    Limits, by construction:

      * the count is in memory, so a restart or redeploy resets it;
      * each instance keeps its own count, so N instances permit N x the
        budget -- and a crashed process can be restarted to gain a fresh one;
      * it gates the AI path only. The local matcher keeps answering, because
        an exhausted budget should degrade the result, not break the endpoint.

    It is a spending guard for a small site, not a hard financial control; the
    account-side quota at Gemini is the control of record.
    """

    def __init__(self, limit, clock=_time.time):
        self._limit = limit
        self._clock = clock
        self._day = None
        self._used = 0
        self._lock = _threading.Lock()

    def _today(self):
        return _time.gmtime(self._clock())[:3]

    def spend(self, n=1):
        """True when the call is allowed, and records it."""
        if self._limit <= 0:
            return False
        with self._lock:
            today = self._today()
            if today != self._day:
                self._day, self._used = today, 0
            if self._used + n > self._limit:
                return False
            self._used += n
            return True

    def remaining(self):
        with self._lock:
            if self._today() != self._day:
                return self._limit
            return max(0, self._limit - self._used)


IDENTIFY_WINDOWS = _ClientWindows((
    (60, IDENTIFY_RATE_PER_MIN),
    (3600, IDENTIFY_RATE_PER_HOUR),
))
IDENTIFY_SLOTS = _threading.BoundedSemaphore(IDENTIFY_MAX_CONCURRENT)
IDENTIFY_AI_BUDGET = _DailyBudget(IDENTIFY_DAILY_AI_BUDGET)


def _clean_ip(value):
    """Canonical IP string, or "" when absent/unparseable.

    Anything that is not an IP is discarded so a header value can never inject
    its own rate-limit bucket, and IPv4-mapped IPv6 collapses onto the IPv4
    form so one client cannot hold two buckets.
    """
    if not value:
        return ""
    value = value.strip()
    if len(value) > 45:            # longest IPv6 text form; longer is not an IP
        return ""
    try:
        addr = _ipaddress.ip_address(value)
    except ValueError:
        return ""
    if isinstance(addr, _ipaddress.IPv6Address) and addr.ipv4_mapped:
        addr = addr.ipv4_mapped
    return str(addr)


def _peer_ip(handler):
    try:
        return _clean_ip(handler.client_address[0]) or "unknown"
    except (AttributeError, IndexError, TypeError):
        return "unknown"


def _identify_client_key(handler):
    """Best-effort client identity for rate limiting.

    Order, most trustworthy first:

      1. X-Real-IP -- Railway documents this as the client's remote IP, and its
         edge overwrites it (replacing caller-supplied copies) on every public
         request. With Cloudflare in front, Railway sets it from
         CF-Connecting-IP, so it stays the end user's address. This is the
         header production actually uses.
      2. CF-Connecting-IP -- for a deployment whose only proxy sets this.
      3. Nothing else, by default: the socket peer becomes the key. Behind an
         edge that means every visitor shares one allowance (fail closed),
         which is preferable to an allowance a client can mint for itself.
      4. X-Forwarded-For, only with IDENTIFY_TRUST_FORWARDED_FOR=1, and then
         only its right-most entry -- the hop nearest to us. The left-most
         entry is caller-supplied and is never trusted, at any setting. Off by
         default because Railway does not guarantee XFF's hop count or order
         and an unappended XFF is pure client input: cycling it would otherwise
         hand out a fresh bucket per request.

    The private network and TCP proxies bypass the edge's header rewrite, so a
    forged X-Real-IP is possible for anything that can reach this port
    directly; IDENTIFY_TRUST_PROXY_HEADERS=0 ignores every header.
    """
    if not IDENTIFY_TRUST_PROXY_HEADERS:
        return _peer_ip(handler)
    for header in ("X-Real-IP", "CF-Connecting-IP"):
        ip = _clean_ip(handler.headers.get(header))
        if ip:
            return ip
    if IDENTIFY_TRUST_FORWARDED_FOR:
        forwarded = handler.headers.get("X-Forwarded-For") or ""
        hops = [h.strip() for h in forwarded.split(",") if h.strip()]
        if hops:
            ip = _clean_ip(hops[-1])
            if ip:
                return ip
    return _peer_ip(handler)


def _identify_blocked(handler):
    """(response_payload, retry_after) when the request must be refused."""
    key = _identify_client_key(handler)
    wait = IDENTIFY_WINDOWS.retry_after(key)
    if wait:
        sys.stderr.write(
            "[mushroom-index] identify rate limited: client=%s retry=%ds\n"
            % (key, wait)
        )
        return {"error": "Too many identification requests. Try again shortly.",
                "retry_after": wait}, wait
    if not IDENTIFY_SLOTS.acquire(blocking=False):
        sys.stderr.write(
            "[mushroom-index] identify busy: %d request(s) already running\n"
            % IDENTIFY_MAX_CONCURRENT
        )
        return {"error": "The identifier is busy. Try again in a moment.",
                "retry_after": 1}, 1
    return None, 0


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


def _normalize_angles(angles, n):
    """One known angle or None per photo, in upload order."""
    vals = [a if a in ANGLES else None for a in (angles or [])]
    return (vals + [None] * n)[:n]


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


def _gemini_json(parts, timeout):
    """POST parts to Gemini and return the parsed JSON answer."""
    body = json.dumps({
        "contents": [{"parts": parts}],
        "generationConfig": {
            "temperature": 0.1,
            "responseMimeType": "application/json",
        },
    }).encode("utf-8")
    req = _urlreq.Request(
        _GEMINI_URL + "?key=" + _gemini_api_key(),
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
        return json.loads(payload["candidates"][0]["content"]["parts"][0]["text"])
    except (KeyError, IndexError, ValueError, TypeError) as e:
        raise RuntimeError("Unexpected Gemini response shape: %s" % e)


def _image_part(path):
    with open(path, "rb") as f:
        data = _base64.b64encode(f.read()).decode("ascii")
    return {"inline_data": {"mime_type": _mime_for_image_path(path), "data": data}}


# Most reference photos sent in the same-angle check (keeps it quick).
_REFINE_MAX_REFS = 12


def _refine_same_angle(matches, paths, angles, timeout=25):
    """Second look: compare each labelled upload with the shortlist's photo of
    the SAME angle (gills with gills). Returns {id: (score, reasoning)}, or {}
    when there is nothing to compare.

    At most _REFINE_MAX_REFS references go in the request, shared as evenly as
    possible across the candidates: one each before anyone gets a second, so a
    candidate is never left out while another is compared from four angles.
    """
    wanted = [a for a in ANGLES if a in angles]

    # Collect per candidate, then hand the budget out round-robin: every
    # candidate gets one reference before any candidate gets a second. Taking
    # them in candidate order instead let the top few candidates spend the
    # whole budget between them, leaving the rest with no same-angle
    # comparison at all.
    per_candidate = []
    for m in matches:
        shots = []
        for a in wanted:
            ph = ANGLE_PHOTOS.get(m["id"], {}).get(a)
            if not ph:
                continue
            path = os.path.join(HERE, "images", ph["file"])
            if os.path.isfile(path):
                shots.append((m["id"], a, path))
        if shots:
            per_candidate.append(shots)

    refs = []
    depth = 0
    while len(refs) < _REFINE_MAX_REFS and any(len(s) > depth for s in per_candidate):
        for shots in per_candidate:
            if len(refs) >= _REFINE_MAX_REFS:
                break
            if len(shots) > depth:
                refs.append(shots[depth])
        depth += 1

    if not refs:
        return {}
    parts = [{"text": (
        "Educational mushroom reference app. You are NOT identifying this for "
        "eating and must not claim certainty. First come photos a visitor "
        "uploaded of one mushroom, each labelled with its angle. Then come "
        "reference photos of candidate species, labelled with id and angle. "
        "Compare each upload ONLY with references of the same angle. Judge "
        "structure (gill spacing and attachment, pores, scales, ring, base "
        "shape) over color, lighting or background. Respond with ONLY JSON: "
        '{"matches": [{"id": "<id>", "confidence": <0.0-1.0>, "reasoning": '
        '"<one short phrase on the same-angle comparison>"}]}'
    )}]
    for path, a in zip(paths, angles):
        if a in wanted:
            parts.append({"text": "UPLOAD, angle: " + ANGLE_LABELS[a]})
            parts.append(_image_part(path))
    for sid, a, path in refs:
        parts.append({"text": "REFERENCE id=%s, angle: %s" % (sid, ANGLE_LABELS[a])})
        parts.append(_image_part(path))
    shown = {r[0] for r in refs}
    out = {}
    for m in _gemini_json(parts, timeout).get("matches", []):
        if m.get("id") in shown:
            score = max(0.0, min(1.0, float(m.get("confidence", 0))))
            out[m["id"]] = (score, str(m.get("reasoning", ""))[:200])
    return out


def identify_by_photo_ai(upload_path_or_paths, top_n=5, timeout=30, angles=None):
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
    angles = _normalize_angles(angles, len(paths))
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
    for p, a in zip(paths, angles):
        if a:
            parts.append({"text": "Next photo shows: " + ANGLE_LABELS[a]})
        parts.append(_image_part(p))

    # Multi-image prompts need a bit more wall time on free-tier flash models.
    if n_photos > 1:
        timeout = max(timeout, 45)

    raw_matches = _gemini_json(parts, timeout).get("matches", [])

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

    # Same-angle second look. If it fails, keep the first ranking.
    if out and any(angles):
        try:
            refined = _refine_same_angle(out, paths, angles)
        except Exception as e:  # noqa: BLE001
            sys.stderr.write("[mushroom-index] same-angle check skipped: %s\n" % e)
            refined = {}
        for rec in out:
            if rec["id"] in refined:
                score, why = refined[rec["id"]]
                rec["confidence"] = round((rec["confidence"] + 2 * score) / 3, 3)
                rec["reasoning"] = why or rec["reasoning"]
                rec["same_angle"] = True
        out.sort(key=lambda r: -r["confidence"])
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
    # Each histogram sums to 3 * 64 * 64, so this lands in [0, 1].
    chi /= float(2 * 3 * 64 * 64)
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

_ANGLE_FEATURES = {}
for _sid, _shots in ANGLE_PHOTOS.items():
    for _a, _ph in _shots.items():
        try:
            _ANGLE_FEATURES.setdefault(_sid, {})[_a] = _features_from_file(
                os.path.join(HERE, "images", _ph["file"])
            )
        except Exception:  # noqa: BLE001
            pass

# Typical distance between two unrelated catalog photos. Scores are measured
# against it, so 0% means "no closer than any two species", not "28% off".
_ids = sorted(_PHOTO_FEATURES)
_pairs = sorted(
    _dist(_PHOTO_FEATURES[x], _PHOTO_FEATURES[_ids[(i + 37) % len(_ids)]])
    for i, x in enumerate(_ids)
)
_TYPICAL_DIST = (_pairs[len(_pairs) // 2] if _pairs else 0) or 1.0

# Added when a species has no photo of the uploaded angle and we must compare
# with its main photo, so a same-angle match wins a near tie.
_WRONG_ANGLE_PENALTY = 0.1 * _TYPICAL_DIST


def _photo_distance(q, angle, sid):
    main = _PHOTO_FEATURES[sid]
    shots = _ANGLE_FEATURES.get(sid, {})
    if angle:
        if angle in shots:
            return _dist(q, shots[angle])
        return _dist(q, main) + _WRONG_ANGLE_PENALTY
    return min(_dist(q, f) for f in [main] + list(shots.values()))


def identify_by_photo(upload_path_or_paths, top_n=8, angles=None):
    """Rank indexed species by color/texture similarity to the uploads.

    A photo labelled with an angle is compared with the same angle; an
    unlabelled one with every photo we have of the species. Distances are
    averaged, so each view counts. `similarity` runs from 0 (no closer than two
    unrelated species) to 1 (the same picture). It is not a confidence.
    """
    paths = _normalize_upload_paths(upload_path_or_paths)
    angles = _normalize_angles(angles, len(paths))
    if not _ANGLE_FEATURES:
        # No per-angle reference photos are installed, so a labelled upload has
        # nothing of the same angle to compare against. Treat it as unlabelled
        # rather than penalising every species equally.
        angles = [None] * len(paths)
    queries = [(_features_from_file(p), a) for p, a in zip(paths, angles)]

    scored = []
    for s in SPECIES:
        f = _PHOTO_FEATURES.get(s["id"])
        if not f:
            continue
        d = sum(_photo_distance(q, a, s["id"]) for q, a in queries) / len(queries)
        scored.append((d, s))
    if not scored:
        return []
    scored.sort(key=lambda t: t[0])
    out = []
    for d, s in scored[:top_n]:
        sim = max(0.0, 1.0 - d / _TYPICAL_DIST)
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
# Resolution lives in data/lookalike_links.py (imported below).
import re as _re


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

from data.lookalike_links import Resolver as _Resolver  # noqa: E402
from data.traits import QUESTIONS as _BASE_QUESTIONS, traits_for  # noqa: E402

_RESOLVER = _Resolver(SPECIES)


def _resolve_lookalike(name, source_id=None):
    """Species id the label refers to, or None. See data/lookalike_links.py."""
    return _RESOLVER.resolve(name, source_id)[0]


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
            "credit": _attribution(meta, "credit", UNKNOWN_CREDIT),
            "license": _attribution(meta, "license", UNKNOWN_LICENSE),
            "source": _attribution(meta, "source", UNKNOWN_SOURCE),
        }
    # Make lookalikes clickable when they resolve to a species in the index.
    lookalikes = s.get("lookalikes")
    if lookalikes:
        rec["lookalikes"] = []
        for la in lookalikes:
            link, genera = _RESOLVER.resolve(la["name"], s["id"])
            la = dict(la, link=link)
            if genera:
                # A list: a group label can cover more than one genus, and we
                # must not imply one of them stands for the whole group.
                la["browse"] = list(genera)
            rec["lookalikes"].append(la)
    shots = ANGLE_PHOTOS.get(s["id"])
    if shots:
        rec["angles"] = [
            {
                "angle": a,
                "url": _public_image_url(shots[a]["file"]),
                "credit": shots[a].get("credit"),
                "license": shots[a].get("license"),
                "source_url": shots[a].get("source_url"),
            }
            for a in ANGLES if a in shots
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
        if q.startswith("genus:"):
            # Used by the "browse genus" link on unresolved look-alikes. Applied
            # like any other filter, so it still combines with the sidebar.
            if s["scientific_name"].lower().split()[0] != q[len("genus:"):].strip():
                return False
        else:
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

    # Ring / cup at the base: "yes" or "no". Unrecorded species match neither.
    for key in ("ring", "volva"):
        want = params.get(key)
        if want in ("yes", "no"):
            if (s.get("stem") or {}).get(key) is not (want == "yes"):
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
        "ring": [{"value": "yes", "label": "Has a ring"}, {"value": "no", "label": "No ring"}],
        "volva": [{"value": "yes", "label": "Has a cup"}, {"value": "no", "label": "No cup"}],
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


def _pair_targets(name, source_id):
    """Species a look-alike label should be compared with.

    A label that names one species gives that species. A label the resolver
    answers with a group -- a curated group label, a genus we carry, or a name
    the data cannot settle -- gives every species that claims the name, so the
    confusion is still reported without pretending one of them is the answer.
    A label naming a species we do not carry, or nothing we know, gives nothing:
    it must not invent comparisons from a coincidental alias match.
    """
    link, browse = _RESOLVER.resolve(name, source_id)
    if link:
        return (link,)
    if browse:
        return _RESOLVER.claimants(name)
    return ()


def build_lookalike_pairs():
    by_id = {s["id"]: s for s in SPECIES}
    seen = set()  # unordered {id, id} pairs already emitted
    pairs = []
    for s in SPECIES:
        for la in s.get("lookalikes", []) or []:
            targets = _pair_targets(la["name"], s["id"])
            for target in targets:
                other = by_id.get(target)
                if not other or other["id"] == s["id"]:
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


# Built once, like FACETS: the pair list only changes with the catalog, and
# rebuilding it per request was wasted work on every cache miss.
_LOOKALIKE_PAIRS = build_lookalike_pairs()


def _match_lookalikes(sid):
    """Up to two lookalikes to show beside a photo match, with their notes.

    Dangerous species come first. For a match that is itself dangerous, fall
    back to the edible species people mistake it for. When the worst one is
    only noted on the other species' page, the match's own top one is added.
    """
    by_id = {s["id"]: s for s in SPECIES}
    me = by_id[sid]
    found = {}
    for la in me.get("lookalikes") or []:
        link = _resolve_lookalike(la["name"], sid)
        if link:
            found.setdefault(link, (0, la.get("distinguish", "")))
    for s in SPECIES:  # notes that only exist on the other species' page
        if s["id"] == sid:
            continue
        for la in s.get("lookalikes") or []:
            if _resolve_lookalike(la["name"], s["id"]) == sid:
                found.setdefault(s["id"], (1, la.get("distinguish", "")))
    ranked = []
    for oid, (reverse, note) in found.items():
        ed = by_id[oid].get("edibility")
        if ed not in _DANGEROUS_TIERS and me.get("edibility") not in _DANGEROUS_TIERS:
            continue
        ranked.append(({"deadly": 0, "poisonous": 1}.get(ed, 2), reverse, oid, note))
    ranked.sort(key=lambda r: r[:2])
    picks = ranked[:1]
    if picks and picks[0][1]:
        picks += [r for r in ranked if not r[1] and r[0] < 2][:1]
    return [
        dict(
            _lookalike_brief(by_id[oid]),
            distinguish=note,
            dangerous=tier < 2,
            # Whose feature the note describes: the lookalike's when it comes
            # from this species' page, this species' when it comes from theirs.
            note_about=by_id[sid if reverse else oid]["name"],
        )
        for tier, reverse, oid, note in picks
    ]


_MATCH_LOOKALIKES = {s["id"]: _match_lookalikes(s["id"]) for s in SPECIES}
# Copy before filling the host-tree options in: the list belongs to
# data/traits.py and must not be mutated in place.
TRAIT_QUESTIONS = [dict(q) for q in _BASE_QUESTIONS]
TRAIT_QUESTIONS[-1]["options"] = [[k, HOST_TREE_LABELS[k]] for k in HOST_TREE_LABELS]


def _enrich_matches(results):
    """Attach what the results panel needs besides the photo score."""
    by_id = {s["id"]: s for s in SPECIES}
    for r in results:
        r["traits"] = traits_for(by_id[r["id"]])
        r["lookalikes"] = _MATCH_LOOKALIKES.get(r["id"], [])
    return results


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

    def _send_json(self, payload, status=200, extra_headers=None):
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
        for name, value in (extra_headers or {}).items():
            self.send_header(name, value)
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
            return self._send_json(_LOOKALIKE_PAIRS)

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
        # Admission control first: a refused request must never read the body
        # (up to ~40MB) and must never reach Gemini.
        refusal, retry_after = _identify_blocked(self)
        if refusal is not None:
            return self._send_json(refusal, status=429, extra_headers={
                "Retry-After": str(retry_after),
                "Cache-Control": "no-store",
            })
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
            angles = []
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
                if 'name="angles"' in header_block:
                    angles.append(body[:20].decode("utf-8", "replace").strip())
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
                if not _gemini_api_key():
                    raise RuntimeError("GEMINI_API_KEY not set")
                if not IDENTIFY_AI_BUDGET.spend():
                    raise RuntimeError(
                        "daily Gemini budget spent (%d/day)"
                        % IDENTIFY_DAILY_AI_BUDGET
                    )
                results = identify_by_photo_ai(tmp_paths, top_n=5, angles=angles)
                method = "ai"
                if not results:
                    # Empty AI result (no plausible catalog match) --
                    # still useful to fall back to visual similarity
                    # rather than showing nothing.
                    results = identify_by_photo(tmp_paths, top_n=8, angles=angles)
                    method = "local"
            except Exception as ai_err:  # noqa: BLE001
                sys.stderr.write(
                    "[mushroom-index] Gemini identify unavailable, "
                    "falling back to local matcher: %s\n" % ai_err
                )
                results = identify_by_photo(tmp_paths, top_n=8, angles=angles)

            self._send_json({
                "results": _enrich_matches(results),
                "questions": TRAIT_QUESTIONS,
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
            IDENTIFY_SLOTS.release()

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
