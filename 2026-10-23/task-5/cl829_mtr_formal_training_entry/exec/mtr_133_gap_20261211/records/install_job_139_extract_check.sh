N=/var/tmp/thsxw_mtr_womd07_139_noise_20261212
cd "$N"
echo "JOB_START $(date -Iseconds)"
B="$N/trig/rehearsal_t3"; mkdir -p "$B"
cat > "$B/stubs.sh" <<'STEOF'
run_zero() { mkdir -p zero_n2_01; echo "ZERO_N2_COMPLETE {\"all_windows_bitwise_equal\": ${ZB:-true}, \"controls_failed_as_required\": true, \"mode\": \"real\"}"; }
run_driver() { echo "DRIVER_STUB_RAN $(date -Iseconds)" >> driver_runs.txt; echo "stub driver"; }
STEOF
mk() { mkdir -p "$B/$1/n/noise" "$B/$1/n/locks" "$B/$1/r"; : > "$B/$1/r/production.log"; }
go() { env TRIG_N="$B/$1/n" TRIG_R="$B/$1/r" TRIG_MODE=rehearsal TRIG_STUBS="$B/stubs.sh" TRIG_INTERVAL=1 TRIG_LIMIT_S=4 \
  TRIG_PROD_PAT='[r]ehearsal_prod_s07' TRIG_S08_PAT='[r]ehearsal_womd08' bash trig/trig139_noise_r1.sh >> "$B/$1/trig.log" 2>&1; }
PASS="READBACK_PASS certificate 5858 3150786"
mk A; echo "$PASS" > "$B/A/r/production.log"; go A; go A
mk B; go B
mk C; echo "$PASS" > "$B/C/r/production.log"; ( exec -a rehearsal_prod_s07 sleep 8 ) & go C
mk D; echo "$PASS" > "$B/D/r/production.log"; mkdir "$B/D/n/locks/noise_start"; go D
mk E; echo "$PASS" > "$B/E/r/production.log"; ZB=false go E
mk F; echo "$PASS" > "$B/F/r/production.log"; touch "$B/F/n/noise/HOLD_NEW_SEGMENTS"; go F
mk H; echo "READBACK_FAIL certificate 5858 3150786" > "$B/H/r/production.log"; go H
mk J; echo "$PASS" > "$B/J/r/production.log"; ( exec -a rehearsal_womd08 sleep 8 ) & go J
sleep 9
ok=1
check() { c=$1; want_runs=$2; want_lock=$3; key=$4
  runs=$(cat "$B/$c/n/driver_runs.txt" 2>/dev/null | wc -l); lock=0; [ -d "$B/$c/n/locks/noise_start" ] && lock=1
  k=0; grep -q "$key" "$B/$c/trig.log" && k=1
  if [ "$runs" = "$want_runs" ] && [ "$lock" = "$want_lock" ] && [ "$k" = 1 ]; then r=PASS; else r=FAIL; ok=0; fi
  echo "CASE $c $r driver_runs $runs (want $want_runs) lock $lock (want $want_lock) key '$key' found $k"; }
check A 1 1 "TRIG3_NOT_FIRED lock exists"
grep -c TRIG3_FIRED "$B/A/trig.log" | sed 's/^/CASE A fired_lines /'
check B 0 0 "TRIG3_GAVE_UP"
check C 0 0 "TRIG3_GAVE_UP"
check D 0 1 "TRIG3_NOT_FIRED lock exists"
check E 0 1 "TRIG3_NOT_FIRED zero check did not pass"
check F 0 0 "TRIG3_NOT_FIRED hold file"
check H 0 0 "TRIG3_NOT_FIRED read-back not a pass"
check J 0 0 "TRIG3_NOT_FIRED a seed-08 process is alive"
[ "$(grep -c TRIG3_FIRED "$B/A/trig.log")" = 1 ] || ok=0
[ "$ok" = 1 ] || { echo "REHEARSAL_FAIL: nothing retired, no tmux started $(date -Iseconds)"; exit 0; }
echo "REHEARSAL_PASS $(date -Iseconds)"
if grep -q '^NOISE_DRIVER_LAUNCH' waiter.log; then
  mkdir locks 2>/dev/null; mkdir locks/noise_start && echo "retired 23:54 waiter launched the driver; recorded $(date -Iseconds)" > locks/noise_start/holder.txt
  echo "OLD_WAITER_ALREADY_LAUNCHED: lock recorded, trigger 3 not started"; exit 0
fi
touch noise/HOLD_NEW_SEGMENTS
echo "HOLD_PLACED $(date -Iseconds)"
for k in $(seq 1 60); do pgrep -u thsxw -f 'bash [w]aiter\.sh' > /dev/null || break; sleep 10; done
if pgrep -u thsxw -f 'bash [w]aiter\.sh' > /dev/null; then echo "OLD_WAITER_STILL_ALIVE after 600 s: hold left in place, trigger 3 not started $(date -Iseconds)"; exit 0; fi
tail -n 3 waiter.log
grep -q '^NOISE_DRIVER_LAUNCH' waiter.log && { echo "OLD_WAITER_LAUNCHED meanwhile: hold left in place for a ruling"; exit 0; }
mv noise/HOLD_NEW_SEGMENTS "noise/HOLD_NEW_SEGMENTS.retired_waiter_$(date +%Y%m%dT%H%M%S)"
echo "HOLD_RENAMED $(ls noise | grep HOLD)"
tmux new-session -d -s cl1017_t139 -n trig3 "bash $N/trig/trig139_noise_r1.sh 2>&1 | tee -a $N/trig/noise.log"
sleep 3
tmux ls; tail -n 3 trig/noise.log
echo "JOB_DONE $(date -Iseconds)"
