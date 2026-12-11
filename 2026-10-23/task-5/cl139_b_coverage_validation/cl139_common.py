#!/usr/bin/env python3
"""CL139 shared helpers: structure, data generation, registered + control estimators.

Registered estimator is called directly from stat_inference.py (not copied).
"""
from __future__ import annotations

import hashlib
import math
import sys
from pathlib import Path

import numpy as np

CODE_DIR = Path(r"D:\Codex\NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21\code")
MANIFEST = Path(r"D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\splits\confirmation_recordings.csv")
OUT_DIR = Path(r"D:\Codex\2026-10-23\task-5\cl139_b_coverage_validation")

EXPECTED_SHA = {
    CODE_DIR / "stat_inference.py": "f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df",
    CODE_DIR / "synthetic_validation.py": "e4ff41a781f9d3ad0e2ba77015efad08e593f8c965fabfddb2ef39e63332ac6a",
    MANIFEST: "e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494",
}

if str(CODE_DIR) not in sys.path:
    sys.path.insert(0, str(CODE_DIR))

from stat_inference import analyze_effect, make_index_bundle  # noqa: E402
from synthetic_validation import CITY_COUNTS, read_confirmation_structure  # noqa: E402

REPLICATES = 10_000
OUTER = 2000
BASE_SEED = 20261113
MU_SEED_KEY = 999
BUNDLE_PREFIX = "9161af3c"
THRESHOLD = 0.05 + 3 * math.sqrt(0.05 * 0.95 / 2000)
SHARE = math.sqrt(0.6)
SPEC = math.sqrt(0.4)
K = 4

# cell -> (e distribution, rho_date, rho_veh, h)
CELLS = {
    1: ("normal", 0.0, 0.0, 0.0),
    2: ("normal", 0.0, 0.0, 1.0),
    3: ("normal", 0.0, 0.0, 4.0),
    4: ("t3", 0.0, 0.0, 0.0),
    5: ("rare", 0.0, 0.0, 0.0),
    6: ("sparse", 0.0, 0.0, 0.0),
    7: ("normal", 0.05, 0.0, 0.0),
    8: ("normal", 0.10, 0.0, 0.0),
    9: ("normal", 0.20, 0.0, 0.0),
    10: ("normal", 0.40, 0.0, 0.0),
    11: ("normal", 0.20, 0.0, 1.0),
    12: ("normal", 0.0, 0.02, 0.0),
    13: ("normal", 0.0, 0.05, 0.0),
    14: ("normal", 0.0, 0.10, 0.0),
    15: ("normal", 0.0, 0.20, 0.0),
    16: ("normal", 0.0, 0.10, 1.0),
    17: ("normal", 0.10, 0.05, 0.0),
    18: ("normal", 0.20, 0.10, 0.0),
    19: ("t3", 0.20, 0.0, 0.0),
    20: ("rare", 0.20, 0.0, 0.0),
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_inputs() -> dict:
    got = {}
    for p, exp in EXPECTED_SHA.items():
        s = sha256_file(p)
        got[str(p)] = s
        if s != exp:
            raise SystemExit(f"SHA mismatch for {p}: {s} != {exp}")
    return got


class Structure:
    """Confirmation structure, ordered exactly like read_confirmation_structure / analyze_effect."""

    def __init__(self):
        rows = read_confirmation_structure(MANIFEST)
        self.rows = rows
        self.n = len(rows)
        self.cities = sorted({r["city"] for r in rows}, key=lambda s: s.encode("utf-8"))
        self.vehicles = sorted({r["vehicle"] for r in rows}, key=lambda s: s.encode("utf-8"))
        self.dates = sorted({r["date"] for r in rows}, key=lambda s: s.encode("utf-8"))
        ci = {c: i for i, c in enumerate(self.cities)}
        vi = {v: i for i, v in enumerate(self.vehicles)}
        di = {d: i for i, d in enumerate(self.dates)}
        self.city_idx = np.array([ci[r["city"]] for r in rows])
        self.veh_idx = np.array([vi[r["vehicle"]] for r in rows])
        self.date_idx = np.array([di[r["date"]] for r in rows])
        self.day_names = [r["vehicle_day"] for r in rows]
        self.city_names = [r["city"] for r in rows]

    def check(self):
        if (self.n, len(self.vehicles), len(self.dates)) != (243, 27, 86):
            raise SystemExit(f"structure mismatch: n={self.n} veh={len(self.vehicles)} dates={len(self.dates)}")


def make_mu(st: Structure, h: float) -> np.ndarray:
    """mu_d. Draw order (fixed): a_city (cities in UTF-8 order), a_veh (vehicles sorted),
    a_date (dates sorted), a_d (days in structure order). Same draws for every h>0 cell."""
    if h == 0:
        return np.zeros(st.n)
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([BASE_SEED, MU_SEED_KEY])))
    a_city = rng.standard_normal(len(st.cities))
    a_veh = rng.standard_normal(len(st.vehicles))
    a_date = rng.standard_normal(len(st.dates))
    a_d = rng.standard_normal(st.n)
    return math.sqrt(h / 4) * (a_city[st.city_idx] + a_veh[st.veh_idx] + a_date[st.date_idx] + a_d)


def _mix(rng, draw, size):
    """X_k = sqrt(.6)*X_shared + sqrt(.4)*X_k ; returns shape (K, size). Shared drawn first."""
    shared = draw(rng, size)
    spec = draw(rng, (K, size))
    return SHARE * shared[None, :] + SPEC * spec


def _normal(rng, size):
    return rng.standard_normal(size)


def _t3(rng, size):
    return rng.standard_t(3, size) / math.sqrt(3)


def _rare(rng, size):
    g = rng.standard_normal(size)
    u = rng.random(size)
    return (g + 8.0 * (u < 0.03) - 0.24) / math.sqrt(1 + 64 * 0.03 * 0.97)


def make_eps(st: Structure, dist: str, rho_date: float, rho_veh: float, rng) -> np.ndarray:
    """eps (K, n). Draw order per outer rep (fixed, always drawn even if coefficient is 0):
    Z_date shared(86), Z_date specific(4x86), Z_veh shared(27), Z_veh specific(4x27), then e:
    normal/t3: shared(243), specific(4x243); rare: per block g then U;
    sparse: A(243 uniforms<0.25, shared), g shared(243), g specific(4x243)."""
    zd = _mix(rng, _normal, len(st.dates))[:, st.date_idx]
    zv = _mix(rng, _normal, len(st.vehicles))[:, st.veh_idx]
    if dist == "normal":
        e = _mix(rng, _normal, st.n)
    elif dist == "t3":
        e = _mix(rng, _t3, st.n)
    elif dist == "rare":
        e = _mix(rng, _rare, st.n)
    elif dist == "sparse":
        a = (rng.random(st.n) < 0.25).astype(np.float64)
        g = _mix(rng, _normal, st.n)
        e = a[None, :] * 2.0 * g
    else:
        raise ValueError(dist)
    return math.sqrt(rho_date) * zd + math.sqrt(rho_veh) * zv + math.sqrt(1 - rho_date - rho_veh) * e


def rows_for(st: Structure, y: np.ndarray) -> list[dict]:
    return [{"city": st.city_names[i], "vehicle_day": st.day_names[i], "B": 1.0, "D": float(y[i])}
            for i in range(st.n)]


def control_variance(st: Structure, y: np.ndarray) -> tuple[float, float, bool, dict]:
    """Two-way cluster-robust variance V = V_veh + V_date - V_day (unstratified mean)."""
    n = st.n
    ybar = math.fsum(y) / n
    r = y - ybar
    parts = {}
    for name, idx, G in (("veh", st.veh_idx, len(st.vehicles)), ("date", st.date_idx, len(st.dates)),
                         ("day", np.arange(n), n)):
        sums = np.bincount(idx, weights=r, minlength=G)
        parts[name] = (G / (G - 1)) * float(np.sum(sums ** 2)) / n ** 2
    v = parts["veh"] + parts["date"] - parts["day"]
    fallback = v <= 0
    if fallback:
        v = max(parts.values())
    return ybar, v, fallback, parts
