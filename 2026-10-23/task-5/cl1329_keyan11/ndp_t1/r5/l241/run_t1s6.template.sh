# NDPNet T1 241 whole chain with the early seal (research 11, 2026-12-24; SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md
# 43ab8a21 section 2; "首读没有批").  One throwaway root, fake attempt r06 (r05 stopped 01:02 before its session: no idle core; its root holds only the unpacked package), never the real attempt, synthetic truth (the
# S5 background recipe) on the real label-free inputs, T1 entry r6 (entry36 with seal36), kit 04, the real launcher
# t1/t1_outer.py; as r03: addendum present, policy budgets 1 2 3, timing 200 steps per learned policy, worker bytes
# 32 GiB.
# Order: host check (disk; memory at least 40 GiB) -> root names (r06 and the real root absent; r03 present, for the
# later byte comparison) -> S5 lanes and MTR processes (pid, core, allowed; tee, shells and tmux not counted)
# -> 8 cores: idle at least 0.80 over 5 s, never S5's 0 1 3, never a core an MTR process is on now; cores outside
# every MTR process's allowed set first; fewer than 8: stop before anything is written -> directories -> unpack and
# digest checks -> session with labelled fake receipts -> two refusal starts (real attempt
# number, real root) must exit 2 and write nothing -> dry run -> S5 lane CPU over 20 s (before) -> start one detached
# t1_outer -> after 120 s readback and S5 lane CPU over 20 s (after); if the lane mean is below 0.70 of the before mean,
# once more after 60 s; if still below, this chain's own shell and worker get TERM (as t1r_stop_03.sh, 12-23: matched
# by user, program and own root path; sent with ssh_log.py --allow-term-own, the only signal form being TERM to "$p";
# SUPP03 section 2: "S5 若明显变慢，先停你自己这一份再报") and the script says so.
# Deletes nothing, touches no S5 or MTR file or process and no earlier rehearsal root.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
P01=4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952
KIT=__KIT__
P01_TGZ=__P01_TGZ__
KIT_TGZ=__KIT_TGZ__
A5=NDPNet-T1-REHEARSAL-r06
R5=/home/thsxw/cl1330_ndp_t1_$A5
R3=/home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r03
RF=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
S5=/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01
ADD=tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md
WB=34359738368
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
HZ=$(getconf CLK_TCK)
s5snap() { for p in $(pgrep -f "$S5/code/entry5.py"); do echo "$p $(awk '{print $14+$15, $39}' /proc/$p/stat 2>/dev/null)"; done; }
lanecpu() {   # $1 tag, $2 seconds: CPU share of each S5 lane (a process on core 0, 1 or 3) and their mean
  local A B
  A="$(s5snap | sort)"; sleep "$2"; B="$(s5snap | sort)"
  join <(echo "$A") <(echo "$B") | awk -v hz="$HZ" -v s="$2" -v tag="$1" '($5==0||$5==1||$5==3) && NF==5 {f=($4-$2)/hz/s; printf "LANECPU %s pid=%s core=%s share=%.3f\n", tag, $1, $5, f; t+=f; n++} END {printf "LANEMEAN %s n=%d mean=%.3f\n", tag, n, (n ? t/n : 0)}'
}
cpulist() { echo "$1" | tr ',' '\n' | awk -F- 'NF==2{for(i=$1;i<=$2;i++)print i} NF==1&&$1!=""{print $1}'; }
echo "STEP host $(date '+%F %T %z')"
echo "LOAD $(cat /proc/loadavg)"
free -g | head -2
AV=$(df -Pk /home | awk 'NR==2{print $4}')
MA=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
echo "HOME_AVAIL_KIB $AV MEM_AVAIL_KIB $MA"
if [ "$AV" -lt 20971520 ]; then echo "STOP disk"; exit 4; fi
if [ "$MA" -lt 41943040 ]; then echo "STOP memory"; exit 4; fi
echo "STEP names"
for D in "$R5" "$RF"; do if [ -e "$D" ]; then echo "EXISTS $D"; else echo "ABSENT $D"; fi; done
if [ -e "$R5" ] || [ -e "$RF" ]; then echo "STOP a root name exists"; exit 3; fi
if [ ! -d "$R3/restricted" ]; then echo "STOP r03 output absent"; exit 3; fi
echo "R03 present"
echo "STEP others"
for p in $(pgrep -f "$S5/code/entry5.py"); do echo "S5 pid=$p core=$(awk '{print $39}' /proc/$p/stat) allowed=$(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status)"; done
MTRP=""
for p in $(pgrep -f 'mtr_womd|receive241|cl1341|cl829_mtr'); do
  c=$(cat /proc/$p/comm 2>/dev/null)
  case "$c" in tmux*|bash|sh|sleep|tee|"") continue;; esac
  MTRP="$MTRP $p"
  echo "MTR pid=$p comm=$c core=$(awk '{print $39}' /proc/$p/stat) allowed=$(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status) args=$(tr '\0' ' ' < /proc/$p/cmdline | cut -c1-160)"
done
MTRNOW="$(for p in $MTRP; do awk '{print $39}' /proc/$p/stat 2>/dev/null; done | sort -nu | paste -sd' ')"
MTRALLOW="$(for p in $MTRP; do cpulist "$(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status 2>/dev/null)"; done | sort -nu | paste -sd' ')"
echo "MTR_NOW [$MTRNOW] MTR_ALLOWED [$MTRALLOW]"
ps -eo pid,user,psr,ni,pcpu,etime,comm --sort=-pcpu | head -12
echo "STEP cpu"
SA="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
sleep 5
SB="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
IDLE="$(paste -d' ' <(echo "$SA") <(echo "$SB") | awk '{d=$6-$3; i=$5-$2; if (d>0) printf "%s %.3f\n", substr($1,4), i/d}')"
echo "$IDLE" | awk '{printf "IDLE %s %s\n", $1, $2}'
FREE="$(echo "$IDLE" | awk -v now=" $MTRNOW " -v allow=" $MTRALLOW " '{ if ($1!="0" && $1!="1" && $1!="3" && $2 >= 0.80 && index(now, " "$1" ")==0) print (index(allow, " "$1" ") ? 1 : 0), $2, $1 }' | sort -k1,1n -k2,2nr -k3,3n | awk '{print $3}')"
NFREE=$(echo "$FREE" | grep -c .)
echo "IDLE_CORES_USABLE $NFREE ORDER $(echo "$FREE" | paste -sd' ')"
if [ "$NFREE" -lt 8 ]; then echo "STOP fewer than 8 usable idle cores"; exit 6; fi
C5="$(echo "$FREE" | head -8 | sort -n | paste -sd, | sed 's/,/, /g; s/^/[/; s/$/]/')"
echo "CPUS r06 $C5"
echo "STEP dirs"
mkdir -m 700 "$R5" || { echo "STOP mkdir $R5"; exit 3; }
mkdir -m 700 "$R5/admin" "$R5/journal" "$R5/launch" || { echo "STOP mkdir subdirs"; exit 3; }
echo "STEP unpack"
printf '%s' '__B64_P01__' | base64 -d > "$R5/launch/p01.tgz"
printf '%s' '__B64_KIT__' | base64 -d > "$R5/launch/t1.tgz"
G1=$(sha256sum "$R5/launch/p01.tgz" | awk '{print $1}')
G2=$(sha256sum "$R5/launch/t1.tgz" | awk '{print $1}')
echo "TGZ $G1 $G2"
if [ "$G1" != "$P01_TGZ" ] || [ "$G2" != "$KIT_TGZ" ]; then echo "STOP tgz digest"; exit 5; fi
tar -xzf "$R5/launch/p01.tgz" -C "$R5" --no-same-owner --no-same-permissions
tar -xzf "$R5/launch/t1.tgz" -C "$R5" --no-same-owner --no-same-permissions
F1=$(sha256sum "$R5/code/FILES.json" | awk '{print $1}')
F2=$(sha256sum "$R5/t1/FILES.json" | awk '{print $1}')
echo "FILES_JSON $F1 $F2 code_files=$(find "$R5/code" -type f | wc -l) t1_files=$(find "$R5/t1" -type f | wc -l)"
if [ "$F1" != "$P01" ] || [ "$F2" != "$KIT" ]; then echo "STOP package or kit digest"; exit 5; fi
if [ ! -f "$R5/code/$ADD" ]; then echo "STOP addendum absent"; exit 5; fi
echo "ADDENDUM present"
echo "STEP session"
fake() { printf '%s' "NDPNet-T1-REHEARSAL-FAKE-NOT-A-RECEIPT:$1" | sha256sum | awk '{print $1}'; }
END=$(( $(date +%s%N) + 172800000000000 ))
session() {
  printf '{"absent": [], "attempt": "%s", "cpus": %s, "end_ns": %s, "external": {"clearance": "%s", "fixed_decision_sha256": "%s", "inventory_review_sha256": "%s", "positive_control": "%s", "source": "%s"}, "fake": ["clearance", "closed", "fixed_decision_sha256", "inventory_review_sha256", "positive_control", "release", "restricted", "source"], "kit_sha256": "%s", "mode": "rehearsal", "numeric_inventory_sha256": null, "package_sha256": "%s", "policy_steps": [1, 2, 3], "policy_threads": 8, "projection": {"closed": "%s", "restricted": "%s"}, "release_sha256": "%s", "root": "%s", "timing_steps": 200, "worker_bytes": %s}\n' \
    "$1" "$C5" "$END" "$(fake clearance)" "$(fake fixed_decision_sha256)" "$(fake inventory_review_sha256)" \
    "$(fake positive_control)" "$(fake source)" "$KIT" "$P01" "$(fake closed)" "$(fake restricted)" "$(fake release)" "$2" "$WB"
}
session "$A5" "$R5" > "$R5/launch/session.json"
session "NDPNet-CL1330-T1-a01" "$R5" > "$R5/launch/refuse_attempt.json"
session "$A5" "$RF" > "$R5/launch/refuse_root.json"
H5=$(sha256sum "$R5/launch/session.json" | awk '{print $1}')
echo "SESSION r06 $H5"
cat "$R5/launch/session.json"
echo "STEP refusals"
cd "$R5" || exit 5
for F in refuse_attempt refuse_root; do
  H=$(sha256sum "$R5/launch/$F.json" | awk '{print $1}')
  nice -n 19 ionice -c3 $ENVV "$PY" -I -B "$R5/t1/t1_run.py" "$R5/launch/$F.json" "$H" > "$R5/launch/$F.out" 2>&1 < /dev/null
  echo "REFUSAL $F rc=$? $(tail -c 300 "$R5/launch/$F.out")"
done
echo "AFTER_REFUSALS real_root=$( [ -e "$RF" ] && echo EXISTS || echo ABSENT ) journal=$(ls -A "$R5/journal" | wc -l) admin=$(ls -A "$R5/admin" | wc -l)"
echo "STEP dry $(date '+%F %T')"
nice -n 19 ionice -c3 $ENVV "$PY" -I -B "$R5/t1/t1_run.py" "$R5/launch/session.json" "$H5" --dry > "$R5/launch/dry.txt" 2> "$R5/launch/dry.err" < /dev/null
echo "DRY rc=$?"
cat "$R5/launch/dry.txt"
tail -c 3000 "$R5/launch/dry.err"
echo "AFTER_DRY journal=$(ls -A "$R5/journal" | wc -l) admin=$(ls -A "$R5/admin" | wc -l) restricted=$( [ -e "$R5/restricted" ] && echo EXISTS || echo ABSENT )"
grep -qF '"dry": "ok"' "$R5/launch/dry.txt" || { echo "STOP dry"; exit 8; }
echo "DRY_OK"
echo "STEP s5_before $(date '+%F %T')"
BEFORE="$(lanecpu before 20)"
echo "$BEFORE"
MB=$(echo "$BEFORE" | awk '/^LANEMEAN/{sub("mean=","",$4); print $4}')
echo "STEP launch $(date '+%F %T') $(date +%s%N)"
printf '%s\n' "\"$PY\" -I -B \"$R5/t1/t1_outer.py\" \"$R5\" \"$R5/launch/session.json\" $H5" > "$R5/launch/chain.sh"
cat "$R5/launch/chain.sh"
nohup setsid nice -n 19 ionice -c3 $ENVV bash "$R5/launch/chain.sh" > "$R5/launch/chain.txt" 2>&1 < /dev/null &
echo "LAUNCHED $!"
sleep 120
echo "STEP readback $(date '+%F %T')"
ps -eo pid,ppid,psr,ni,etime,rss,args | grep -F "$R5/" | grep -v grep
for p in $(pgrep -f "$R5/t1/t1_run.py"); do
  echo "CHILD $p allowed=$(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status) threads=$(ls /proc/$p/task | wc -l)"
done
echo "LOG lines=$( [ -f "$R5/admin/log.jsonl" ] && wc -l < "$R5/admin/log.jsonl" || echo 0 )"
head -n 4 "$R5/admin/log.jsonl" 2>&1 | cut -c1-400
tail -n 2 "$R5/admin/log.jsonl" 2>&1 | cut -c1-400
echo "JOURNAL $(ls -A "$R5/journal" | tr '\n' ' ')"
if [ -s "$R5/admin/exit.json" ]; then echo "EXITED"; cat "$R5/admin/exit.json"; tail -c 3000 "$R5/admin/child.txt"; else echo "NOT_EXITED"; fi
echo "STEP s5_after $(date '+%F %T')"
AFTER="$(lanecpu after 20)"
echo "$AFTER"
MA2=$(echo "$AFTER" | awk '/^LANEMEAN/{sub("mean=","",$4); print $4}')
SLOW=$(awk -v a="$MA2" -v b="$MB" 'BEGIN{print (b > 0 && a < 0.70 * b) ? 1 : 0}')
if [ "$SLOW" = 1 ]; then
  sleep 60
  AGAIN="$(lanecpu again 20)"
  echo "$AGAIN"
  MA3=$(echo "$AGAIN" | awk '/^LANEMEAN/{sub("mean=","",$4); print $4}')
  SLOW=$(awk -v a="$MA3" -v b="$MB" 'BEGIN{print (b > 0 && a < 0.70 * b) ? 1 : 0}')
  if [ "$SLOW" = 1 ]; then
    CH=$(ps -eo pid,user,args | awk -v a="bash $R5/launch/chain.sh" '$2=="thsxw" && $3=="bash" && index($0,a)>0 {print $1}')
    WK=$(ps -eo pid,user,args | awk -v a="$R5/t1/t1_run.py" '$2=="thsxw" && $3 ~ /python$/ && index($0,a)>0 {print $1}')
    echo "OWN chain=[$CH] worker=[$WK]"
    for p in $CH $WK; do kill -TERM "$p"; sleep 3; done
    sleep 30
    echo "S5_SLOWER_OWN_RUN_STOPPED $(date '+%F %T') before=$MB after=$MA2 again=$MA3"
    if [ -s "$R5/admin/exit.json" ]; then echo "EXIT $(cat "$R5/admin/exit.json")"; fi
    ps -eo pid,args | grep -F "$R5/" | grep -v grep
  else
    echo "S5_RECOVERED before=$MB after=$MA2 again=$MA3"
  fi
else
  echo "S5_OK before=$MB after=$MA2"
fi
free -g | head -2
date '+DATE %F %T %z'
