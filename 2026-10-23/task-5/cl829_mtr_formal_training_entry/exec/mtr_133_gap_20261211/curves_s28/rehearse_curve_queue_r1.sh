set -u
# CPU rehearsal of curve_queue_r1.sh with stand-ins (no card, no model, no NAS). usage: bash rehearse_curve_queue_r1.sh QUEUE OUT
# K1 139: waits for the 0.1 m queue, then for the certificate read-back, then 07 06 08 with 0.3 1.0 3.0 m each
# K2 133: 0.1 m queue stopped -> keeps waiting; goes on after a later "done"    K3 zero check not equal -> no driver
# K4 driver refuses the amplitude (rc 3) -> stop, no further call               K5 133: DenseTNT seen -> waits, calls again
# K6 HOLD_CURVES -> pauses, goes on when it is gone                            K7 low space once -> tried again
# K8 references of seed 08 refused -> stops after seed 06
Q=$1; O=$2; mkdir "$O" || exit 3; ok=1; DONE="now NQ_DONE both seeds"; ALL="z07 d07.1 d07.2 d07.3 z06 d06.1 d06.2 d06.3 z08 d08.1 d08.2 d08.3 "
cat > "$O/stubs.sh" <<'ST'
gpu_free() { echo 20000; }
dense_alive() { [ -e "$CQ_BASE/DENSE" ] && [ ! -e "$CQ_BASE/DENSE_OVER" ]; }
get_ref() { r=$(cat "$CQ_BASE/REFRC"); [ "$r" = 0 ] && echo '{}' > REF_READY.json; return "$r"; }
run_zero() { printf 'z%s ' "$1" >> "$CQ_BASE/CALLS"; echo "ZERO_N2_COMPLETE {\"all_windows_bitwise_equal\": $(cat "$CQ_BASE/EQ"), \"controls_failed_as_required\": true, \"mode\": \"real\", \"windows\": 32}"; }
run_driver() { printf 'd%s.%s ' "$1" "${2:3:1}" >> "$CQ_BASE/CALLS"; m=$(head -n 1 "$CQ_BASE/PLAN" 2>/dev/null); sed -i 1d "$CQ_BASE/PLAN"
  case "$m" in SPACE) echo "NOISE_DRIVER_SPACE_LOW next x"; return;; DENSE) : > "$CQ_BASE/DENSE"; echo "NOISE_DRIVER_DENSE_SEEN pids 1 next x"; return;;
    AMP) echo "NOISE_REFUSED amplitude '0.5' with index 1 is not a registered curve amplitude"; echo "NOISE_SEGMENT_EXIT seg_a rc 3 now"; return;; esac
  for g in $(cat tools/ALLOT.txt); do echo "NOISE_SEGMENT_EXIT $g rc 0 now"; mkdir -p $2/$g; echo v > $2/$g/SEG_VERIFIED.json; done; }
ST
mk() { C=$O/$1; mkdir -p "$C/r8/production/certificate"; : > "$C/CALLS"; : > "$C/PLAN"; echo true > "$C/EQ"; echo 0 > "$C/REFRC"; echo "now NQ_WAIT" > "$C/nq.log"; [ -n "$3" ] && echo "$3" >> "$C/nq.log"; echo r > "$C/r8/production/certificate/READBACK.json"
  for s in 06 07 08; do d=$C/thsxw_mtr_womd${s}_$2_curves_20261212; mkdir -p "$d/tools"; printf 'seg_a\nseg_b\n' > "$d/tools/ALLOT.txt"; [ $s = 08 ] || echo '{}' > "$d/REF_READY.json"; done; }
go() { CQ_BASE=$C CQ_R8=$C/r8 CQ_NAS= CQ_NQLOG=$C/nq.log CQ_STUBS=$O/stubs.sh CQ_POLL=1 CQ_RETRY=1 CQ_SPACE_S=1 CQ_LIMIT_S=40 CQ_VERIFY_S=5 bash "$Q" "$1" > "$C/q.log" 2>&1; }
calls() { cat "$C/CALLS"; }
say() { if [ "$2" = 1 ]; then echo "KCASE $1 PASS calls: $(calls)"; else echo "KCASE $1 FAIL calls: $(calls)"; ok=0; cut -c1-200 "$C/q.log" | tail -n 12; fi; }
mk K1 139 ""; mv "$C/r8/production/certificate/READBACK.json" "$C/rb"; go 139 & sleep 3; e=0; [ -z "$(calls)" ] && grep -q 'CQ_WAIT the 0.1 m noise' "$C/q.log" && e=1; echo "$DONE" >> "$C/nq.log"; sleep 3
[ -z "$(calls)" ] && ! grep -q CQ_TURN "$C/q.log" && e=${e}1; mv "$C/rb" "$C/r8/production/certificate/READBACK.json"; wait; r=0; [ "$e" = 11 ] && [ "$(calls)" = "$ALL" ] && grep -q 'CQ_DONE all three' "$C/q.log" && r=1; say K1 $r
mk K2 133 "now NQ_STOP seed 06: x: report"; go 133 & sleep 3; e=0; [ -z "$(calls)" ] && e=1; echo "$DONE" >> "$C/nq.log"; wait; r=0; [ $e = 1 ] && [ "$(calls)" = "$ALL" ] && r=1; say K2 $r
mk K3 139 "$DONE"; echo false > "$C/EQ"; go 139; r=0; [ "$(calls)" = "z07 " ] && grep -q 'CQ_STOP seed 07: zero check lacks' "$C/q.log" && r=1; say K3 $r
mk K4 139 "$DONE"; echo AMP > "$C/PLAN"; go 139; r=0; [ "$(calls)" = "z07 d07.1 " ] && grep -q 'CQ_STOP seed 07 amp1_0p3m: NOISE_SEGMENT_EXIT seg_a rc 3' "$C/q.log" && r=1; say K4 $r
mk K5 133 "$DONE"; echo DENSE > "$C/PLAN"; ( while [ ! -e "$C/DENSE" ]; do sleep 0.2; done; sleep 2; cp "$C/CALLS" "$C/CALLS_DURING"; : > "$C/DENSE_OVER" ) & go 133; wait
r=0; [ "$(cat "$C/CALLS_DURING")" = "z07 d07.1 " ] && [ "$(calls)" = "z07 d07.1 ${ALL#z07 }" ] && r=1; say K5 $r
mk K6 139 "$DONE"; : > "$C/HOLD_CURVES"; go 139 & sleep 3; e=0; [ -z "$(calls)" ] && grep -q CQ_HOLD "$C/q.log" && e=1; mv "$C/HOLD_CURVES" "$C/HOLD_CURVES.over"; wait; r=0; [ $e = 1 ] && [ "$(calls)" = "$ALL" ] && r=1; say K6 $r
mk K7 133 "$DONE"; echo SPACE > "$C/PLAN"; go 133; r=0; [ "$(calls)" = "z07 d07.1 ${ALL#z07 }" ] && grep -q CQ_SPACE_LOW "$C/q.log" && r=1; say K7 $r
mk K8 139 "$DONE"; echo 3 > "$C/REFRC"; go 139; r=0; [ "$(calls)" = "z07 d07.1 d07.2 d07.3 z06 d06.1 d06.2 d06.3 " ] && grep -q 'references refused' "$C/q.log" && r=1; say K8 $r
[ $ok = 1 ] && echo QUEUE_REHEARSAL_ALL_PASS || echo QUEUE_REHEARSAL_FAIL
