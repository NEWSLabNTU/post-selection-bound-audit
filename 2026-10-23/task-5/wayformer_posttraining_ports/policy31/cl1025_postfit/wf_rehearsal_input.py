"""Stage A only. No real-reader authority, unlock or output-root allowance."""
from pathlib import Path
import hashlib, json, math

def prepare(a):
    base = Path(__file__).resolve().parent
    r = Path(a.fixture_root).resolve(strict=True)
    if r.parent != base or not r.name.startswith("synthetic_"):
        raise ValueError("expected fresh CL1025 synthetic fixture root")
    if (r / "CL1025_SYNTHETIC_ONLY").read_text(encoding="ascii") != "CL1025 synthetic fixture\n":
        raise ValueError("not a CL1025 synthetic fixture")
    for key in ("code", "features", "labels", "actions_dir", "selection_dir",
                "reference", "stat_inference", "out"):
        p = getattr(a, key, None)
        if p and not Path(p).resolve().is_relative_to(r):
            raise ValueError("non-rehearsal input/output " + key)
    b = Path(a.delta_lock).read_bytes()
    lock_sha = hashlib.sha256(b).hexdigest()
    expected = (base / "DELTA_LOCK_SHA256.txt").read_text(encoding="ascii").strip()
    if lock_sha != expected:
        raise ValueError("Wayformer Delta lock digest mismatch")
    d = json.loads(b)["delta_wf_mm"]
    if type(d) not in (int, float) or not math.isfinite(d) or d <= 0:
        raise ValueError("invalid Wayformer Delta lock")
    h = json.loads((Path(a.labels) / "HEADER.json").read_bytes())
    if h.get("synthetic") is not True or h.get("synthetic_marker") != "CL162-SYNTHETIC-LABELS-NOT-DERIVED-FROM-ANY-LEDGER":
        raise ValueError("non-synthetic header refused")
    return d, lock_sha
