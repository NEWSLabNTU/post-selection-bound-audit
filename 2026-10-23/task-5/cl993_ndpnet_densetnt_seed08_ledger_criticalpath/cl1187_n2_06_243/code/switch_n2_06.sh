# CL1187 section 4 on 243: when the zero-amplitude arm N1 of NDPNet seed 06 is complete, the card goes to the zero-amplitude arm N2 of the same seed (S0, D, R; 3,150,786 forwards, 48 shards), and afterwards back to the approved N1 job. No labels, amplitude 0. CANDIDATE.
# The programs are the approved ones of the N1 job (runner.py, check_zero.py, total_zero.py, entry r5); new are this file and config_N2_06.json. Deletes nothing; signals nothing: the N1 job is asked through its own YIELD file and finishes the shards at work.
# Usage: bash switch_n2_06.sh   in tmux cl1187_switch. May be started again after an end: what is done is skipped.
# A YIELD file that this run did not write means that somebody wants the card: nothing is started any more, the file is left alone, end 91.
# End lines: SWITCH_END rc=0 N2 of 06 complete, N1 job at work again | 25 digests | 23 waited until the cap | 52 the total of N1 is not good | 54 the N1 job ended otherwise | 60 the two windows of the start check are not good, N1 at work again | 61 the N1 job did not start again | 91 YIELD | anything else: the code of the N2 job, N1 at work again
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
n1_again() {  # the approved script of CL1185, byte for byte
  stranger && end 91 "YIELD of somebody else, the N1 job is not started again; $1"; bash "$W/again243_n1_02.sh" > "$W/again_$SID.txt" 2>&1; local r=$?; log "N1_AGAIN rc=$r $(tail -1 "$W/again_$SID.txt" | cut -c1-200)"; [ "$r" = 0 ] && n1_ok || end 61 "the N1 job did not start again; $1"
}
start_check() {  # two windows of seed 06 on the card, whole path: forwards, keys, identity, values, controls, readings
  local t=$W/start_$SID a=0 rc; mkdir "$t"; while :; do a=$((a + 1))
    local i=0; until [ "$(free_card)" -ge "$NEED" ]; do stranger && return 91; [ $((i % 30)) = 0 ] && log "WAIT_CARD free $(free_card) MiB"; i=$((i + 1)); [ "$(date +%s)" -ge "$CAP" ] && return 23; sleep "$PAUSE"; done
    CUDA_VISIBLE_DEVICES=$GPU timeout --signal=TERM 3600 "$PY" -B "$J/code/n0_ledger_r5.py" --model ndpnet --seed $SEED --checkpoint "$(sed -n "/\"$SEED\": {/,/}/s/.*\"weight\": \"\(.*\)\",/\1/p" "$CFG")" --inputs "$(sed -n 's/^ "inputs": "\(.*\)",$/\1/p' "$CFG")" --device cuda:0 --output "$t/two_a$a" --arms N2:0 --keep-tail --windows "$J/lists/card_two.txt" > "$t/two_a$a.log" 2>&1; rc=$?
    [ "$rc" = 0 ] && break; log "START_FORWARD a$a rc=$rc $(tail -1 "$t/two_a$a.log" | cut -c1-200)"; [ "$a" -ge 3 ] && return 60; sleep "$PAUSE"; done
  CUDA_VISIBLE_DEVICES= "$PY" -B "$J/code/check_zero.py" "$CFG" $SEED "$J/lists/card_two.txt" "$t/two_a$a" "$t/two.json" "$t/two.npz" > "$t/two.txt" 2>&1; rc=$?; log "START_READING rc=$rc $(tail -1 "$t/two.txt" | cut -c1-900)"; [ "$rc" = 0 ] || return 60
  [ "$(grep -cE '^  "(over_1e3_rows|over_1e3_rows_first30|top_differs_rows|failing_windows)": 0,$' "$t/two.json")" = 4 ] || return 60; echo "$t" > "$W/START_OK"
}
log "SWITCH_START session $SID pid $$ config $(sha256sum < "$CFG" | cut -d' ' -f1)"; code_ok || end 25 "a file differs from the approved digests"
for v in $(sed -n '/^ "env": {/,/^ }/s/^  "\([A-Z0-9_]*\)": "\(.*\)",\{0,1\}$/\1=\2/p' "$CFG"); do export "$v"; done; export TMPDIR="$J/tmp" XDG_CACHE_HOME="$J/tmp" XDG_CONFIG_HOME="$J/tmp" MPLCONFIGDIR="$J/tmp" TORCH_HOME="$J/tmp" CUDA_CACHE_PATH="$J/tmp"
i=0; until [ -e "$J/totals/N1_$SEED.json" ]; do [ "$(date +%s)" -ge "$CAP" ] && end 23 "N1 of $SEED not complete"; [ $((i % 60)) = 0 ] && log "WAIT_N1 done $(ls "$J/done" 2>/dev/null | grep -c "N1_$SEED") of $(ls "$J/shards" | grep -c '^s[0-9]*\.txt$')"; i=$((i + 1)); sleep "$PAUSE"; done
sleep 5; good "$J/totals/N1_$SEED.json" || end 52 "the total of N1 $SEED is not good"; log "N1_COMPLETE $SEED"
if good "$J/totals/N2_$SEED.json"; then log "N2_COMPLETE before"; else
  stranger && end 91 "a YIELD file that is not mine stands there, nothing is started"
  if n1_alive; then ( set -C; echo "$OWN" > "$J/YIELD" ) 2>/dev/null || end 91 "a YIELD file that is not mine stands there, nothing is started"; log "YIELD_WRITTEN the shards at work are finished first"; i=0; while n1_alive; do [ "$(date +%s)" -ge "$CAP" ] && end 23 "the N1 job does not end"; [ $((i % 30)) = 0 ] && log "WAIT_N1_END"; i=$((i + 1)); sleep "$PAUSE"; done; fi
  case "$(n1_rc)" in 91|0) log "N1_STANDS rc=$(n1_rc)" ;; *) end 54 "the N1 job ended otherwise [$(n1_rc)]" ;; esac
  stranger && end 91 "somebody else wants the card, nothing is started"; [ -e "$J/YIELD" ] && mv -n "$J/YIELD" "$J/YIELD_ended_switch_$SID"
  r=0; [ -e "$W/START_OK" ] || { start_check; r=$?; log "START_CHECK rc=$r"; }
  [ "$r" = 91 ] && end 91 "YIELD during the start check"; [ "$r" = 23 ] && end 23 "no card memory"
  if [ "$r" != 0 ]; then n1_again "the start check gave $r"; end 60 "N2 not started, the N1 job is at work again"; fi
  "$PY" -B "$J/code/runner.py" "$CFG" >> "$J/job_N2_06.log" 2>&1; r=$?; log "N2_JOB rc=$r $(tail -1 "$J/job_N2_06.log" | cut -c1-300)"; [ "$r" = 91 ] && end 91 "YIELD, the card is free, N2 stands at $(ls "$J/done" | grep -c "N2_$SEED")"
  if [ "$r" != 0 ]; then n1_again "the N2 job ended with $r"; end "$r" "the N2 job ended with it, the N1 job is at work again"; fi
fi
n1_ok || n1_again "N2 complete"; end 0 "N2 of $SEED complete, the N1 job is at work again or complete"
