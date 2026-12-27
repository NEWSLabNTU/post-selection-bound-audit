# NDPNet T1 241 short-step whole chains (research 11, 2026-12-23; supplement SUPP01_NDP_T1_RUNTIME_20261223.md b26f3df4
# section 2 item 3; owner 12-23: "改完再起两份短步数的整链。首读没有批。").  Two throwaway roots, fake attempt numbers,
# never the real attempt, synthetic truth (the S5 background recipe) on the real label-free inputs, the formal entry r5
# and the real launcher t1/t1_outer.py:
#   r03  p01 package and T1 kit 03, addendum present, policy budgets 1 2 3, timing 200 steps per learned policy;
#   r04  the same without the projection addendum (the joint projection must report its own failure), no timing.
# Order: host check (disk; memory decides parallel or one after the other; stop if short) -> the three root names tested
# absent (r03, r04, the real root) -> directories -> unpack and digest checks -> BLAS thread probe -> 16 (or 8) idle cores,
# none of S5's 0, 1, 3 -> sessions with labelled fake receipts -> two refusal starts (real attempt number, real root)
# must exit 2 and write nothing -> dry runs of r03 and r04 -> start (parallel: each root its own detached t1_outer;
# otherwise one detached chain r03 then r04) -> readback after 120 s.
# Deletes nothing, stops nothing, touches no S5 file or process and no earlier rehearsal root.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
P01=4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952
KIT=__KIT__
P01_TGZ=__P01_TGZ__
KIT_TGZ=__KIT_TGZ__
PROBE_SHA=__PROBE_SHA__
A3=NDPNet-T1-REHEARSAL-r03
A4=NDPNet-T1-REHEARSAL-r04
R3=/home/thsxw/cl1330_ndp_t1_$A3
R4=/home/thsxw/cl1330_ndp_t1_$A4
RF=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
S5=/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01
ADD=tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md
WB=34359738368
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
echo "STEP host $(date '+%F %T %z')"
echo "LOAD $(cat /proc/loadavg)"
free -g | head -2
AV=$(df -Pk /home | awk 'NR==2{print $4}')
MA=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
echo "HOME_AVAIL_KIB $AV MEM_AVAIL_KIB $MA"
if [ "$AV" -lt 20971520 ]; then echo "STOP disk"; exit 4; fi
if [ "$MA" -ge 75497472 ]; then MODE=parallel; elif [ "$MA" -ge 41943040 ]; then MODE=serial; else echo "STOP memory"; exit 4; fi
echo "MODE_BY_MEMORY $MODE"
echo "STEP names"
for D in "$R3" "$R4" "$RF"; do if [ -e "$D" ]; then echo "EXISTS $D"; else echo "ABSENT $D"; fi; done
if [ -e "$R3" ] || [ -e "$R4" ] || [ -e "$RF" ]; then echo "STOP a root name exists"; exit 3; fi
echo "S5_CHILDREN $(pgrep -f "$S5/code/entry5.py" | wc -l)"
echo "STEP dirs"
for R in "$R3" "$R4"; do
  mkdir -m 700 "$R" || { echo "STOP mkdir $R"; exit 3; }
  mkdir -m 700 "$R/admin" "$R/journal" "$R/launch" || { echo "STOP mkdir $R subdirs"; exit 3; }
done
echo "STEP unpack"
B64P='__B64_P01__'
B64K='__B64_KIT__'
B64Q='__B64_PROBE__'
for R in "$R3" "$R4"; do
  printf '%s' "$B64P" | base64 -d > "$R/launch/p01.tgz"
  printf '%s' "$B64K" | base64 -d > "$R/launch/t1.tgz"
  G1=$(sha256sum "$R/launch/p01.tgz" | awk '{print $1}')
  G2=$(sha256sum "$R/launch/t1.tgz" | awk '{print $1}')
  echo "TGZ $R $G1 $G2"
  if [ "$G1" != "$P01_TGZ" ] || [ "$G2" != "$KIT_TGZ" ]; then echo "STOP tgz digest"; exit 5; fi
done
printf '%s' "$B64Q" | base64 -d > "$R3/launch/probe_blas_01.py"
G3=$(sha256sum "$R3/launch/probe_blas_01.py" | awk '{print $1}')
if [ "$G3" != "$PROBE_SHA" ]; then echo "STOP probe digest"; exit 5; fi
tar -xzf "$R3/launch/p01.tgz" -C "$R3" --no-same-owner --no-same-permissions
tar -xzf "$R4/launch/p01.tgz" -C "$R4" --no-same-owner --no-same-permissions --exclude="code/$ADD"
for R in "$R3" "$R4"; do
  tar -xzf "$R/launch/t1.tgz" -C "$R" --no-same-owner --no-same-permissions
  F1=$(sha256sum "$R/code/FILES.json" | awk '{print $1}')
  F2=$(sha256sum "$R/t1/FILES.json" | awk '{print $1}')
  echo "FILES_JSON $R $F1 $F2 code_files=$(find "$R/code" -type f | wc -l) t1_files=$(find "$R/t1" -type f | wc -l)"
  if [ "$F1" != "$P01" ] || [ "$F2" != "$KIT" ]; then echo "STOP package or kit digest"; exit 5; fi
done
if [ ! -f "$R3/code/$ADD" ] || [ -e "$R4/code/$ADD" ]; then echo "STOP addendum presence"; exit 5; fi
echo "ADDENDUM r03 present, r04 absent"
echo "STEP probe"
cd "$R3/launch" || exit 5
nice -n 19 $ENVV "$PY" -I -B "$R3/launch/probe_blas_01.py" > "$R3/launch/probe_blas.txt" 2>&1 < /dev/null
echo "PROBE rc=$? $(tail -c 2500 "$R3/launch/probe_blas.txt")"
echo "STEP cpu"
SA="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
sleep 5
SB="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
IDLE="$(paste -d' ' <(echo "$SA") <(echo "$SB") | awk '{d=$6-$3; i=$5-$2; if (d>0) printf "%s %.3f\n", substr($1,4), i/d}')"
echo "$IDLE" | awk '{printf "IDLE %s %s\n", $1, $2}'
FREE="$(echo "$IDLE" | awk '{ if ($1!="0" && $1!="1" && $1!="3" && $2 >= 0.80) print }' | sort -k2,2nr -k1,1n | awk '{print $1}')"
NFREE=$(echo "$FREE" | grep -c .)
echo "IDLE_CORES $NFREE"
if [ "$NFREE" -lt 8 ]; then echo "STOP fewer than 8 idle cores"; exit 6; fi
if [ "$NFREE" -lt 16 ]; then MODE=serial; fi
listof() { echo "$1" | sort -n | paste -sd, | sed 's/,/, /g; s/^/[/; s/$/]/'; }
C3="$(listof "$(echo "$FREE" | head -8)")"
if [ "$MODE" = parallel ]; then C4="$(listof "$(echo "$FREE" | sed -n 9,16p)")"; else C4="$C3"; fi
echo "MODE $MODE CPUS r03 $C3 r04 $C4"
echo "STEP sessions"
fake() { printf '%s' "NDPNet-T1-REHEARSAL-FAKE-NOT-A-RECEIPT:$1" | sha256sum | awk '{print $1}'; }
END=$(( $(date +%s%N) + 172800000000000 ))
session() {
  printf '{"absent": %s, "attempt": "%s", "cpus": %s, "end_ns": %s, "external": {"clearance": "%s", "fixed_decision_sha256": "%s", "inventory_review_sha256": "%s", "positive_control": "%s", "source": "%s"}, "fake": ["clearance", "closed", "fixed_decision_sha256", "inventory_review_sha256", "positive_control", "release", "restricted", "source"], "kit_sha256": "%s", "mode": "rehearsal", "numeric_inventory_sha256": null, "package_sha256": "%s", "policy_steps": [1, 2, 3], "policy_threads": 8, "projection": {"closed": "%s", "restricted": "%s"}, "release_sha256": "%s", "root": "%s", "timing_steps": %d, "worker_bytes": %s}\n' \
    "$3" "$1" "$4" "$END" "$(fake clearance)" "$(fake fixed_decision_sha256)" "$(fake inventory_review_sha256)" \
    "$(fake positive_control)" "$(fake source)" "$KIT" "$P01" "$(fake closed)" "$(fake restricted)" "$(fake release)" "$2" "$5" "$WB"
}
session "$A3" "$R3" '[]' "$C3" 200 > "$R3/launch/session.json"
session "$A4" "$R4" "[\"$ADD\"]" "$C4" 0 > "$R4/launch/session.json"
session "NDPNet-CL1330-T1-a01" "$R3" '[]' "$C3" 200 > "$R3/launch/refuse_attempt.json"
session "$A3" "$RF" '[]' "$C3" 200 > "$R3/launch/refuse_root.json"
H3=$(sha256sum "$R3/launch/session.json" | awk '{print $1}')
H4=$(sha256sum "$R4/launch/session.json" | awk '{print $1}')
echo "SESSION r03 $H3"
cat "$R3/launch/session.json"
echo "SESSION r04 $H4"
cat "$R4/launch/session.json"
echo "STEP refusals"
cd "$R3" || exit 5
for F in refuse_attempt refuse_root; do
  H=$(sha256sum "$R3/launch/$F.json" | awk '{print $1}')
  nice -n 19 ionice -c3 $ENVV "$PY" -I -B "$R3/t1/t1_run.py" "$R3/launch/$F.json" "$H" > "$R3/launch/$F.out" 2>&1 < /dev/null
  echo "REFUSAL $F rc=$? $(tail -c 300 "$R3/launch/$F.out")"
done
echo "AFTER_REFUSALS real_root=$( [ -e "$RF" ] && echo EXISTS || echo ABSENT ) r03_journal=$(ls -A "$R3/journal" | wc -l) r03_admin=$(ls -A "$R3/admin" | wc -l)"
echo "STEP dry $(date '+%F %T')"
OK=1
for X in "$R3:$H3" "$R4:$H4"; do
  R=${X%%:*}; H=${X##*:}
  cd "$R" || exit 5
  nice -n 19 ionice -c3 $ENVV "$PY" -I -B "$R/t1/t1_run.py" "$R/launch/session.json" "$H" --dry > "$R/launch/dry.txt" 2> "$R/launch/dry.err" < /dev/null
  echo "DRY $R rc=$?"
  cat "$R/launch/dry.txt"
  tail -c 3000 "$R/launch/dry.err"
  grep -qF '"dry": "ok"' "$R/launch/dry.txt" || OK=0
  echo "AFTER_DRY journal=$(ls -A "$R/journal" | wc -l) admin=$(ls -A "$R/admin" | wc -l) restricted=$( [ -e "$R/restricted" ] && echo EXISTS || echo ABSENT )"
done
if [ $OK -ne 1 ]; then echo "STOP dry"; exit 8; fi
echo "DRY_OK"
echo "STEP launch $MODE $(date '+%F %T') $(date +%s%N)"
L3="\"$PY\" -I -B \"$R3/t1/t1_outer.py\" \"$R3\" \"$R3/launch/session.json\" $H3"
L4="\"$PY\" -I -B \"$R4/t1/t1_outer.py\" \"$R4\" \"$R4/launch/session.json\" $H4"
if [ "$MODE" = parallel ]; then
  printf '%s\n' "$L3" > "$R3/launch/chain.sh"
  printf '%s\n' "$L4" > "$R4/launch/chain.sh"
  cd "$R3" || exit 5
  nohup setsid nice -n 19 ionice -c3 $ENVV bash "$R3/launch/chain.sh" > "$R3/launch/chain.txt" 2>&1 < /dev/null &
  cd "$R4" || exit 5
  nohup setsid nice -n 19 ionice -c3 $ENVV bash "$R4/launch/chain.sh" > "$R4/launch/chain.txt" 2>&1 < /dev/null &
else
  printf '%s\n' "$L3" "$L4" > "$R3/launch/chain.sh"
  cd "$R3" || exit 5
  nohup setsid nice -n 19 ionice -c3 $ENVV bash "$R3/launch/chain.sh" > "$R3/launch/chain.txt" 2>&1 < /dev/null &
fi
cat "$R3/launch/chain.sh"
sleep 120
echo "STEP readback $(date '+%F %T')"
ps -eo pid,ppid,psr,ni,etime,rss,args | grep -F "cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r0" | grep -v grep
for R in "$R3" "$R4"; do
  for p in $(pgrep -f "$R/t1/t1_run.py"); do
    echo "CHILD $R $p allowed=$(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status) threads=$(ls /proc/$p/task | wc -l)"
  done
  echo "LOG $R lines=$( [ -f "$R/admin/log.jsonl" ] && wc -l < "$R/admin/log.jsonl" || echo 0 )"
  head -n 4 "$R/admin/log.jsonl" 2>&1 | cut -c1-400
  tail -n 2 "$R/admin/log.jsonl" 2>&1 | cut -c1-400
  echo "JOURNAL $R $(ls -A "$R/journal" | tr '\n' ' ')"
  if [ -s "$R/admin/exit.json" ]; then echo "EXITED $R"; cat "$R/admin/exit.json"; tail -c 3000 "$R/admin/child.txt"; else echo "NOT_EXITED $R"; fi
done
free -g | head -2
date '+DATE %F %T %z'
