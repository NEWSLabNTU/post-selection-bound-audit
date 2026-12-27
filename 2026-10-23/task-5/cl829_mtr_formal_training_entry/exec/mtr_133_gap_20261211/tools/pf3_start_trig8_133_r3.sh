set -eu
# r3 of pf3_start_trig8_133_r2.sh (payload list rewrite keeps the "*" or space separator of the PC sha256sum lines).
# CL1017-17 on 133, acceptance plan r3 (P8-1 and T8-1...T8-10): the stage job (stage_trig8_133_r2.sh) refuses P8-1 because
# preflight_s08_r2.py left RUN_IDENTITY unfilled. This installs preflight_s08_r3.py (5423b7ee) in /var/tmp/thsxw_mtr_womd08_133_20261212, then one
# detached job: P8-1 resolved (must pass) and unresolved (must be refused by bound()); the T8 and space cases are taken
# from the stage job's own log (same trig_s08_r3.sh bytes, checked by PAYLOAD_SHA256SUMS); only if every row passes and
# no window trig2 exists yet: tmux window trig2 in session cl1017_t133. No card, no labels, nothing deleted, no signal.
umask 077
HOST=133; R8=/var/tmp/thsxw_mtr_womd08_133_20261212; SESS=cl1017_t133; WIN=trig2
cd "$R8"; date -Iseconds
grep -qE '^(STAGE_FAIL|ALL_PASS)' trig/stage_job.log || { echo "PF3_REFUSED stage job has not ended"; exit 3; }
sed 's#\([ *]\)trig_s08_r3\.sh$#\1trig/trig_s08_r3.sh#' PAYLOAD_SHA256SUMS.txt | sha256sum -c --strict
test ! -e preflight_s08_r3.py
cat > preflight_s08_r3.py <<'PAYLOADEOF'
"""r3 supersedes preflight_s08_r2.py (52a7f1d6): r2 loaded the unfilled template, whose RUN_IDENTITY ends in
'__ATTEMPT__', so load_run_config refused both modes on 139 at 12-12 00:49 before any path was checked. r3 sets
b.RUN_IDENTITY from STAGED.json (the filled production script carries it in its own source).
CL1017-17 acceptance plan r2 P8-1: CPU path preflight of the seed-08 runtime folder. No card, no forward pass, no
ledger, no labels; writes nothing (run with -B).

usage, from RUNTIME8 with the run script's environment and CUDA_VISIBLE_DEVICES="":
  python -B preflight_s08_r2.py resolved|unresolved CONFIG RUN_SHA REPLICA RECEIPT
Loads womd_production_s08_r2_TEMPLATE.py of this folder as a module (its S07 is the resolved RUNTIME/s07) and mirrors its
build() up to the model and the tensor-receipt check: inputs, run configuration digest, process environment, shared
paths, anchors digest, Torch and CUDA build, bound entry package, receipt seed identity, model built from the replica on
the CPU with the recomputed per-tensor digests compared with the receipt. 'unresolved' uses the symlink path RUNTIME/s07
instead, and must be refused by the entry package's bound() check (the 12-12 00:09 failure on 139).
"""
import importlib.util
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("tpl_s08_r2", HERE / "womd_production_s08_r2_TEMPLATE.py")
tpl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tpl)
b = tpl.b
b.RUN_IDENTITY = "cl829-mtr-womd-s20261008-" + json.loads((HERE / "STAGED.json").read_text())["attempt"]


def main():
    mode, cfg, run_sha, replica, receipt_path = sys.argv[1:6]
    s07 = tpl.S07 if mode == "resolved" else tpl.RUNTIME / "s07"
    print("PF8_S07", mode, s07, b.RUN_IDENTITY, flush=True)
    manifest, chosen, digests = tpl.load_inputs(s07 / "full_inputs")
    print("PF8_INPUTS", len(chosen), digests[0], digests[1], flush=True)
    _, values, _ = b.load_run_config(cfg, run_sha)
    expected = {k: v for k, v in values["required_process_env"].items() if k != "CUDA_VISIBLE_DEVICES"}
    observed = {k: os.environ.get(k) for k in expected}
    if observed != expected:
        raise b.Refused("production environment differs: %r vs %r" % (observed, expected))
    shared = s07 / "shared"
    old = Path(values["unitraj_root"])
    values["unitraj_root"] = str(shared / "src")
    for name in ("upstream_config_yaml", "method_yaml"):
        x = values[name]
        x["path"] = str(shared / "src" / Path(x["path"]).relative_to(old))
    values["mtr"]["anchors"]["path"] = str(shared / "intention_A.pkl")
    if b.sha256_file(values["mtr"]["anchors"]["path"]) != values["mtr"]["anchors"]["sha256"]:
        raise b.Refused("anchor digest differs")
    if (b.torch.__version__, b.torch.version.cuda) != ("2.11.0+cu128", "12.8"):
        raise b.Refused("production Torch or CUDA differs")
    mods, entry_code = b.import_entry_package(str(shared / "entry_evo"), values)
    receipt = json.loads(Path(receipt_path).read_bytes())
    if receipt["identity"] != b.REGISTERED_IDENTITY:
        raise b.Refused("receipt seed identity differs")
    model, nms, info = b.build_route_model(mods, values, replica, receipt)
    keep = ("route_loaded_modules", "bound_sources", "mtr_source_sha256", "nms_source_sha256", "num_future_frames")
    print("PF8_MODEL", json.dumps({k: info.get(k) for k in keep}, sort_keys=True), flush=True)
    print("PF8_CODE", json.dumps(tpl.code_digests(), sort_keys=True), flush=True)
    print("PF8_ENTRY", json.dumps(entry_code, sort_keys=True)[:400], flush=True)
    print("PF8_PASS", mode, flush=True)


if __name__ == "__main__":
    main()
PAYLOADEOF
test "$(sha256sum preflight_s08_r3.py | cut -d' ' -f1)" = 5423b7ee172f527931c833dba08594c2ae685c123c3094e2637fddb7392a266b || { echo "PF3_DIGEST_MISMATCH"; exit 3; }
echo "PF3_INSTALL_OK"
printf 'HOST=%s; R8=%s; SESS=%s; WIN=%s\n' "$HOST" "$R8" "$SESS" "$WIN" > trig/pf3_job.sh
cat >> trig/pf3_job.sh <<'JOBEOF'
cd "$R8"; echo "JOB_START $(date -Iseconds)"
S07R=$(readlink -f s07)
NAS8=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/20261008
REP=$NAS8/epoch=028-b080d319b88f4434c.ckpt.replica
export PYTHONPATH="$S07R/shared/code/derived:$S07R/shared/repos/MetaDrive:$S07R/shared/repos/ScenarioNet"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261008 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
ok=1
for m in resolved unresolved; do
  CUDA_VISIBLE_DEVICES= nice -n 10 "$S07R/runtime/bin/python" -B preflight_s08_r3.py $m "$R8/config_s08_a0003.json" \
    573efdc3b01d52e53515ec660365398038d6876c869dd7a6dcc236252750e353 "$REP" "$REP.tensor_digests.json" > "trig/pf3_$m.log" 2>&1
  echo "PF8_EXIT $m $?"; grep -E '^PF8_|Error|Refused' "trig/pf3_$m.log" | cut -c1-600 | tail -n 8
done
grep -q '^PF8_PASS resolved' trig/pf3_resolved.log && echo "P8-1 resolved PASS" || { echo "P8-1 resolved FAIL"; ok=0; }
if grep -q 'Path or digest differs from binding' trig/pf3_unresolved.log && ! grep -q '^PF8_PASS' trig/pf3_unresolved.log; then echo "P8-1 unresolved refused as required PASS"; else echo "P8-1 unresolved FAIL"; ok=0; fi
for c in A B C D E F G H J S; do grep -q "^CASE $c PASS" trig/stage_job.log && echo "T8 $c PASS (stage job)" || { echo "T8 $c FAIL or missing"; ok=0; }; done
grep -q '^CASE A extra .* result 1$' trig/stage_job.log && echo "T8 A extra PASS" || { echo "T8 A extra FAIL"; ok=0; }
grep -c '^CASE .* FAIL' trig/stage_job.log | sed 's/^/STAGE_FAIL_LINES /'
tmux list-windows -t "$SESS" -F '#W' 2>/dev/null | grep -qx "$WIN" && { echo "PF3_STOP window $WIN already exists"; ok=0; }
[ "$ok" = 1 ] || { echo "PF3_FAIL: no tmux window started $(date -Iseconds)"; exit 0; }
echo "ALL_PASS $(date -Iseconds)"
CMD="env TRIG_HOST=$HOST bash $R8/trig/trig_s08_r3.sh 2>&1 | tee -a $R8/trig/s08.log"
if tmux has-session -t "$SESS" 2>/dev/null; then tmux new-window -d -t "$SESS:" -n "$WIN" "$CMD"; else tmux new-session -d -s "$SESS" -n "$WIN" "$CMD"; fi
sleep 3
tmux list-windows -t "$SESS"; tail -n 3 trig/s08.log
echo "JOB_DONE $(date -Iseconds)"
JOBEOF
nohup setsid bash trig/pf3_job.sh > trig/pf3_job.log 2>&1 < /dev/null &
echo "PF3_JOB_SUBMITTED $!"
sleep 75
cut -c1-400 trig/pf3_job.log
echo CL1017_17_PF3_END
