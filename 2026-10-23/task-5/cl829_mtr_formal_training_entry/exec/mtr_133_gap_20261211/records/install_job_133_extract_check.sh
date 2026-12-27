D=/var/tmp/thsxw_mtr_womd07_133_20261211
cd "$D"
echo "JOB_START $(date -Iseconds)"
B="$D/trig/rehearsal_t1"; mkdir -p "$B"
echo 'run_launcher() { echo "LAUNCHER_STUB_RAN $(date -Iseconds)" >> launcher_runs.txt; echo "stub launcher"; }' > "$B/stubs.sh"
mk() { mkdir -p "$B/$1/d/noise" "$B/$1/d/locks" "$B/$1/m" "$B/$1/q/w0000-0100" "$B/$1/q/w0100-0200"
  echo "S06_MIDDLE_DONE stand-in" > "$B/$1/m/run.log"; echo '{}' > "$B/$1/q/MIDDLE_VERIFIED.json"
  echo '{}' > "$B/$1/q/w0000-0100/ARCHIVE_VERIFIED.json"; echo '{}' > "$B/$1/q/w0100-0200/ARCHIVE_VERIFIED.json"; }
go() { c=$1; env TRIG_D="$B/$c/d" TRIG_M="$B/$c/m" TRIG_Q="$B/$c/q" TRIG_STUBS="$B/stubs.sh" TRIG_INTERVAL=1 TRIG_LIMIT_S=4 \
  TRIG_S06_PAT='[r]ehearsal_s06mid' TRIG_DENSE_PAT='[r]ehearsal_dnsx' bash trig/trig133_noise_r1.sh >> "$B/$c/trig.log" 2>&1; }
mk A; go A; go A
mk B; ( exec -a rehearsal_s06mid sleep 8 ) & go B
mk C; rm -f "$B/C/q/MIDDLE_VERIFIED.json"; go C
mk C2; rm -f "$B/C2/q/w0100-0200/ARCHIVE_VERIFIED.json"; go C2
mk C3; : > "$B/C3/m/run.log"; go C3
mk C4; touch "$B/C4/q/w0200-0300.inprogress"; go C4
mk D; mkdir "$B/D/d/locks/noise_start"; go D
mk E; ( exec -a rehearsal_dnsx sleep 8 ) & go E
mk F; mkdir "$B/F/d/locks/certB_start"; go F
mk G; touch "$B/G/d/noise/DENSE08_SEEN"; go G
mk H; touch "$B/H/d/noise/HOLD_NEW_SEGMENTS"; go H
sleep 9
ok=1
check() { c=$1; want_runs=$2; want_lock=$3; key=$4
  runs=$(cat "$B/$c/d/launcher_runs.txt" 2>/dev/null | wc -l); lock=0; [ -d "$B/$c/d/locks/noise_start" ] && lock=1
  k=0; grep -q "$key" "$B/$c/trig.log" && k=1
  if [ "$runs" = "$want_runs" ] && [ "$lock" = "$want_lock" ] && [ "$k" = 1 ]; then r=PASS; else r=FAIL; ok=0; fi
  echo "CASE $c $r launcher_runs $runs (want $want_runs) lock $lock (want $want_lock) key '$key' found $k"; }
check A 1 1 "TRIG1_NOT_FIRED lock exists"
[ "$(grep -c TRIG1_FIRED "$B/A/trig.log")" = 1 ] || ok=0; echo "CASE A fired_lines $(grep -c TRIG1_FIRED "$B/A/trig.log")"
check B 0 0 "TRIG1_GAVE_UP"
check C 0 0 "TRIG1_GAVE_UP"
check C2 0 0 "TRIG1_GAVE_UP"
check C3 0 0 "TRIG1_GAVE_UP"
check C4 0 0 "TRIG1_GAVE_UP"
check D 0 1 "TRIG1_NOT_FIRED lock exists"
check E 0 0 "TRIG1_NOT_FIRED a DenseTNT ledger process is alive"
check F 0 0 "TRIG1_NOT_FIRED step 3 has begun"
check G 0 0 "TRIG1_NOT_FIRED DenseTNT seen marker"
check H 0 0 "TRIG1_NOT_FIRED hold file"
grep -h "TRIG1_GAVE_UP" "$B"/C*/trig.log | cut -c1-200
[ "$ok" = 1 ] || { echo "REHEARSAL_FAIL: no tmux started $(date -Iseconds)"; exit 0; }
echo "REHEARSAL_PASS $(date -Iseconds)"
tmux new-session -d -s cl1017_t133 -n trig1 "bash $D/trig/trig133_noise_r1.sh 2>&1 | tee -a $D/trig/noise.log"
sleep 3
tmux ls; tail -n 3 trig/noise.log | cut -c1-250
echo "JOB_DONE $(date -Iseconds)"
