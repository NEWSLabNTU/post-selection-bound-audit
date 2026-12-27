set -eu
# CL1017-07 stage 1 on 133: create the own seed-07 runtime under /var/tmp (never /mnt/p5plus) and start the
# detached copy/verify job. Reads only the NAS staged copies (env tar e63bd4ba, inputs tar, 07 epoch-40 replica).
umask 077
D=/var/tmp/thsxw_mtr_womd07_133_20261211
date -Iseconds
test ! -e "$D" || { echo "STAGE_REFUSED target exists"; exit 3; }
avail=$(df -B1 --output=avail /var/tmp | tail -1 | tr -d ' ')
echo "VARTMP_AVAIL $avail"
test "$avail" -ge 200000000000 || { echo "STAGE_REFUSED less than 200 GB free on /var/tmp"; exit 3; }
mkdir "$D" "$D/stage" "$D/runtime" "$D/full_inputs" "$D/tools"
cat > "$D/tools/verify_inputs_133.py" <<'PYEOF'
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
PYEOF
cat > "$D/tools/env_check_133.py" <<'PYEOF'
"""CL1017-07: report the unpacked runtime's versions on 133 without touching the GPU (run with CUDA_VISIBLE_DEVICES empty)."""
import sys

import numpy
import torch

ok = (torch.__version__, torch.version.cuda) == ("2.11.0+cu128", "12.8")
print("RUNTIME_VERSIONS", sys.version.split()[0], torch.__version__, torch.version.cuda, numpy.__version__,
      "match" if ok else "differ", flush=True)
sys.exit(0 if ok else 3)
PYEOF
cat > "$D/stage_inner.sh" <<'SHEOF'
set -eu
umask 077
D=/var/tmp/thsxw_mtr_womd07_133_20261211
N=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
cd "$D"
trap 'echo "STAGE_FAILED line $LINENO $(date -Iseconds)"' ERR
t() { printf '%s %s\n' "$1" "$(date -Iseconds)"; }
t STAGE_START
ionice -c 3 nice -n 10 cp "$N/s06_133_replay_20261210/environment.tar" stage/environment.tar
h=$(sha256sum stage/environment.tar | cut -d' ' -f1); echo "ENV_TAR_SHA $h"
test "$h" = e63bd4ba92e0b23c90daaa5c751e8388c2d4b5e827efbf39c4db0cf23d254b6d
nice -n 10 tar xf stage/environment.tar -C runtime
t ENV_UNPACKED
CUDA_VISIBLE_DEVICES= runtime/bin/python -B tools/env_check_133.py
ionice -c 3 nice -n 10 cp "$N/s07_139_full_inputs_20261210/inputs.tar" stage/inputs.tar
echo "INPUTS_TAR_SHA $(sha256sum stage/inputs.tar | cut -d' ' -f1)"
nice -n 10 tar xf stage/inputs.tar -C full_inputs
t INPUTS_UNPACKED
CUDA_VISIBLE_DEVICES= nice -n 10 runtime/bin/python -B tools/verify_inputs_133.py full_inputs FULL_INPUTS_VERIFIED_133.json
C='epoch=040-bc707b8aed7014791.ckpt.replica'
ionice -c 3 nice -n 10 cp "$N/20261007/$C" "$N/20261007/$C.tensor_digests.json" .
c=$(sha256sum "$C" | cut -d' ' -f1); echo "CKPT_SHA $c"
test "$c" = 3886714c215205d82df8a4b611b4bb0212388291361c0106c95ad605ecb0513f
r=$(sha256sum "$C.tensor_digests.json" | cut -d' ' -f1); echo "RECEIPT_SHA $r"
test "$r" = a00f219ecf02f8a09b3a829b4ae87de996c4de831e6eabe147bbebacfffee0db
df -B1 --output=avail /var/tmp | tail -1 | sed 's/^/VARTMP_AVAIL_AFTER /'
t STAGE_DONE
SHEOF
sha256sum "$D/tools/verify_inputs_133.py" "$D/tools/env_check_133.py" "$D/stage_inner.sh"
nohup setsid bash "$D/stage_inner.sh" > "$D/stage.log" 2>&1 < /dev/null &
echo $! > "$D/stage.pid"
echo "STAGE_SUBMITTED $(cat "$D/stage.pid")"
sleep 5
cat "$D/stage.log"
echo CL1017_07_STAGE1_END
