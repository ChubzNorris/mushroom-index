# -*- coding: utf-8 -*-
"""Performance guard rails.

The regression these tests exist for: /api/species took 17 s and the
lookalike-pairs endpoint 31 s, because the old resolver compiled a regex per
species-alias pair per look-alike (394,861 compilations per request). These
thresholds are deliberately loose (CI machines vary) but far below the old
behaviour.
"""
import os
import sys
import time
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from support import ROOT  # noqa: F401

import app

BUDGET_MS = 1500


def best_of(fn, runs=3):
    times = []
    for _ in range(runs):
        start = time.perf_counter()
        fn()
        times.append((time.perf_counter() - start) * 1000)
    return min(times)


class Performance(unittest.TestCase):
    def test_serialising_the_catalogue_is_fast(self):
        ms = best_of(lambda: [app.with_image(s) for s in app.SPECIES])
        self.assertLess(ms, BUDGET_MS, "with_image x300 took %.0f ms" % ms)

    def test_lookalike_pairs_are_cheap(self):
        ms = best_of(app.build_lookalike_pairs)
        self.assertLess(ms, BUDGET_MS, "build_lookalike_pairs took %.0f ms" % ms)

    def test_pair_list_is_precomputed(self):
        pairs = app._LOOKALIKE_PAIRS
        self.assertGreater(len(pairs), 100)
        ms = best_of(lambda: app.json.dumps(pairs))
        self.assertLess(ms, 200, "serialising cached pairs took %.0f ms" % ms)

    def test_resolver_is_memoised(self):
        source, label = "sparassis-crispa", "Gyromitra esculenta (False morel)"
        app._RESOLVER.resolve(label, source)          # warm
        ms = best_of(lambda: [app._RESOLVER.resolve(label, source)
                              for _ in range(1000)], runs=3)
        self.assertLess(ms, 100, "1000 cached resolutions took %.0f ms" % ms)


if __name__ == "__main__":
    unittest.main()
