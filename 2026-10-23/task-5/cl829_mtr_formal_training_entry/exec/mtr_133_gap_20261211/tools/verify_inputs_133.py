"""CL1017-07: verify the seed-independent WOMD full inputs extracted on 133 against the bound digests.

Usage: python -B verify_inputs_133.py FULL_INPUTS_DIR OUT_JSON
Checks the same receipt fields and frozen digests as womd_production_s07_139_20261210.load_inputs, then
recomputes every shard SHA-256 against INPUT.json and requires that w/ holds exactly the manifest shards.
Writes OUT_JSON (must not exist). Exit 0 and INPUTS_VERIFIED on success, exit 3 and INPUTS_REFUSED otherwise.
"""
import hashlib
import json
import sys
from pathlib import Path

WINDOWS = 5858
ACTIONS = 3150786
FROZEN = {"INPUT.json": "a49f206229739486bee1567cd0300d64d11fe94b0aac3d77d8259a358b1b4390",
          "SELECTION.json": "630de8a26781af773940f4c108bb6bab512b44056e968cdc1b889b0d5084b34e",
          "BUILD_RECEIPT.json": "6aeb1dc8d69339a3246481814bd9a5b42da130bc94ef4d8eb7f79308b982dced"}


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    root, out = Path(sys.argv[1]), Path(sys.argv[2])
    if out.exists():
        raise SystemExit("output exists")
    problems = []
    got = {n: sha_file(root / n) for n in FROZEN}
    problems += ["%s digest %s" % (n, got[n]) for n in FROZEN if got[n] != FROZEN[n]]
    receipt = json.loads((root / "BUILD_RECEIPT.json").read_text())
    fields = (receipt["windows_matched"], receipt["windows_failed"], receipt["prefix_windows"],
              receipt["prefix_actions"], receipt["mtr_actions_formula_all_windows"])
    if fields != (WINDOWS, 0, WINDOWS, ACTIONS, ACTIONS):
        problems.append("receipt counts %r" % (fields,))
    if [receipt["input_manifest_sha256"], receipt["selection_sha256"]] != [FROZEN["INPUT.json"], FROZEN["SELECTION.json"]]:
        problems.append("receipt names other manifest digests")
    manifest = json.loads((root / "INPUT.json").read_text())
    selection = json.loads((root / "SELECTION.json").read_text())
    items = manifest["windows"]
    pairs = [(i["meta"]["window_id"], i["sha256"]) for i in items]
    if len(pairs) != WINDOWS or len({p[0] for p in pairs}) != WINDOWS or pairs != [
            (w["window_id"], w["npz_sha256"]) for w in selection["windows"]]:
        problems.append("ordered windows or shard digests differ between INPUT and SELECTION")
    expected = {i["file"]: i["sha256"] for i in items}
    present = {"w/" + p.name for p in (root / "w").iterdir()}
    if present != set(expected):
        problems.append("w/ holds %d files, manifest names %d; extra %d missing %d" % (
            len(present), len(expected), len(present - set(expected)), len(set(expected) - present)))
    bad, nbytes = [], 0
    for rel, digest in expected.items():
        p = root / rel
        if not p.is_file():
            continue
        nbytes += p.stat().st_size
        if sha_file(p) != digest:
            bad.append(rel)
    if bad:
        problems.append("%d shard digests differ, first %s" % (len(bad), bad[0]))
    result = {"root": str(root), "frozen_digests": got, "windows": len(items), "shards_checked": len(expected),
              "shard_bytes": nbytes, "shard_digest_mismatches": len(bad), "problems": problems,
              "verdict": "pass" if not problems else "refused"}
    out.write_text(json.dumps(result, indent=1, sort_keys=True))
    if problems:
        print("INPUTS_REFUSED", json.dumps(problems), flush=True)
        raise SystemExit(3)
    print("INPUTS_VERIFIED", len(items), len(expected), nbytes, flush=True)


if __name__ == "__main__":
    main()
