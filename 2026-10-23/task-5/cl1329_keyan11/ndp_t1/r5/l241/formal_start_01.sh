# The one start of the NDPNet T1 first read, attempt NDPNet-CL1330-T1-a01 (research 11, 2026-12-24; owner approval:
# one read, three seeds, no retry, start before 2026-12-25 12:00 Taipei; coordinator start conditions item 6: start only
# once, after the formal dry matched and only if no MTR process may run on the 8 cores; ORDER_OWNER_T1_FIRST_READ_
# APPROVAL_20261224.md).  Checks that the root is as the formal dry left it (journal and admin empty, restricted absent,
# the three launch files and both inventories unchanged, the dry line as required), that end_ns is still ahead, /home
# and memory above the thresholds, no MTR process allowed on the 8 cores; then starts t1/t1_outer.py once, detached as
# r08's supervisor did, and reads back for 120 s: processes, the child's allowed cores, log stage names, journal names.
# No retry, no second start.  Deletes nothing, signals nothing.  Prints no log field other than stage names and times.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
P01=4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952
KIT=ad788ba155265eb8c74ba2f0284a59800352fbb469db9f550aaabdaa18576af6
EXPECT=aad37f41e1d141f8017f0a7a96cea5fcfbfc17d3026cd053ba05ab384fa3f880
REL=2714a4112753e47b8cb43ab0582bbaf670ba1fb8d1e104a8903cbd6c9addfcb0
PRJ=25ddde0ac7de052a4a004077337cd9fbbb50a3da6b76d7016185798fc2f86471
HS=c811bc20eea92a494d1fcea2b05d4f08279b6933f8dc0a963646c46984548e8e
END_NS=1798171200000000000
A=NDPNet-CL1330-T1-a01
R=/home/thsxw/cl1330_ndp_t1_$A
CORES='8 11 15 16 17 18 21 22'
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
say() { echo "$(date '+%F %T') $*"; }
cpulist() { echo "$1" | tr ',' '\n' | awk -F- 'NF==2{for(i=$1;i<=$2;i++)print i} NF==1&&$1!=""{print $1}'; }
mtrcheck() {   # $1 tag: every MTR process (command line names mtr, receive241 or cl1341) and its allowed cores against the 8
  local p c al ov n=0 bad=0
  for p in $(pgrep -f -i 'mtr|receive241|cl1341'); do
    [ "$p" = "$$" ] && continue
    c=$(cat /proc/$p/comm 2>/dev/null) || continue
    case "$c" in tmux*|bash|sh|sleep|tee|ssh|sshd|"") continue;; esac
    al=$(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status 2>/dev/null)
    ov=$(cpulist "$al" | awk -v c=" $CORES " 'index(c, " "$1" ") {n++} END {print n+0}')
    n=$((n+1)); [ "$ov" -gt 0 ] && bad=$((bad+1))
    say "$1 MTRPROC pid=$p user=$(stat -c %U /proc/$p 2>/dev/null) comm=$c allowed=$al overlap=$ov args=$(tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null | cut -c1-120)"
  done
  say "$1 MTR_CHECK processes=$n overlapping=$bad"
  MTRBAD=$bad
}
stages() {   # stage names and times only
  if [ -f "$R/admin/log.jsonl" ]; then
    say "LOG lines=$(wc -l < "$R/admin/log.jsonl")"
    grep -o '"t": "[A-Za-z0-9_-]*"' "$R/admin/log.jsonl" | awk -F'"' '{print $4}' | uniq -c | awk '{printf "%s x%s ", $2, $1} END {print ""}'
  else
    say "LOG none"
  fi
  say "JOURNAL $(ls -A "$R/journal" | tr '\n' ' ')"
  for f in "$R"/journal/*.done; do [ -e "$f" ] && say "DONE $(basename "$f") $(stat -c '%y' "$f")"; done
}
say "FSTART start $A"
if [ ! -d "$R" ]; then say "STOP no formal root"; exit 3; fi
if [ -e "$R/admin/exit.json" ] || [ -e "$R/admin/child.txt" ] || [ -e "$R/launch/chain.sh" ]; then say "STOP already started"; exit 3; fi
NJ=$(ls -A "$R/journal" | wc -l); NA=$(ls -A "$R/admin" | wc -l)
if [ "$NJ" != 0 ] || [ "$NA" != 0 ] || [ -e "$R/restricted" ]; then say "STOP root not fresh journal=$NJ admin=$NA"; exit 3; fi
X1=$(sha256sum "$R/launch/RELEASE.md" | awk '{print $1}')
X2=$(sha256sum "$R/launch/S5_PROJECTION.json" | awk '{print $1}')
X3=$(sha256sum "$R/launch/session.json" | awk '{print $1}')
F1=$(sha256sum "$R/code/FILES.json" | awk '{print $1}')
F2=$(sha256sum "$R/t1/FILES.json" | awk '{print $1}')
say "DIGESTS release=$X1 projection=$X2 session=$X3 package=$F1 kit=$F2"
if [ "$X1" != "$REL" ] || [ "$X2" != "$PRJ" ] || [ "$X3" != "$HS" ] || [ "$F1" != "$P01" ] || [ "$F2" != "$KIT" ]; then say "STOP digest"; exit 3; fi
D="$R/launch/dry_formal.txt"
miss=""
for want in '"dry": "ok"' "\"attempt\": \"$A\"" '"mode": "formal"' '"cpus": [8, 11, 15, 16, 17, 18, 21, 22]' \
            "\"numeric_inventory\": \"$EXPECT\"" '"compiled": true' '"training_files": 9' '"bound_inputs": 10' \
            '"absent": []' '"outside_opened": null'; do
  [ "$(grep -cF "$want" "$D")" = 1 ] || miss="$miss|$want"
done
if [ "$(wc -l < "$D")" != 1 ] || [ -n "$miss" ]; then say "STOP formal dry line missing=[$miss]"; exit 3; fi
say "DRY_LINE ok"
NOW_NS=$(date +%s%N)
say "NOW_NS $NOW_NS END_NS $END_NS"
if [ "$NOW_NS" -ge "$END_NS" ]; then say "STOP past the latest start"; exit 3; fi
AV=$(df -Pk /home | awk 'NR==2{print $4}')
MA=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
say "HOME_AVAIL_KIB $AV MEM_AVAIL_KIB $MA"
if [ "$AV" -lt 20971520 ] || [ "$MA" -lt 41943040 ]; then say "STOP resources"; exit 3; fi
MTRBAD=x
mtrcheck START
if [ "$MTRBAD" != 0 ]; then say "STOP an MTR process may run on the 8 cores"; exit 3; fi
printf '%s\n' "\"$PY\" -I -B \"$R/t1/t1_outer.py\" \"$R\" \"$R/launch/session.json\" $HS" > "$R/launch/chain.sh"
cat "$R/launch/chain.sh"
nohup setsid nice -n 19 ionice -c3 $ENVV bash "$R/launch/chain.sh" > "$R/launch/chain.txt" 2>&1 < /dev/null &
CP=$!
say "LAUNCHED $A chain_pid=$CP at_ns=$(date +%s%N)"
for k in 1 2 3 4; do
  sleep 30
  say "READBACK $k"
  ps -eo pid,ppid,psr,ni,etime,rss,args | grep -F "$R/" | grep -v grep | cut -c1-200
  for p in $(pgrep -f "$R/t1/t1_run.py"); do say "CHILD $p allowed=$(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status) threads=$(ls /proc/$p/task | wc -l)"; done
  stages
  [ -s "$R/admin/exit.json" ] && say "EXIT $(cat "$R/admin/exit.json")"
done
say "CHAIN_TXT bytes=$(wc -c < "$R/launch/chain.txt")"
say "FSTART end"
