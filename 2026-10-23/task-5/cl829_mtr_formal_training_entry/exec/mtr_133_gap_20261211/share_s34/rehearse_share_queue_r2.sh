set -u
# r2 of rehearse_share_queue_r1.sh (f5d5d09c): cases Q2, Q4 and Q13 on 139 now have the read-back file; without it 139 rightly waits for it.
# CPU rehearsal of share_queue_r1.sh and claim_r1.sh with stand-ins (no card, no model, no NAS). usage: bash rehearse_share_queue_r1.sh PKG OUT
# Q1 both hosts together: waits; 133 goes at "PART_END B done" before its run returned; own order; every shared row once over both hosts
# Q2 next segment starts while the last one is being checked       Q3 a failed check stops before the next segment
# Q4 low card: needs two good readings, then goes                  Q5 133 DenseTNT: nothing claimed or started meanwhile
# Q6 the answer of a claim is lost: same row again, none skipped   Q7 139: no curve before the read-back, 08 N2 before it yes
# Q8 file error: tried again; five times: stop                     Q9 writing holds the card up: 133 claims no more
# Q10 zero check not equal: stop                                   Q11 restart goes on with the claimed row
# Q12 certificate part ended otherwise: waits for SHARE_GO         Q13 HOLD_SHARE pauses
P=$1; O=$2; mkdir "$O" || exit 3; ok=1
cat > "$O/stubs.sh" <<'ST'
B=$SQ_BASE
say1() { echo "$(date +%s.%N | cut -c1-14) $*" >> "$B/CALLS"; }
gpu_free() { x=$(head -n 1 "$B/FREE" 2>/dev/null); sed -i 1d "$B/FREE" 2>/dev/null; echo "${x:-20000}"; }
dense_alive() { [ "$DC" = 1 ] && [ -e "$B/DENSE" ]; }
run_zero() { say1 "zero $1 $2"; echo "ZERO_N2_COMPLETE {\"all_windows_bitwise_equal\": $(cat "$B/EQ"), \"controls_failed_as_required\": true, \"mode\": \"real\", \"windows\": 32}"; [ "$2" = zero_reg.py ] && echo ZERO_REG_CODE x; return 0; }
work() { # seed set seg, check log, verified file
  say1 "seg $1 $2 $3"; m=$(head -n 1 "$B/PLAN" 2>/dev/null); sed -i 1d "$B/PLAN"
  case "$m" in FILE) echo "NOISE_FILE_ERROR x"; echo "NOISE_SEGMENT_EXIT $3 rc 5 now"; return;; esac
  sleep 0.3; w=0.1; [ "$m" = SLOW ] && w=30
  echo "NOISE_END {\"loop_seconds\": 100.0, \"rows_per_s\": 5.0, \"write_drain_s\": 0.2, \"write_wait_s\": $w}"; echo "NOISE_SEGMENT_EXIT $3 rc 0 now"; mkdir -p "$(dirname "$4")" "$(dirname "$5")"
  if [ "$m" = BADCHECK ]; then echo "SEG_VERIFY_FAILED n1 shard digest differs" > "$4"; else ( sleep "$(cat "$B/CHECK_S")"; echo v > "$5"; echo "SEG_VERIFIED" > "$4"; say1 "checked $1 $2 $3" ) & fi
  echo "VERIFY_SUBMITTED $3 pid 1"; }
run_local() { g=$(cat "$3"); work "$1" "$2" "$g" "$PWD/$2/$g.finish.log" "$PWD/$2/$g/SEG_VERIFIED.json"; }
run_share() { work "$1" "$2" "$3" "$5/finish.log" "$4/$3/SEG_VERIFIED.json"; }
claim() { r1=$(bash "$SQ_CLAIM_DIR/claim_r1.sh" "$1" $HOST "$2" $TABLE_SHA); m=$(head -n 1 "$B/LOSE" 2>/dev/null); sed -i 1d "$B/LOSE" 2>/dev/null; [ "$m" = y ] && return 0; echo "$r1"; }
ST
tab() { mkdir -p "$1"; cp "$P/claim_r1.sh" "$1/"; if [ $# -gt 1 ]; then head -n "$2" "$P/SHARE_TABLE.txt" | tail -n "$3" > "$1/SHARE_TABLE.txt"; else cp "$P/SHARE_TABLE.txt" "$1/"; fi; }
mk() { # case host
  C=$O/$1; mkdir -p "$C/pkg" "$C/r8/trig" "$C/r8/gate_a" "$C/r8/production/certificate" "$C/nas"; cp "$P/share_queue_r1.sh" "$C/pkg/"; : > "$C/CALLS"; echo true > "$C/EQ"; echo 0.1 > "$C/CHECK_S"; echo "PART_X_START" > "$C/r8/trig/s08.log"
  for s in 06 07 08; do d=$C/thsxw_mtr_womd${s}_$2_curves_20261212; mkdir -p "$d/tools"; for f in reg_0p1m reg_n2_0p01m; do printf 'seg_a\n' > "$d/tools/ALLOT_$f.txt"; done; echo '{}' > "$d/REF_READY.json"; done; }
go() { # host, claim folder
  SQ_BASE=$C SQ_NAS=$C/nas SQ_R8=$C/r8 SQ_CLAIM_DIR=$2 SQ_TABLE_SHA=$(sha256sum < "$2/SHARE_TABLE.txt" | cut -d' ' -f1) SQ_STUBS=$O/stubs.sh SQ_POLL=0.2 SQ_RETRY=0.3 SQ_GAP=0.1 SQ_LIMIT_S=${LIM:-90} SQ_VERIFY_S=20 SQ_EVERY=0 \
    bash "$C/pkg/share_queue_r1.sh" "$1" >> "$C/q.log" 2>&1; }
segs() { grep ' seg ' "$C/CALLS" | cut -d' ' -f3- | tr '\n' ';'; }; n() { grep -c "$1" "$C/q.log"; }
say() { if [ "$2" = 1 ]; then echo "QCASE $1 PASS"; else echo "QCASE $1 FAIL $(segs | cut -c1-400)"; ok=0; cut -c1-220 "$C/q.log" | tail -n 12; fi; }
OWN="06 reg_0p1m seg_a;08 reg_0p1m seg_a;07 reg_0p1m seg_a;07 reg_n2_0p01m seg_a;06 reg_n2_0p01m seg_a;"
tab "$O/t1"; mk Q1a 139; A=$C; mk Q1b 133; B=$C; echo ok > "$A/r8/production/certificate/READBACK.json"
C=$A; go 139 "$O/t1" & C=$B; go 133 "$O/t1" & sleep 2; e=0; [ ! -s "$A/CALLS" ] && [ ! -s "$B/CALLS" ] && e=1
echo "PART_END B done 5" >> "$B/r8/trig/s08.log"; sleep 2; grep -q ' seg 06 reg_0p1m seg_a' "$B/CALLS" && [ ! -s "$A/CALLS" ] || e=0; echo "PART_END A done 9" >> "$A/r8/trig/s08.log"; wait
C=$A; a=$(segs); C=$B; b=$(segs); u=$(cat "$A/CALLS" "$B/CALLS" | grep ' seg ' | cut -d' ' -f3- | grep -v seg_a); r=0
[ $e = 1 ] && [ "${a#"$OWN"}" != "$a" ] && [ "${b#"$OWN"}" != "$b" ] && [ "$(echo "$u" | sort)" = "$(sort "$O/t1/SHARE_TABLE.txt")" ] && [ "$(ls "$O/t1/claims" | wc -l)" = 80 ] && [ "$(grep -h 'SQ_DONE' "$A/q.log" "$B/q.log" | wc -l)" = 2 ] \
  && [ "$(find "$B/nas" -name SEG_VERIFIED.json | wc -l)" = "$(ls "$B/pkg/state" | grep -c '^claim_')" ] && r=1
echo "Q1 shared rows on 139: $(ls "$A/pkg/state" | grep -c '^claim_'), on 133: $(ls "$B/pkg/state" | grep -c '^claim_')"; say Q1 $r
tab "$O/t2" 1 1; mk Q2 139; echo ok > "$C/r8/production/certificate/READBACK.json"; echo 1.5 > "$C/CHECK_S"; echo "PART_END A done 9" >> "$C/r8/trig/s08.log"; go 139 "$O/t2"; r=0; [ "$(grep -n ' seg 08 reg_0p1m' "$C/CALLS" | cut -d: -f1)" -lt "$(grep -n ' checked 06 reg_0p1m' "$C/CALLS" | cut -d: -f1)" ] && [ "$(n SQ_DONE)" = 1 ] && r=1; say Q2 $r
tab "$O/t3" 1 1; mk Q3 139; echo BADCHECK > "$C/PLAN"; echo "PART_END A done 9" >> "$C/r8/trig/s08.log"; go 139 "$O/t3"; r=0; [ "$(segs)" = "06 reg_0p1m seg_a;" ] && [ "$(n 'SQ_STOP the check of 06__reg_0p1m__seg_a failed: SEG_VERIFY_FAILED')" = 1 ] && r=1; say Q3 $r
tab "$O/t4" 1 1; mk Q4 139; echo ok > "$C/r8/production/certificate/READBACK.json"; printf '9000\n9000\n9000\n20000\n9000\n9000\n20000\n20000\n' > "$C/FREE"; echo "PART_END A done 9" >> "$C/r8/trig/s08.log"; go 139 "$O/t4"; r=0; [ "$(n 'SQ_WAIT card free_mib')" = 3 ] && [ "$(n SQ_DONE)" = 1 ] && r=1; say Q4 $r
tab "$O/t5" 1 1; mk Q5 133; echo "PART_END B done 9" >> "$C/r8/trig/s08.log"; for s in 06 07 08; do : > "$C/thsxw_mtr_womd${s}_133_curves_20261212/tools/ALLOT_reg_0p1m.txt"; : > "$C/thsxw_mtr_womd${s}_133_curves_20261212/tools/ALLOT_reg_n2_0p01m.txt"; done
: > "$C/DENSE"; go 133 "$O/t5" & sleep 3; e=0; [ ! -s "$C/CALLS" ] && [ ! -e "$O/t5/claims" ] && [ "$(n 'dense yes')" -ge 1 ] && e=1; mv "$C/DENSE" "$C/DENSE_OVER"; wait; r=0; [ $e = 1 ] && [ "$(n SQ_DONE)" = 1 ] && [ "$(segs)" = "08 reg_n2_0p01m seg_0000_0750;" ] && r=1; say Q5 $r
tab "$O/t6" 3 3; mk Q6 139; echo "PART_END A done 9" >> "$C/r8/trig/s08.log"; echo ok > "$C/r8/production/certificate/READBACK.json"; printf 'y\ny\nn\ny\n' > "$C/LOSE"; go 139 "$O/t6"; r=0
[ "$(segs)" = "${OWN}08 reg_n2_0p01m seg_0000_0750;08 reg_n2_0p01m seg_0750_1500;08 reg_n2_0p01m seg_1500_2250;" ] && [ "$(ls "$O/t6/claims" | wc -l)" = 3 ] && [ "$(n SQ_CLAIM_AGAIN)" = 3 ] && r=1; say Q6 $r
tab "$O/t7" 9 2; mk Q7 139; echo "PART_END A done 9" >> "$C/r8/trig/s08.log"; go 139 "$O/t7" & sleep 8; e=0; [ "$(segs)" = "${OWN}08 reg_n2_0p01m seg_3000_3750;" ] && [ "$(n 'SQ_WAIT the read-back')" -ge 1 ] && e=1; echo ok > "$C/r8/production/certificate/READBACK.json"; wait
r=0; [ $e = 1 ] && [ "$(segs)" = "${OWN}08 reg_n2_0p01m seg_3000_3750;07 amp1_0p3m seg_0000_0750;" ] && grep -q 'zero 07 zero_n2_s07_133.py' "$C/CALLS" && r=1; say Q7 $r
tab "$O/t8" 1 1; mk Q8a 133; echo "PART_END B done 9" >> "$C/r8/trig/s08.log"; printf 'x\nx\nx\nx\nx\nFILE\nFILE\n' > "$C/PLAN"; go 133 "$O/t8"; r=0; [ "$(n SQ_FILE_ERROR)" = 2 ] && [ "$(n SQ_DONE)" = 1 ] && r=1; say Q8a $r
tab "$O/t8b" 1 1; mk Q8b 133; echo "PART_END B done 9" >> "$C/r8/trig/s08.log"; printf 'x\nx\nx\nx\nx\nFILE\nFILE\nFILE\nFILE\nFILE\nFILE\n' > "$C/PLAN"; go 133 "$O/t8b"; r=0; [ "$(n SQ_FILE_ERROR)" = 5 ] && [ "$(n 'SQ_STOP .*5 file errors')" = 1 ] && r=1; say Q8b $r
tab "$O/t9" 3 3; mk Q9 133; echo "PART_END B done 9" >> "$C/r8/trig/s08.log"; printf 'x\nx\nx\nx\nx\nSLOW\n' > "$C/PLAN"; go 133 "$O/t9"; r=0; [ "$(n SQ_NAS_SLOW)" = 1 ] && [ "$(ls "$O/t9/claims" | wc -l)" = 1 ] && [ "$(n SQ_DONE)" = 1 ] && r=1; say Q9 $r
tab "$O/t10" 1 1; mk Q10 139; echo false > "$C/EQ"; echo "PART_END A done 9" >> "$C/r8/trig/s08.log"; go 139 "$O/t10"; r=0; [ -z "$(segs)" ] && [ "$(n 'SQ_STOP seed 06: zero check zero_reg_01 lacks')" = 1 ] && r=1; say Q10 $r
tab "$O/t11" 3 3; mk Q11 133; echo "PART_END B done 9" >> "$C/r8/trig/s08.log"; printf 'x\nx\nx\nx\nx\nFILE\nFILE\nFILE\nFILE\nFILE\n' > "$C/PLAN"; go 133 "$O/t11"; : > "$C/CALLS"; go 133 "$O/t11"; r=0
[ "$(segs)" = "08 reg_n2_0p01m seg_0000_0750;08 reg_n2_0p01m seg_0750_1500;08 reg_n2_0p01m seg_1500_2250;" ] && [ "$(ls "$O/t11/claims" | wc -l)" = 3 ] && [ "$(n SQ_DONE)" = 1 ] && r=1; say Q11 $r
tab "$O/t12" 1 1; mk Q12 133; echo "now TRIG_S08_RUN_RETURNED 4" >> "$C/r8/trig/s08.log"; go 133 "$O/t12" & sleep 2; e=0; [ ! -s "$C/CALLS" ] && [ "$(n SQ_REPORT)" = 1 ] && e=1; echo "checked" > "$C/pkg/SHARE_GO"; wait; r=0; [ $e = 1 ] && [ "$(n SQ_DONE)" = 1 ] && r=1; say Q12 $r
tab "$O/t13" 1 1; mk Q13 139; echo ok > "$C/r8/production/certificate/READBACK.json"; : > "$C/pkg/HOLD_SHARE"; echo "PART_END A done 9" >> "$C/r8/trig/s08.log"; go 139 "$O/t13" & sleep 2; e=0; [ ! -s "$C/CALLS" ] && [ "$(n SQ_HOLD)" -ge 1 ] && e=1; mv "$C/pkg/HOLD_SHARE" "$C/pkg/HOLD_SHARE.over"; wait; r=0; [ $e = 1 ] && [ "$(n SQ_DONE)" = 1 ] && r=1; say Q13 $r
[ $ok = 1 ] && echo SHARE_QUEUE_REHEARSAL_ALL_PASS || echo SHARE_QUEUE_REHEARSAL_FAIL
