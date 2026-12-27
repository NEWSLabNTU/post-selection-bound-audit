#!/usr/bin/env bash
# r3 of gen_pf3_start_trig8_r2.sh (615746fa): PAYLOAD_SHA256SUMS.txt was written on the PC by Git Bash sha256sum, whose lines
# read "<hash> *<name>"; the r2 rewrite matched only "<hash>  <name>" and so failed again on 139 (PC 00:56:50, before any change).
# The rewrite now keeps either separator: s#\([ *]\)trig_s08_r3\.sh$#\1trig/trig_s08_r3.sh# (tried on the PC on both formats).
# Generates tools/pf3_start_trig8_<host>_r3.sh for 139 and 133 (CL1017-17, acceptance plan r3: P8-1 with preflight_s08_r3.py,
# T8 rows taken from the stage job log, then the tmux window). usage: bash gen_pf3_start_trig8_r3.sh
set -eu
T="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/mtr_133_gap_20261211/tools"
S2="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/mtr08_ledgers_139_20261211/s08_r2"
for H in 139 133; do
 case $H in 139) R8=/var/tmp/thsxw_mtr_womd08_139_20261212; SESS=cl1017_t139; WIN=trig4;; 133) R8=/var/tmp/thsxw_mtr_womd08_133_20261212; SESS=cl1017_t133; WIN=trig2;; esac
 OUT="$T/pf3_start_trig8_${H}_r3.sh"
 {
 cat <<EOF
set -eu
# r3 of pf3_start_trig8_${H}_r2.sh (payload list rewrite keeps the "*" or space separator of the PC sha256sum lines).
# CL1017-17 on $H, acceptance plan r3 (P8-1 and T8-1...T8-10): the stage job (stage_trig8_${H}_r2.sh) refuses P8-1 because
# preflight_s08_r2.py left RUN_IDENTITY unfilled. This installs preflight_s08_r3.py (5423b7ee) in $R8, then one
# detached job: P8-1 resolved (must pass) and unresolved (must be refused by bound()); the T8 and space cases are taken
# from the stage job's own log (same trig_s08_r3.sh bytes, checked by PAYLOAD_SHA256SUMS); only if every row passes and
# no window $WIN exists yet: tmux window $WIN in session $SESS. No card, no labels, nothing deleted, no signal.
umask 077
HOST=$H; R8=$R8; SESS=$SESS; WIN=$WIN
EOF
 cat <<'EOF'
cd "$R8"; date -Iseconds
grep -qE '^(STAGE_FAIL|ALL_PASS)' trig/stage_job.log || { echo "PF3_REFUSED stage job has not ended"; exit 3; }
sed 's#\([ *]\)trig_s08_r3\.sh$#\1trig/trig_s08_r3.sh#' PAYLOAD_SHA256SUMS.txt | sha256sum -c --strict
test ! -e preflight_s08_r3.py
cat > preflight_s08_r3.py <<'PAYLOADEOF'
EOF
 cat "$S2/preflight_s08_r3.py"
 cat <<'EOF'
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
EOF
 } > "$OUT"
 bash -n "$OUT"
 echo "GEN_OK $H $(sha256sum "$OUT" | cut -c1-64) removal_words $(grep -cE '(^|[ ;|&])r[m] ' "$OUT")"
done
