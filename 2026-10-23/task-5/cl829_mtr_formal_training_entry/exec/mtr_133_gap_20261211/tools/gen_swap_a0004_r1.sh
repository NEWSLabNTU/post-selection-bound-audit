#!/usr/bin/env bash
# Generates tools/swap_a0004_<host>_r1.sh for 139 (trig4) and 133 (trig2): owner's approval 2026-12-12 to change the staged
# seed-08 attempt from a0003 to a0004. Trigger and code bytes stay as they are. usage: bash gen_swap_a0004_r1.sh
set -eu
T="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/mtr_133_gap_20261211/tools"
S2="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/mtr08_ledgers_139_20261211/s08_r2"
test "$(sha256sum < "$S2/config_s08_a0004.json" | cut -d' ' -f1)" = b89c43346325a79f3722abbe6c8c5701104aea4a18188d5a80c0ff1f6c5bef5b
for H in 139 133; do
 case $H in 139) R8=/var/tmp/thsxw_mtr_womd08_139_20261212; SESS=cl1017_t139; WIN=trig4;; 133) R8=/var/tmp/thsxw_mtr_womd08_133_20261212; SESS=cl1017_t133; WIN=trig2;; esac
 OUT="$T/swap_a0004_${H}_r1.sh"
 {
 cat <<EOF
set -eu
# Seed-08 on $H: staged attempt a0003 -> a0004 (owner's approval 2026-12-12). Preflight on the CPU in the side folder
# $R8/pf_a0004 (copies of the unchanged package files, the a0004 configuration, the new STAGED.json, the epoch-39 replica
# on the NAS). Only if every row passes: config_s08_a0004.json is added to $R8, the old STAGED.json keeps its bytes under
# the name STAGED.a0003_retired_20261212.json, and the new STAGED.json replaces it in one rename. Trigger and code files
# are not touched. If the running trigger had already ended with a refused receipt and no lock exists, the same
# trig_s08_r3.sh is started once more (guard folder trig/restart_once). Nothing deleted, no signal, no card, no labels.
umask 077
HOST=$H; R8=$R8; SESS=$SESS; WIN=$WIN
EOF
 cat <<'EOF'
cd "$R8"; echo "SWAP_BEGIN $(date -Iseconds)"
sed 's#\([ *]\)trig_s08_r3\.sh$#\1trig/trig_s08_r3.sh#' PAYLOAD_SHA256SUMS.txt | sha256sum -c --strict --quiet && echo "PACKAGE_UNCHANGED_OK"
test ! -e pf_a0004; test ! -e config_s08_a0004.json; test ! -e trig/swap_job.sh
mkdir pf_a0004
base64 -d > pf_a0004/config_s08_a0004.json <<'B64EOF'
EOF
 base64 -w 100 "$S2/config_s08_a0004.json"
 cat <<'EOF'
B64EOF
printf 'HOST=%s; R8=%s; SESS=%s; WIN=%s\n' "$HOST" "$R8" "$SESS" "$WIN" > trig/swap_job.sh
cat >> trig/swap_job.sh <<'JOBEOF'
cd "$R8" || exit 3
echo "JOB_START $(date -Iseconds)"
SHA4=b89c43346325a79f3722abbe6c8c5701104aea4a18188d5a80c0ff1f6c5bef5b
NAS8=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/20261008
REP=$NAS8/epoch=039-bc75ecbce4eb34e50.ckpt.replica
N40=epoch=040-bc75ecbce4eb34e50.ckpt
P=$R8/pf_a0004
fail() { echo "SWAP_FAIL $* $(date -Iseconds)"; exit 0; }
[ "$(sha256sum < "$P/config_s08_a0004.json" | cut -d' ' -f1)" = "$SHA4" ] || fail "config digest"
cp -p preflight_s08_r3.py womd_production_s08_r2_TEMPLATE.py s08_parts.py fill_s08_r2.py "$P/" && ln -s "$(readlink -f s07)" "$P/s07" || fail "side folder"
printf '{"attempt": "a0004", "run_sha256": "%s", "source": "241 /home/thsxw/mtr_formal_241/evo_nas_s08_a0004/MTR_WOMD_S20261008_NAS.json read 12-12 13:09 (wrapper record 6901); replaces a0003, owner approval 12-12"}\n' "$SHA4" > "$P/STAGED.json"
S07R=$(readlink -f s07); PY=$S07R/runtime/bin/python
export PYTHONPATH="$S07R/shared/code/derived:$S07R/shared/repos/MetaDrive:$S07R/shared/repos/ScenarioNet"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261008 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
ok=1
CUDA_VISIBLE_DEVICES= nice -n 10 "$PY" -B "$P/preflight_s08_r3.py" resolved "$P/config_s08_a0004.json" "$SHA4" "$REP" "$REP.tensor_digests.json" > trig/pf_a0004_resolved.log 2>&1
echo "PF8_EXIT resolved $?"; grep -E '^PF8_|Error|Refused' trig/pf_a0004_resolved.log | cut -c1-330 | tail -n 7
grep -q '^PF8_PASS resolved' trig/pf_a0004_resolved.log && grep -q '^PF8_S07 resolved .*cl829-mtr-womd-s20261008-a0004$' trig/pf_a0004_resolved.log && echo "ROW1 preflight epoch 39 PASS" || { echo "ROW1 preflight epoch 39 FAIL"; ok=0; }
# the exact check the trigger will run, on the epoch-39 receipt with its file name moved to epoch 40: new staging accepts, old refuses
sed 's#epoch=039-bc75ecbce4eb34e50#epoch=040-bc75ecbce4eb34e50#' "$REP.tensor_digests.json" > "$P/standin40.json"
c=$("$PY" -I -B "$P/fill_s08_r2.py" check "$P" "$P/standin40.json" "$N40"); rc=$?; echo "NEW_CHECK rc $rc $c"
[ "$rc" = 0 ] && [ "$c" = "CHECK_OK attempt a0004 run_sha256 $SHA4" ] && echo "ROW2 new staging accepts PASS" || { echo "ROW2 FAIL"; ok=0; }
if grep -q '"attempt": "a0003"' STAGED.json; then
  c=$("$PY" -I -B fill_s08_r2.py check "$R8" "$P/standin40.json" "$N40"); rc=$?; echo "OLD_CHECK rc $rc $c" | cut -c1-400
  [ "$rc" = 3 ] && echo "ROW3 old staging refuses as required PASS" || { echo "ROW3 FAIL"; ok=0; }
else echo "ROW3 FAIL STAGED.json is not a0003"; ok=0; fi
[ "$ok" = 1 ] || fail "preflight, STAGED.json unchanged"
[ -d locks/s08_start ] && fail "lock exists, STAGED.json unchanged"
cp "$P/config_s08_a0004.json" config_s08_a0004.json.part && mv -n config_s08_a0004.json.part config_s08_a0004.json || fail "config install"
[ "$(sha256sum < config_s08_a0004.json | cut -d' ' -f1)" = "$SHA4" ] || fail "installed config digest"
cp "$P/STAGED.json" STAGED.json.new && ln STAGED.json STAGED.a0003_retired_20261212.json && mv -f STAGED.json.new STAGED.json || fail "STAGED swap"
echo "SWAPPED $(date -Iseconds)"
sha256sum STAGED.json STAGED.a0003_retired_20261212.json config_s08_a0003.json config_s08_a0004.json
sed 's#\([ *]\)trig_s08_r3\.sh$#\1trig/trig_s08_r3.sh#' PAYLOAD_SHA256SUMS.txt | sha256sum -c --strict --quiet && echo "PACKAGE_UNCHANGED_AFTER_OK"
sleep 20
if pgrep -u thsxw -f "$R8/trig/trig_s08_r3.sh" > /dev/null; then echo "TRIGGER_ALIVE no restart needed"
elif [ ! -d locks/s08_start ] && grep '^CHECK_REFUSED\|TRIG_S08_' trig/s08.log | tail -n 1 | grep -q 'TRIG_S08_STOP receipt check refused' && mkdir trig/restart_once; then
  CMD="env TRIG_HOST=$HOST bash $R8/trig/trig_s08_r3.sh 2>&1 | tee -a $R8/trig/s08.log"
  if tmux has-session -t "$SESS" 2>/dev/null; then tmux new-window -d -t "$SESS:" -n "$WIN" "$CMD"; else tmux new-session -d -s "$SESS" -n "$WIN" "$CMD"; fi
  echo "TRIGGER_RESTARTED_ONCE $(date -Iseconds)"; sleep 3
else echo "TRIGGER_NOT_ALIVE not restarted: report"; fi
tmux list-windows -t "$SESS" 2>&1 | cut -c1-120; tail -n 4 trig/s08.log | cut -c1-300
echo "JOB_DONE $(date -Iseconds)"
JOBEOF
nohup setsid bash trig/swap_job.sh > trig/swap_job.log 2>&1 < /dev/null &
echo "SWAP_JOB_SUBMITTED $!"
for i in $(seq 1 28); do sleep 5; grep -qE '^(JOB_DONE|SWAP_FAIL)' trig/swap_job.log && break; done
cut -c1-500 trig/swap_job.log
echo SWAP_A0004_END
EOF
 } > "$OUT"
 bash -n "$OUT"
 sed -n "/^cat >> trig\/swap_job.sh/,/^JOBEOF/p" "$OUT" | sed '1d;$d' | bash -n
 echo "GEN_OK $H $(sha256sum "$OUT" | cut -c1-64) removal_words $(grep -cE '(^|[ ;|&])r[m] ' "$OUT")"
done
