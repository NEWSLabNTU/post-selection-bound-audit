"""Seed-08 run configuration a0003 -> a0004: decode the fetched copy, check its digest, and accept only the 13 named
differences (owner's ruling 2026-12-12: attempt name, paths, resume source; a 14th, or any difference in seed, data,
model, precision or evaluation parameters, stops).

usage: python -B config_diff_a0003_a0004_r1.py FETCH_STDOUT CONFIG_A0003 OUT_A0004
Writes OUT_A0004 (exclusive create) only when every check passes. Exit 0 DIFF_OK, 3 DIFF_REFUSED.
"""
import base64
import hashlib
import json
import sys
from pathlib import Path

SHA3 = "573efdc3b01d52e53515ec660365398038d6876c869dd7a6dcc236252750e353"
SHA4 = "b89c43346325a79f3722abbe6c8c5701104aea4a18188d5a80c0ff1f6c5bef5b"
R = "/home/thsxw/mtr_formal_241/"
E3, E4 = R + "evo_nas_s08_a0003/", R + "evo_nas_s08_a0004/"
C = R + "control/cl829-mtr-womd-s20261008/"
RUN = R + "runs/cl829-mtr-womd-s20261008-"
A = "<absent>"
HEX = "<sha256>"
# key -> (class, expected a0003 value, expected a0004 value); HEX = any 64-hex value, different on the two sides
ALLOWED = {
    "/fields/controlled_stop/value/control_path": ("path", C + "controlled_stop_a0003.json", C + "controlled_stop_a0004.json"),
    "/fields/formal_run_application/value/path": ("path", E3 + "application_nas.json", E4 + "application_nas.json"),
    "/fields/formal_run_application/value/sha256": ("path (digest of that file)", HEX, HEX),
    "/fields/output_dir/value": ("path", RUN + "a0003", RUN + "a0004"),
    "/fields/parent_roots/value/2/lineage_sha256": ("resume source", A, HEX),
    "/fields/parent_roots/value/2/path": ("resume source", A, RUN + "a0003"),
    "/fields/parent_roots/value/2/root_id": ("resume source", A, "cl829-mtr-womd-s20261008-a0003"),
    "/fields/run_identity/value": ("attempt name", "cl829-mtr-womd-s20261008-a0003", "cl829-mtr-womd-s20261008-a0004"),
    "/fields/verification_roots/value/1/path": ("resume source", A, RUN + "a0003/verification_records.jsonl"),
    "/fields/verification_roots/value/1/sha256": ("resume source", A, HEX),
    "/mtr/mount_status_path": ("path", C + "mount_lost_a0003.json", C + "mount_lost_a0004.json"),
    "/mtr/restart/path": ("path", E3 + "restart_s20261008_nas.json", E4 + "restart_s20261008_nas.json"),
    "/mtr/restart/sha256": ("path (digest of that file)", HEX, HEX),
}


def flat(v, k=""):
    if isinstance(v, dict):
        if not v:
            yield k, "{}"
        for a in v:
            yield from flat(v[a], k + "/" + str(a))
    elif isinstance(v, list):
        if not v:
            yield k, "[]"
        for i, a in enumerate(v):
            yield from flat(a, k + "/%d" % i)
    else:
        yield k, v


def ok(want, got):
    if want == HEX:
        return isinstance(got, str) and len(got) == 64 and all(c in "0123456789abcdef" for c in got)
    return want == got


def main():
    lines = Path(sys.argv[1]).read_text(encoding="utf-8", errors="replace").splitlines()
    raw4 = base64.b64decode(lines[lines.index("CONFIG_B64_BEGIN") + 1].strip(), validate=True)
    raw3 = Path(sys.argv[2]).read_bytes()
    bad = []
    for name, raw, want in (("a0003", raw3, SHA3), ("a0004", raw4, SHA4)):
        got = hashlib.sha256(raw).hexdigest()
        print("CONFIG", name, len(raw), got)
        if got != want:
            bad.append("digest of %s" % name)
    a, b = dict(flat(json.loads(raw3))), dict(flat(json.loads(raw4)))
    keys = sorted(k for k in set(a) | set(b) if type(a.get(k, A)) is not type(b.get(k, A)) or a.get(k, A) != b.get(k, A))
    print("KEYS a0003 %d a0004 %d differing %d" % (len(a), len(b), len(keys)))
    for i, k in enumerate(keys, 1):
        va, vb = a.get(k, A), b.get(k, A)
        if k not in ALLOWED:
            print("DIFF %02d NOT_ALLOWED %s | %s | %s" % (i, k, va, vb)); bad.append("extra key " + k); continue
        cls, wa, wb = ALLOWED[k]
        good = ok(wa, va) and ok(wb, vb)
        print("DIFF %02d %s [%s] %s | %s | %s" % (i, "ok" if good else "VALUE_NOT_AS_NAMED", cls, k, va, vb))
        if not good:
            bad.append("value of " + k)
    for k in ALLOWED:
        if k not in keys:
            print("MISSING_DIFF", k); bad.append("missing " + k)
    if len(keys) != 13:
        bad.append("count %d" % len(keys))
    if bad:
        print("DIFF_REFUSED", "; ".join(bad)); return 3
    with open(sys.argv[3], "xb") as f:
        f.write(raw4)
    print("DIFF_OK 13 of 13, written", sys.argv[3]); return 0


if __name__ == "__main__":
    sys.exit(main())
