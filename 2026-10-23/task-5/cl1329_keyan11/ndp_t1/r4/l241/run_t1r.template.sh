# NDPNet T1 241 whole-chain rehearsal (research 11, 2026-12-23; dispatch DISPATCH_NDP_T1_PREP_20261223.md fac015c0
# section 3: one core and about 11 GiB approved, may run while S5 runs).  Two throwaway roots, never the real attempt:
#   r01  the p01 package and the T1 kit, real label-free inputs, synthetic truth (the S5 background recipe);
#   r02  the same without the projection addendum, to show the joint projection reports its own failure.
# Order: host check (disk, memory; stop if short) -> the three root names tested absent (r01, r02, the real root) ->
# directories -> unpack and digest checks -> one idle core not S5's (0, 1, 3) -> sessions with labelled fake
# receipts -> two refusal starts (real attempt number, real root) must exit 2 and write nothing -> dry runs of r01
# and r02 -> r01 then r02 started through t1/t1_outer.py in one detached chain -> readback after 90 s.
# Deletes nothing, stops nothing, touches no S5 file or process.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
P01=4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952
KIT=__KIT__
P01_TGZ=__P01_TGZ__
KIT_TGZ=__KIT_TGZ__
A1=NDPNet-T1-REHEARSAL-r01
A2=NDPNet-T1-REHEARSAL-r02
R1=/home/thsxw/cl1330_ndp_t1_$A1
R2=/home/thsxw/cl1330_ndp_t1_$A2
RF=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
S5=/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01
ADD=tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
echo "STEP host $(date '+%F %T %z')"
echo "LOAD $(cat /proc/loadavg)"
free -g | head -2
AV=$(df -Pk /home | awk 'NR==2{print $4}')
MA=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
echo "HOME_AVAIL_KIB $AV MEM_AVAIL_KIB $MA"
if [ "$AV" -lt 20971520 ]; then echo "STOP disk"; exit 4; fi
if [ "$MA" -lt 25165824 ]; then echo "STOP memory"; exit 4; fi
echo "STEP names"
for D in "$R1" "$R2" "$RF"; do if [ -e "$D" ]; then echo "EXISTS $D"; else echo "ABSENT $D"; fi; done
if [ -e "$R1" ] || [ -e "$R2" ] || [ -e "$RF" ]; then echo "STOP a root name exists"; exit 3; fi
echo "S5_CHILDREN $(pgrep -f "$S5/code/entry5.py" | wc -l)"
echo "STEP dirs"
for R in "$R1" "$R2"; do
  mkdir -m 700 "$R" || { echo "STOP mkdir $R"; exit 3; }
  mkdir -m 700 "$R/admin" "$R/journal" "$R/launch" || { echo "STOP mkdir $R subdirs"; exit 3; }
done
echo "STEP unpack"
B64P='__B64_P01__'
B64K='__B64_KIT__'
for R in "$R1" "$R2"; do
  printf '%s' "$B64P" | base64 -d > "$R/launch/p01.tgz"
  printf '%s' "$B64K" | base64 -d > "$R/launch/t1.tgz"
  G1=$(sha256sum "$R/launch/p01.tgz" | awk '{print $1}')
  G2=$(sha256sum "$R/launch/t1.tgz" | awk '{print $1}')
  echo "TGZ $R $G1 $G2"
  if [ "$G1" != "$P01_TGZ" ] || [ "$G2" != "$KIT_TGZ" ]; then echo "STOP tgz digest"; exit 5; fi
done
tar -xzf "$R1/launch/p01.tgz" -C "$R1" --no-same-owner --no-same-permissions
tar -xzf "$R2/launch/p01.tgz" -C "$R2" --no-same-owner --no-same-permissions --exclude="code/$ADD"
for R in "$R1" "$R2"; do
  tar -xzf "$R/launch/t1.tgz" -C "$R" --no-same-owner --no-same-permissions
  F1=$(sha256sum "$R/code/FILES.json" | awk '{print $1}')
  F2=$(sha256sum "$R/t1/FILES.json" | awk '{print $1}')
  echo "FILES_JSON $R $F1 $F2 code_files=$(find "$R/code" -type f | wc -l) t1_files=$(find "$R/t1" -type f | wc -l)"
  if [ "$F1" != "$P01" ] || [ "$F2" != "$KIT" ]; then echo "STOP package or kit digest"; exit 5; fi
done
if [ ! -f "$R1/code/$ADD" ] || [ -e "$R2/code/$ADD" ]; then echo "STOP addendum presence"; exit 5; fi
echo "ADDENDUM r01 present, r02 absent"
echo "STEP cpu"
SA="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
sleep 5
SB="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
IDLE="$(paste -d' ' <(echo "$SA") <(echo "$SB") | awk '{d=$6-$3; i=$5-$2; if (d>0) printf "%s %.3f\n", substr($1,4), i/d}')"
echo "$IDLE" | awk '{printf "IDLE %s %s\n", $1, $2}'
CPU="$(echo "$IDLE" | awk '{ if ($1!="0" && $1!="1" && $1!="3" && $2 >= 0.80) print }' | sort -k2,2nr -k1,1n | head -1 | awk '{print $1}')"
if [ -z "$CPU" ]; then echo "STOP no idle core"; exit 6; fi
echo "CPU $CPU"
echo "STEP sessions"
fake() { printf '%s' "NDPNet-T1-REHEARSAL-FAKE-NOT-A-RECEIPT:$1" | sha256sum | awk '{print $1}'; }
END=$(( $(date +%s%N) + 172800000000000 ))
session() {
  printf '{"absent": %s, "attempt": "%s", "cpu": %d, "end_ns": %s, "external": {"clearance": "%s", "fixed_decision_sha256": "%s", "inventory_review_sha256": "%s", "positive_control": "%s", "source": "%s"}, "fake": ["clearance", "closed", "fixed_decision_sha256", "inventory_review_sha256", "positive_control", "release", "restricted", "source"], "kit_sha256": "%s", "mode": "rehearsal", "numeric_inventory_sha256": null, "package_sha256": "%s", "projection": {"closed": "%s", "restricted": "%s"}, "release_sha256": "%s", "root": "%s", "threads": 1, "worker_bytes": 21474836480}\n' \
    "$3" "$1" "$CPU" "$END" "$(fake clearance)" "$(fake fixed_decision_sha256)" "$(fake inventory_review_sha256)" \
    "$(fake positive_control)" "$(fake source)" "$KIT" "$P01" "$(fake closed)" "$(fake restricted)" "$(fake release)" "$2"
}
session "$A1" "$R1" '[]' > "$R1/launch/session.json"
session "$A2" "$R2" "[\"$ADD\"]" > "$R2/launch/session.json"
session "NDPNet-CL1330-T1-a01" "$R1" '[]' > "$R1/launch/refuse_attempt.json"
session "$A1" "$RF" '[]' > "$R1/launch/refuse_root.json"
H1=$(sha256sum "$R1/launch/session.json" | awk '{print $1}')
H2=$(sha256sum "$R2/launch/session.json" | awk '{print $1}')
echo "SESSION r01 $H1"
cat "$R1/launch/session.json"
echo "SESSION r02 $H2"
echo "STEP refusals"
cd "$R1" || exit 5
for F in refuse_attempt refuse_root; do
  H=$(sha256sum "$R1/launch/$F.json" | awk '{print $1}')
  nice -n 19 ionice -c3 $ENVV "$PY" -I -B "$R1/t1/t1_run.py" "$R1/launch/$F.json" "$H" > "$R1/launch/$F.out" 2>&1 < /dev/null
  echo "REFUSAL $F rc=$? $(tail -c 300 "$R1/launch/$F.out")"
done
echo "AFTER_REFUSALS real_root=$( [ -e "$RF" ] && echo EXISTS || echo ABSENT ) r01_journal=$(ls -A "$R1/journal" | wc -l) r01_admin=$(ls -A "$R1/admin" | wc -l)"
echo "STEP dry $(date '+%F %T')"
OK=1
for X in "$R1:$H1" "$R2:$H2"; do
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
echo "STEP launch $(date '+%F %T') $(date +%s%N)"
printf '%s\n' "\"$PY\" -I -B \"$R1/t1/t1_outer.py\" \"$R1\" \"$R1/launch/session.json\" $H1" \
  "\"$PY\" -I -B \"$R2/t1/t1_outer.py\" \"$R2\" \"$R2/launch/session.json\" $H2" > "$R1/launch/chain.sh"
cat "$R1/launch/chain.sh"
cd "$R1" || exit 5
nohup setsid nice -n 19 ionice -c3 $ENVV bash "$R1/launch/chain.sh" > "$R1/launch/chain.txt" 2>&1 < /dev/null &
sleep 90
echo "STEP readback $(date '+%F %T')"
ps -eo pid,ppid,psr,ni,etime,rss,args | grep -F "cl1330_ndp_t1_" | grep -v grep
for p in $(pgrep -f "$R1/t1/t1_run.py"); do
  echo "CHILD $p allowed=$(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status) threads=$(ls /proc/$p/task | wc -l)"
done
head -n 5 "$R1/admin/log.jsonl" 2>&1
echo "JOURNAL $(ls -A "$R1/journal" | tr '\n' ' ')"
if [ -s "$R1/admin/exit.json" ]; then echo "EXITED"; cat "$R1/admin/exit.json"; tail -c 3000 "$R1/admin/child.txt"; else echo "RUNNING r01"; fi
free -g | head -2
date '+DATE %F %T %z'
