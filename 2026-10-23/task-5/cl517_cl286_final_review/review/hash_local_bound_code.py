"""CL517 review: read-only. Hash local copies of bound code files (outside the packet) and compare
them with the digests in amendment04/config.json 'dependencies' and with the member table of
RELEASE_PROCEDURE_AMENDMENT_04.md. No file is modified. No truth file is touched.

Usage: python -I hash_local_bound_code.py
"""
import hashlib
import json
import os
import re

ROOT = r"D:\Codex\2026-10-23\task-5"
PKG = os.path.join(ROOT, "cl286_noise_controls_execution", "amendment04")


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


cfg = json.load(open(os.path.join(PKG, "config.json"), encoding="utf-8"))
dep = cfg["dependencies"]

print("== local copies of bound code vs config.json dependencies ==")
local = {
    "/home/thsxw/cl131/formal_s20261007/code/cl131/scoring.py": r"cl131_post_seed2_tools\tools\cl131\scoring.py",
    "/home/thsxw/cl131/formal_s20261007/code/cl131/common.py": r"cl131_post_seed2_tools\tools\cl131\common.py",
    "/home/thsxw/cl131/formal_s20261007/code/cl131/ledger.py": r"cl131_post_seed2_tools\tools\cl131\ledger.py",
    "/home/thsxw/cl131/cl151_scoring/cl100_f3_scorer/ego_scorer.py": r"cl100_f3_scorer\ego_scorer.py",
    "/home/thsxw/cl131/formal_s20261006/cl182/cl152_desc.py": r"cl152_seed2_oracle_descriptives\cl152_desc.py",
    "/home/thsxw/cl131/formal_s20261006/cl182/cl167_wrap.py": r"cl167_seed3_scoring_and_descriptives\cl167_wrap.py",
    "/home/thsxw/cl131/cl286_noise_controls_execution/amendment01/vendor/wrap_cl168.py": r"cl286_noise_controls_execution\amendment04\vendor\wrap_cl168.py",
    "/home/thsxw/cl131/cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py": r"cl286_noise_controls_execution\amendment04\vendor\cl168_cross.py",
}
for remote, rel in local.items():
    p = os.path.join(ROOT, rel)
    if not os.path.isfile(p):
        print("ABSENT  ", rel)
        continue
    got = sha(p)
    print("MATCH   " if got == dep[remote] else "DIFFERS ", rel, got, "expected", dep[remote])

print()
print("== release procedure member table vs current amendment04 files ==")
text = open(os.path.join(ROOT, "cl286_noise_controls_execution", "RELEASE_PROCEDURE_AMENDMENT_04.md"),
            encoding="utf-8").read().splitlines()
for number, line in enumerate(text, 1):
    m = re.match(r"\| `amendment04/([^`]+)` \| `([0-9a-f]{64})` \|", line)
    if not m:
        continue
    p = os.path.join(PKG, m.group(1).replace("/", os.sep))
    got = sha(p) if os.path.isfile(p) else None
    print("line %d %-60s %s" % (number, m.group(1), "same" if got == m.group(2) else "DIFFERS table=%s file=%s" % (m.group(2), got)))

print()
print("== packet manifest.json vs current amendment04 files ==")
man = json.load(open(os.path.join(PKG, "manifest.json"), encoding="utf-8"))
for name, want in sorted(man.items()):
    p = os.path.join(PKG, name.replace("/", os.sep))
    got = sha(p) if os.path.isfile(p) else None
    if got != want:
        print("DIFFERS ", name, "manifest=%s file=%s" % (want, got))
print("manifest members: %d" % len(man))
