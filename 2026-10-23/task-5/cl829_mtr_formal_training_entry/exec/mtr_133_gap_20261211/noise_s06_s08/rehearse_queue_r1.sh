set -u
# CPU rehearsal of noise_queue_r1.sh with stand-ins (no card, no model, no NAS). usage: bash rehearse_queue_r1.sh QUEUE OUT
# Q1 139 plain: driver ends once on a low card, is called again -> both seeds done    Q2 seed-08 run ended 1 -> no zero, no driver
# Q3 zero check not equal -> no driver    Q4 133: DenseTNT seen by the driver -> wait until it is gone, then finish
# Q5 139: part A stopped by the space gate (run returned 4) -> keeps waiting, goes on after the continuation's "A done"
# Q6 seed-08 references refused -> stops after seed 06    Q7 a segment exits 3 -> stop, no second call
Q=$1; O=$2; mkdir "$O" || exit 3; ok=1
cat > "$O/stubs.sh" <<'ST'
gpu_free() { echo 20000; }
dense_alive() { [ -e "$NQ_BASE/DENSE" ]; }
get_ref() { r=$(cat "$NQ_BASE/REFRC"); [ "$r" = 0 ] && echo '{}' > REF_READY.json; return "$r"; }
run_zero() { echo z$1 >> "$NQ_BASE/CALLS"; echo "ZERO_N2_COMPLETE {\"all_windows_bitwise_equal\": $(cat "$NQ_BASE/EQ"), \"controls_failed_as_required\": true, \"mode\": \"real\", \"windows\": 32}"; }
run_driver() { echo d$1 >> "$NQ_BASE/CALLS"; m=$(head -n 1 "$NQ_BASE/PLAN$1" 2>/dev/null); sed -i 1d "$NQ_BASE/PLAN$1" 2>/dev/null
  case "$m" in LOW) echo "NOISE_DRIVER_GPU_LOW free_mib 1 next x"; return;; DENSE) echo seen > noise/DENSE08_SEEN; echo "NOISE_DRIVER_DENSE_SEEN pids 1 next x"; return;;
    RC3) echo "NOISE_SEGMENT_EXIT seg_a rc 3 now"; return;; esac
  for g in $(cat tools/ALLOT.txt); do echo "NOISE_SEGMENT_EXIT $g rc 0 now"; mkdir -p noise/$g; echo v > noise/$g/SEG_VERIFIED.json; done; }
ST
mk() { C=$O/$1; mkdir -p "$C/r8/trig" "$C/r8/gate_a"; : > "$C/CALLS"; echo true > "$C/EQ"; echo 0 > "$C/REFRC"; echo "$3" > "$C/r8/trig/s08.log"
  for s in 06 08; do d=$C/thsxw_mtr_womd${s}_$2_noise_20261212; mkdir -p "$d/tools" "$d/noise"; printf 'seg_a\nseg_b\n' > "$d/tools/ALLOT.txt"; : > "$C/PLAN$s"; done; echo '{}' > "$C/thsxw_mtr_womd06_$2_noise_20261212/REF_READY.json"; }
go() { NQ_R8=$C/r8 NQ_BASE=$C NQ_NAS= NQ_STUBS=$O/stubs.sh NQ_POLL=1 NQ_RETRY=1 NQ_LIMIT_S=${2:-40} NQ_VERIFY_S=5 bash "$Q" "$1" > "$C/q.log" 2>&1; }
calls() { tr '\n' ' ' < "$C/CALLS"; }
say() { if [ "$2" = 1 ]; then echo "CASE $1 PASS calls: $(calls)"; else echo "CASE $1 FAIL calls: $(calls)"; ok=0; cut -c1-200 "$C/q.log" | tail -n 12; fi; }
mk Q1 139 "PART_END A done 2700"; echo LOW > "$C/PLAN06"; go 139; r=0; [ "$(calls)" = "z06 d06 d06 z08 d08 " ] && grep -q 'NQ_DONE both' "$C/q.log" && r=1; say Q1 $r
mk Q2 139 "now TRIG_S08_RUN_RETURNED 1"; go 139; r=0; [ "$(calls)" = "" ] && grep -q 'NQ_STOP seed 08 ended otherwise' "$C/q.log" && r=1; say Q2 $r
mk Q3 139 "PART_END A done 2700"; echo false > "$C/EQ"; go 139; r=0; [ "$(calls)" = "z06 " ] && grep -q 'NQ_STOP seed 06: zero check lacks' "$C/q.log" && r=1; say Q3 $r
mk Q4 133 "now TRIG_S08_RUN_RETURNED 0"; echo DENSE > "$C/PLAN06"; ( sleep 1; while ! grep -q DENSE_SEEN "$C/q.log" 2>/dev/null; do sleep 0.2; done; : > "$C/DENSE.x" ) & go 133; wait
r=0; [ "$(calls)" = "z06 d06 d06 z08 d08 " ] && ls "$C/thsxw_mtr_womd06_133_noise_20261212/noise/" | grep -q 'DENSE08_SEEN.over_' && grep -q 'NQ_DONE both' "$C/q.log" && r=1; say Q4 $r
mk Q5 139 "PART_END A stopped 5"; echo "now TRIG_S08_RUN_RETURNED 4" >> "$C/r8/trig/s08.log"; go 139 & sleep 4; e1=0; [ "$(calls)" = "" ] && e1=1; echo "PART_END A done 2700" > "$C/r8/gate_a/continue.log"; wait
r=0; [ $e1 = 1 ] && [ "$(calls)" = "z06 d06 z08 d08 " ] && r=1; say Q5 $r
mk Q6 133 "now TRIG_S08_RUN_RETURNED 0"; echo 3 > "$C/REFRC"; go 133; r=0; [ "$(calls)" = "z06 d06 " ] && grep -q 'references refused' "$C/q.log" && r=1; say Q6 $r
mk Q7 139 "PART_END A done 2700"; echo RC3 > "$C/PLAN06"; go 139; r=0; [ "$(calls)" = "z06 d06 " ] && grep -q 'NQ_STOP seed 06: NOISE_SEGMENT_EXIT' "$C/q.log" && r=1; say Q7 $r
[ $ok = 1 ] && echo REHEARSAL_ALL_PASS || echo REHEARSAL_FAIL
