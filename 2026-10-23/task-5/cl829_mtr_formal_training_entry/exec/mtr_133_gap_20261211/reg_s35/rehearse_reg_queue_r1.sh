set -u
# CPU rehearsal of reg_queue_r1.sh with stand-ins (no card, no model, no NAS). usage: bash rehearse_reg_queue_r1.sh QUEUE OUT
# K1 139: waits while the old queue waits; goes after its NOISE_DRIVER_HOLD end; order; curve queue released at the end only
# K2 old queue ended for another reason -> no call until REG_GO       K3 zero check not equal -> no driver, not released
# K4 driver exit rc 3 -> stop, no further call, not released          K5 133: DenseTNT seen -> waits, calls again
# K6 HOLD_REG -> pauses, goes on when gone                            K7 133: low space once -> tried again
# K8 133 without curve segments and without 08 at 0.01 m -> that item is skipped, curve queue not released
# K9 zero log without the registered-construction line -> stop
Q=$1; O=$2; mkdir "$O" || exit 3; ok=1; END="now NQ_STOP seed 06: NOISE_DRIVER_HOLD next seg_a now: report"; ALL="z06 d06.1 z08 d08.1 z07 d07.1 d07.n d06.n d08.n "
cat > "$O/stubs.sh" <<'ST'
gpu_free() { echo 20000; }
dense_alive() { [ -e "$RQ_BASE/DENSE" ] && [ ! -e "$RQ_BASE/DENSE_OVER" ]; }
run_zero() { printf 'z%s ' "$1" >> "$RQ_BASE/CALLS"; echo "ZERO_N2_COMPLETE {\"all_windows_bitwise_equal\": $(cat "$RQ_BASE/EQ"), \"controls_failed_as_required\": true, \"mode\": \"real\", \"windows\": 32}"; [ -e "$RQ_BASE/OLDZERO" ] || echo ZERO_REG_CODE x; }
run_driver() { case "$2" in reg_0p1m) k=1;; *) k=n;; esac; printf 'd%s.%s ' "$1" "$k" >> "$RQ_BASE/CALLS"; m=$(head -n 1 "$RQ_BASE/PLAN" 2>/dev/null); sed -i 1d "$RQ_BASE/PLAN"
  case "$m" in SPACE) echo "NOISE_DRIVER_SPACE_LOW next x"; return;; DENSE) : > "$RQ_BASE/DENSE"; echo "NOISE_DRIVER_DENSE_SEEN pids 1 next x"; return;;
    BAD) echo "NOISE_REFUSED n2 input of window w is not the registered displacement"; echo "NOISE_SEGMENT_EXIT seg_a rc 3 now"; return;; esac
  for g in $(cat "tools/ALLOT_$2.txt"); do echo "NOISE_SEGMENT_EXIT $g rc 0 now"; mkdir -p $2/$g; echo v > $2/$g/SEG_VERIFIED.json; done; }
ST
mk() { C=$O/$1; mkdir -p "$C/cpkg"; : > "$C/CALLS"; : > "$C/PLAN"; echo true > "$C/EQ"; echo "now NQ_WAIT seed 08 (running)" > "$C/nq.log"; [ -n "$3" ] && echo "$3" >> "$C/nq.log"
  for s in 06 07 08; do d=$C/thsxw_mtr_womd${s}_$2_curves_20261212; mkdir -p "$d/tools"; for f in ALLOT ALLOT_reg_0p1m ALLOT_reg_n2_0p01m; do printf 'seg_a\nseg_b\n' > "$d/tools/$f.txt"; done; echo '{}' > "$d/REF_READY.json"; done; }
go() { RQ_BASE=$C RQ_NAS= RQ_NQLOG=$C/nq.log RQ_CPKG=$C/cpkg RQ_STUBS=$O/stubs.sh RQ_POLL=1 RQ_RETRY=1 RQ_SPACE_S=1 RQ_LIMIT_S=40 RQ_VERIFY_S=5 bash "${Q2:-$Q}" "$1" > "$C/q.log" 2>&1; }
calls() { cat "$C/CALLS"; }; rel() { [ -s "$C/cpkg/NOISE_0P1M_DONE" ]; }
say() { if [ "$2" = 1 ]; then echo "KCASE $1 PASS calls: $(calls)"; else echo "KCASE $1 FAIL calls: $(calls)"; ok=0; cut -c1-200 "$C/q.log" | tail -n 12; fi; }
mk K1 139 ""; go 139 & sleep 3; e=0; [ -z "$(calls)" ] && grep -q 'RQ_WAIT the old queue' "$C/q.log" && ! rel && e=1; echo "$END" >> "$C/nq.log"; wait; r=0; [ $e = 1 ] && [ "$(calls)" = "$ALL" ] && rel && grep -q 'RQ_DONE all six' "$C/q.log" && r=1; say K1 $r
mk K2 139 "now NQ_STOP seed 08 ended otherwise: x: report, no noise"; mkdir "$C/pkg"; cp "$Q" "$C/pkg/q.sh"; Q2=$C/pkg/q.sh go 139 & sleep 3; e=0; [ -z "$(calls)" ] && [ "$(grep -c RQ_REPORT "$C/q.log")" = 1 ] && e=1; echo "checked by hand" > "$C/pkg/REG_GO"; wait; r=0; [ $e = 1 ] && [ "$(calls)" = "$ALL" ] && r=1; say K2 $r
mk K3 139 "$END"; echo false > "$C/EQ"; go 139; r=0; [ "$(calls)" = "z06 " ] && ! rel && grep -q 'RQ_STOP seed 06: zero check lacks' "$C/q.log" && r=1; say K3 $r
mk K4 139 "$END"; echo BAD > "$C/PLAN"; go 139; r=0; [ "$(calls)" = "z06 d06.1 " ] && ! rel && grep -q 'RQ_STOP seed 06 reg_0p1m: NOISE_SEGMENT_EXIT seg_a rc 3' "$C/q.log" && r=1; say K4 $r
mk K5 133 "$END"; echo DENSE > "$C/PLAN"; ( while [ ! -e "$C/DENSE" ]; do sleep 0.2; done; sleep 2; cp "$C/CALLS" "$C/CALLS_DURING"; : > "$C/DENSE_OVER" ) & go 133; wait
r=0; [ "$(cat "$C/CALLS_DURING")" = "z06 d06.1 " ] && [ "$(calls)" = "z06 d06.1 ${ALL#z06 }" ] && r=1; say K5 $r
mk K6 139 "$END"; : > "$C/HOLD_REG"; go 139 & sleep 3; e=0; [ -z "$(calls)" ] && grep -q RQ_HOLD "$C/q.log" && e=1; mv "$C/HOLD_REG" "$C/HOLD_REG.released"; wait; r=0; [ $e = 1 ] && [ "$(calls)" = "$ALL" ] && r=1; say K6 $r
mk K7 133 "$END"; echo SPACE > "$C/PLAN"; go 133; r=0; [ "$(calls)" = "z06 d06.1 ${ALL#z06 }" ] && grep -q RQ_SPACE_LOW "$C/q.log" && r=1; say K7 $r
mk K8 133 "$END"; for s in 06 07 08; do : > "$C/thsxw_mtr_womd${s}_133_curves_20261212/tools/ALLOT.txt"; done; : > "$C/thsxw_mtr_womd08_133_curves_20261212/tools/ALLOT_reg_n2_0p01m.txt"; go 133
r=0; [ "$(calls)" = "${ALL% d08.n } " ] && ! rel && grep -q RQ_NO_CURVES "$C/q.log" && grep -q 'RQ_DONE all six' "$C/q.log" && r=1; say K8 $r
mk K9 139 "$END"; : > "$C/OLDZERO"; go 139; r=0; [ "$(calls)" = "z06 " ] && ! rel && grep -q 'RQ_STOP seed 06: zero check lacks' "$C/q.log" && r=1; say K9 $r
[ $ok = 1 ] && echo REG_QUEUE_REHEARSAL_ALL_PASS || echo REG_QUEUE_REHEARSAL_FAIL
