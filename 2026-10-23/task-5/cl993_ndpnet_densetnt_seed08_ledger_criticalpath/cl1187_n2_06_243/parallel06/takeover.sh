set -eu
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
A=$J/parallel06_01
test "$(hostname)" = newslab-server243
test "$(id -un)" = thsxw
cd "$J"
echo '505b1690c35852053f81382453a479aac523da92f510cc2a536fbc255c1e16a1  SUMS
3c5157a247dd4f20e4d2530e75756339b5c1e196c616e01cf9a39394b35833d3  switch_n2_06/SUMS' | sha256sum -c -
sha256sum -c --quiet SUMS
(cd switch_n2_06;sha256sum -c --quiet SUMS)
date -Is
set +e
trap 'echo "PARALLEL_END rc=$? $(date -Is)"' EXIT
set -u
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; PY=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python; SMI=nvidia-smi
W=$J/switch_n2_06; CFG=$W/config_N2_06.json; N1S=cl1180_n1; SEED=20261006; NEED=8000; PAUSE=60; GPU=GPU-504f0769-b94e-4232-054b-4e32ae1ebbbb
CAP=$(date -d '2026-12-21T00:00:00+08:00' +%s); SID=$(date +%Y%m%dT%H%M%S); OWN="cl1187_switch $SID"
log() { echo "$(date -Is) $*"; }
end() { log "SWITCH_END rc=$*"; exit "$1"; }
code_ok() { (cd "$J" && sha256sum -c --quiet SUMS) > /dev/null 2>&1 && (cd "$W" && sha256sum -c --quiet SUMS) > /dev/null 2>&1; }
n1_alive() { tmux has-session -t "=$N1S" 2>/dev/null; }
n1_rc() { grep -E " JOB_(START|END) " "$J/job_N1.log" | tail -1 | sed -n 's/.* JOB_END rc=\([0-9]*\).*/\1/p'; }  # empty: no end line after the last start line
n1_ok() { n1_alive || [ "$(n1_rc)" = 0 ]; }  # at work, or every shard of all seeds done
good() { [ -e "$1" ] && grep -q '^ "exit": 0$' "$1"; }  # a seed total
stranger() { [ -e "$J/YIELD" ] && [ "$(cat "$J/YIELD" 2>/dev/null)" != "$OWN" ]; }
free_card() { local m; m=$($SMI -i "$GPU" --query-gpu=memory.free --format=csv,noheader,nounits 2>/dev/null | head -1 | tr -d ' \r'); case "$m" in ""|*[!0-9]*) echo 0 ;; *) echo "$m" ;; esac; }
start_check() {  # two windows of seed 06 on the card, whole path: forwards, keys, identity, values, controls, readings
  local t=$W/start_$SID a=0 rc; mkdir "$t"; while :; do a=$((a + 1))
    local i=0; until [ "$(free_card)" -ge "$((2*NEED))" ]; do stranger && return 91; [ $((i % 30)) = 0 ] && log "WAIT_CARD free $(free_card) MiB"; i=$((i + 1)); [ "$(date +%s)" -ge "$CAP" ] && return 23; sleep "$PAUSE"; done
    CUDA_VISIBLE_DEVICES=$GPU timeout --signal=TERM 3600 "$PY" -B "$J/code/n0_ledger_r5.py" --model ndpnet --seed $SEED --checkpoint "$(sed -n "/\"$SEED\": {/,/}/s/.*\"weight\": \"\(.*\)\",/\1/p" "$CFG")" --inputs "$(sed -n 's/^ "inputs": "\(.*\)",$/\1/p' "$CFG")" --device cuda:0 --output "$t/two_a$a" --arms N2:0 --keep-tail --windows "$J/lists/card_two.txt" > "$t/two_a$a.log" 2>&1; rc=$?
    [ "$rc" = 0 ] && break; log "START_FORWARD a$a rc=$rc $(tail -1 "$t/two_a$a.log" | cut -c1-200)"; [ "$a" -ge 3 ] && return 60; sleep "$PAUSE"; done
  CUDA_VISIBLE_DEVICES= "$PY" -B "$J/code/check_zero.py" "$CFG" $SEED "$J/lists/card_two.txt" "$t/two_a$a" "$t/two.json" "$t/two.npz" > "$t/two.txt" 2>&1; rc=$?; log "START_READING rc=$rc $(tail -1 "$t/two.txt" | cut -c1-900)"; [ "$rc" = 0 ] || return 60
  [ "$(grep -cE '^  "(over_1e3_rows|over_1e3_rows_first30|top_differs_rows|failing_windows)": 0,$' "$t/two.json")" = 4 ] || return 60; echo "$t" > "$W/START_OK"
}
log "SWITCH_START session $SID pid $$ config $(sha256sum < "$CFG" | cut -d' ' -f1)"; code_ok || end 25 "a file differs from the approved digests"
for v in $(sed -n '/^ "env": {/,/^ }/s/^  "\([A-Z0-9_]*\)": "\(.*\)",\{0,1\}$/\1=\2/p' "$CFG"); do export "$v"; done; export TMPDIR="$J/tmp" XDG_CACHE_HOME="$J/tmp" XDG_CONFIG_HOME="$J/tmp" MPLCONFIGDIR="$J/tmp" TORCH_HOME="$J/tmp" CUDA_CACHE_PATH="$J/tmp"

exec 9>>"$J/tmp/runner_N2.lock" || exit 26
flock -n 9 || exit 26
"$PY" -B "$J/code/runner.py" "$CFG" check || exit 25
[ "$(free_card)" -ge 16000 ] || exit 23
[ "$(df -B1 --output=avail /mnt/disk1 | tail -1)" -ge 200000000000 ] || exit 23
python3 -IB "$A/guard.py" retire || exit 54
[ ! -e "$J/YIELD" ] && [ ! -e "$W/START_OK" ] && n1_alive && code_ok || exit 54
start_check; rc=$?; log "START_CHECK rc=$rc"; [ "$rc" = 0 ] || exit "$rc"
[ ! -e "$J/YIELD" ] && n1_alive && code_ok || exit 54
flock -u 9 || exit 26
exec 9>&-
"$PY" -B "$A/parallel_runner.py" "$CFG" >> "$J/job_N2_06.log" 2>&1
exit "$?"
