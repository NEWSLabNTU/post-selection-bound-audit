# Read-only probe of the r07 supervisor's readings on 241 (research 11, 2026-12-24): runs the exact supervisor text
# (digest bab9e73655e3a2069dfa1e5973b1d6b7a9899ee08cb00f2c28c130db1ce8e49a) with SUP_PROBE=1, which prints disk, memory, the core choice, the peers-wait lanes, one 20 s S5
# lane reading, the mean parsing and comparison, the chain-end test on three cases and the root names, then exits.
# Writes nothing, starts nothing, signals nothing (the one TERM line of the supervisor text is not reached in probe mode;
# sent with ssh_log.py --allow-term-own because the text holds it).
set -u
date '+PROBE_START %F %T %z'
SUP_PROBE=1 bash <<'SUPEOF'
# Supervisor of the NDPNet T1 241 rehearsal chain r07, and only after a rule stop of r07 and the exit of every S5
# process, of r08 (research 11, 2026-12-24; owner ruling ORDER_OWNER_R07_NOW_20261224.md; SUPP03 43ab8a21 section 2;
# "首读没有批").  Written once by run_t1s7_01.sh into the r07 root as launch/sup.sh and started there detached; its record
# is launch/sup.txt of r07.  With SUP_PROBE=1 it only prints the host readings (writes nothing, starts nothing).
# Rules (owner, 12-24): base = S5 lane CPU over 10 minutes before the start; from the 10th minute after the start, every
# 20 minutes, the 10-minute mean; two in a row below 0.70 of the base: TERM to this chain's own shell and worker (as
# r06), then no more contention: after every S5 process has exited, attempt r08 starts here by itself.  Cores never
# 0 1 3, never a core an MTR process is on now; fewer than 8 usable idle cores: try again every 10 minutes here.
# A lane whose last log line is its peers wait (by design near zero CPU) or that has exited is not counted; with no
# lane counted the S5 measure ends.  Deletes nothing; signals nothing but its own chain; touches no S5, MTR or
# earlier root.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
P01=4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952
KIT=446804d2f8cb73f9da66321d80d75fa5e61865e2347206987eb5ccc083a9742d
P01_TGZ=b35037e94d2237af583270f725ebd439b8bf3bc2994a4b4b3a96ca06abb68e10
KIT_TGZ=a15fc4cfea7277b41cc09ebcb59412376fd3bbd56b799a7fc2c0368fdd123021
R7=/home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r07
R8=/home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r08
R3=/home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r03
RF=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
S5=/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01
ADD=tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md
WB=34359738368
WIN=600
GAP=600
RETRY=600
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
HZ=$(getconf CLK_TCK)
NFREE=0
CL=""
CS=""
CP=""
HS=""
say() { echo "$(date '+%F %T') $*"; }
s5snap() { for p in $(pgrep -f "$S5/code/entry5.py"); do echo "$p $(awk '{print $14+$15, $39}' /proc/$p/stat 2>/dev/null)"; done; }
waitcores() {   # cores of the S5 lanes whose last log line is the peers wait (lane A core 0, B core 1, C core 3)
  local L c
  for L in A B C; do
    case $L in A) c=0;; B) c=1;; C) c=3;; esac
    tail -n 1 "$S5/admin/$L.log.jsonl" 2>/dev/null | grep -qE '"stage":"(wait_peers|verify_peers)"' && echo "$c"
  done | paste -sd' '
}
lanecpu() {     # $1 tag, $2 seconds: CPU share of each S5 lane (a process on core 0, 1 or 3) and the mean of the lanes counted
  local A B X1 X2
  X1="$(waitcores)"
  A="$(s5snap | sort)"
  sleep "$2"
  B="$(s5snap | sort)"
  X2="$(waitcores)"
  join <(echo "$A") <(echo "$B") | awk -v hz="$HZ" -v s="$2" -v tag="$1" -v x=" $X1 $X2 " -v now="$(date '+%F %T')" '
    ($5==0||$5==1||$5==3) && NF==5 {
      if (index(x, " "$5" ")) { printf "%s LANECPU %s pid=%s core=%s peers_wait_not_counted\n", now, tag, $1, $5; next }
      f=($4-$2)/hz/s; printf "%s LANECPU %s pid=%s core=%s share=%.3f\n", now, tag, $1, $5, f; t+=f; n++ }
    END { printf "%s LANEMEAN %s n=%d mean=%.3f\n", now, tag, n, (n ? t/n : 0) }'
}
field() { echo "$1" | awk -v k="$2" '/LANEMEAN/ { for (i = 1; i <= NF; i++) if (index($i, k"=") == 1) print substr($i, length(k) + 2) }'; }
cpulist() { echo "$1" | tr ',' '\n' | awk -F- 'NF==2{for(i=$1;i<=$2;i++)print i} NF==1&&$1!=""{print $1}'; }
pickcores() {   # sets NFREE, CL (space list) and CS (json list) of up to 8 usable idle cores
  local MTRP p c MTRNOW MTRALLOW SA SB IDLE FREE
  MTRP=""
  for p in $(pgrep -f 'mtr_womd|receive241|cl1341|cl829_mtr'); do
    c=$(cat /proc/$p/comm 2>/dev/null)
    case "$c" in tmux*|bash|sh|sleep|tee|"") continue;; esac
    MTRP="$MTRP $p"
  done
  MTRNOW="$(for p in $MTRP; do awk '{print $39}' /proc/$p/stat 2>/dev/null; done | sort -nu | paste -sd' ')"
  MTRALLOW="$(for p in $MTRP; do cpulist "$(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status 2>/dev/null)"; done | sort -nu | paste -sd' ')"
  SA="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
  sleep 5
  SB="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
  IDLE="$(paste -d' ' <(echo "$SA") <(echo "$SB") | awk '{d=$6-$3; i=$5-$2; if (d>0) printf "%s %.3f\n", substr($1,4), i/d}')"
  FREE="$(echo "$IDLE" | awk -v now=" $MTRNOW " -v allow=" $MTRALLOW " '{ if ($1!="0" && $1!="1" && $1!="3" && $2 >= 0.80 && index(now, " "$1" ")==0) print (index(allow, " "$1" ") ? 1 : 0), $2, $1 }' | sort -k1,1n -k2,2nr -k3,3n | awk '{print $3}')"
  NFREE=$(echo "$FREE" | grep -c .)
  CL="$(echo "$FREE" | head -8 | sort -n | paste -sd' ')"
  CS="$(echo "$CL" | sed 's/ /, /g; s/^/[/; s/$/]/')"
  say "CORES mtr_pids=[$(echo $MTRP)] mtr_now=[$MTRNOW] mtr_allowed=[$MTRALLOW] usable=$NFREE order=[$(echo "$FREE" | paste -sd' ')]"
  say "IDLE $(echo "$IDLE" | awk '{printf "%s:%s ", $1, $2}')"
}
resources() {   # disk and memory as r06: at least 20 GiB free on /home and 40 GiB available memory
  local AV MA
  AV=$(df -Pk /home | awk 'NR==2{print $4}')
  MA=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
  say "HOME_AVAIL_KIB $AV MEM_AVAIL_KIB $MA LOAD $(cut -d' ' -f1-3 /proc/loadavg)"
  [ "$AV" -ge 20971520 ] && [ "$MA" -ge 41943040 ]
}
ended() {       # $1 root, $2 chain pid: the outer exit record is written, or the chain shell is gone or a zombie
  [ -s "$1/admin/exit.json" ] && return 0
  [ -r "/proc/$2/stat" ] || return 0
  [ "$(awk '{print $3}' "/proc/$2/stat" 2>/dev/null)" = Z ] && return 0
  return 1
}
waitfor() {     # $1 root, $2 chain pid, $3 seconds: 0 after the full wait, 1 as soon as the chain has ended
  local end=$(( $(date +%s) + $3 ))
  while [ "$(date +%s)" -lt "$end" ]; do
    ended "$1" "$2" && return 1
    sleep 20
  done
  ended "$1" "$2" && return 1
  return 0
}
stopown() {     # $1 root: TERM to this chain's own shell and worker (user thsxw, program, own root path), as r06
  local CH WK p
  CH=$(ps -eo pid,user,args | awk -v a="bash $1/launch/chain.sh" '$2=="thsxw" && $3=="bash" && index($0,a)>0 {print $1}')
  WK=$(ps -eo pid,user,args | awk -v a="$1/t1/t1_run.py" '$2=="thsxw" && $3 ~ /python$/ && index($0,a)>0 {print $1}')
  say "OWN chain=[$CH] worker=[$WK]"
  for p in $CH $WK; do kill -TERM "$p"; sleep 3; done
  sleep 30
  if [ -s "$1/admin/exit.json" ]; then say "EXIT $(cat "$1/admin/exit.json")"; else say "EXIT none"; fi
  ps -eo pid,args | grep -F "$1/" | grep -v grep | cut -c1-250
}
setup() {       # $1 attempt, $2 root: archives (r08 copies r07's), digests, unpack, addendum
  local G1 G2 F1 F2
  if [ -e "$RF" ]; then say "STOP real root exists"; return 1; fi
  if [ "$2" != "$R7" ]; then
    if [ -e "$2" ]; then say "STOP root exists $2"; return 1; fi
    mkdir -m 700 "$2" "$2/admin" "$2/journal" "$2/launch" || { say "STOP mkdir $2"; return 1; }
    cp "$R7/launch/p01.tgz" "$R7/launch/t1.tgz" "$2/launch/" || { say "STOP copy archives"; return 1; }
  fi
  G1=$(sha256sum "$2/launch/p01.tgz" | awk '{print $1}')
  G2=$(sha256sum "$2/launch/t1.tgz" | awk '{print $1}')
  say "TGZ $G1 $G2"
  if [ "$G1" != "$P01_TGZ" ] || [ "$G2" != "$KIT_TGZ" ]; then say "STOP tgz digest"; return 1; fi
  tar -xzf "$2/launch/p01.tgz" -C "$2" --no-same-owner --no-same-permissions || { say "STOP untar p01"; return 1; }
  tar -xzf "$2/launch/t1.tgz" -C "$2" --no-same-owner --no-same-permissions || { say "STOP untar t1"; return 1; }
  F1=$(sha256sum "$2/code/FILES.json" | awk '{print $1}')
  F2=$(sha256sum "$2/t1/FILES.json" | awk '{print $1}')
  say "FILES_JSON $F1 $F2 code_files=$(find "$2/code" -type f | wc -l) t1_files=$(find "$2/t1" -type f | wc -l)"
  if [ "$F1" != "$P01" ] || [ "$F2" != "$KIT" ]; then say "STOP package or kit digest"; return 1; fi
  if [ ! -f "$2/code/$ADD" ]; then say "STOP addendum absent"; return 1; fi
  say "UNPACK_OK addendum present"
}
fake() { printf '%s' "NDPNet-T1-REHEARSAL-FAKE-NOT-A-RECEIPT:$1" | sha256sum | awk '{print $1}'; }
session() {     # $1 attempt, $2 root (as r06; cores CS, end END)
  printf '{"absent": [], "attempt": "%s", "cpus": %s, "end_ns": %s, "external": {"clearance": "%s", "fixed_decision_sha256": "%s", "inventory_review_sha256": "%s", "positive_control": "%s", "source": "%s"}, "fake": ["clearance", "closed", "fixed_decision_sha256", "inventory_review_sha256", "positive_control", "release", "restricted", "source"], "kit_sha256": "%s", "mode": "rehearsal", "numeric_inventory_sha256": null, "package_sha256": "%s", "policy_steps": [1, 2, 3], "policy_threads": 8, "projection": {"closed": "%s", "restricted": "%s"}, "release_sha256": "%s", "root": "%s", "timing_steps": 200, "worker_bytes": %s}\n' \
    "$1" "$CS" "$END" "$(fake clearance)" "$(fake fixed_decision_sha256)" "$(fake inventory_review_sha256)" \
    "$(fake positive_control)" "$(fake source)" "$KIT" "$P01" "$(fake closed)" "$(fake restricted)" "$(fake release)" "$2" "$WB"
}
prelaunch() {   # $1 attempt, $2 root: session, two refusal starts (must exit 2 and write nothing), dry run
  local F H rc
  END=$(( $(date +%s%N) + 172800000000000 ))
  session "$1" "$2" > "$2/launch/session.json"
  session "NDPNet-CL1330-T1-a01" "$2" > "$2/launch/refuse_attempt.json"
  session "$1" "$RF" > "$2/launch/refuse_root.json"
  HS=$(sha256sum "$2/launch/session.json" | awk '{print $1}')
  say "SESSION $1 $HS"
  cat "$2/launch/session.json"
  cd "$2" || return 1
  for F in refuse_attempt refuse_root; do
    H=$(sha256sum "$2/launch/$F.json" | awk '{print $1}')
    nice -n 19 ionice -c3 $ENVV "$PY" -I -B "$2/t1/t1_run.py" "$2/launch/$F.json" "$H" > "$2/launch/$F.out" 2>&1 < /dev/null
    rc=$?
    say "REFUSAL $F rc=$rc $(tail -c 300 "$2/launch/$F.out" | tr '\n' ' ')"
    if [ "$rc" != 2 ]; then say "STOP refusal $F rc=$rc"; return 1; fi
  done
  say "AFTER_REFUSALS real_root=$( [ -e "$RF" ] && echo EXISTS || echo ABSENT ) journal=$(ls -A "$2/journal" | wc -l) admin=$(ls -A "$2/admin" | wc -l)"
  if [ -e "$RF" ] || [ "$(ls -A "$2/journal" | wc -l)" != 0 ] || [ "$(ls -A "$2/admin" | wc -l)" != 0 ]; then say "STOP a refusal wrote"; return 1; fi
  nice -n 19 ionice -c3 $ENVV "$PY" -I -B "$2/t1/t1_run.py" "$2/launch/session.json" "$HS" --dry > "$2/launch/dry.txt" 2> "$2/launch/dry.err" < /dev/null
  say "DRY rc=$?"
  cat "$2/launch/dry.txt"
  tail -c 3000 "$2/launch/dry.err"
  say "AFTER_DRY journal=$(ls -A "$2/journal" | wc -l) admin=$(ls -A "$2/admin" | wc -l) restricted=$( [ -e "$2/restricted" ] && echo EXISTS || echo ABSENT )"
  grep -qF '"dry": "ok"' "$2/launch/dry.txt" || { say "STOP dry"; return 1; }
  say "DRY_OK"
}
launch() {      # $1 attempt, $2 root: one detached t1_outer, as r06; sets CP
  printf '%s\n' "\"$PY\" -I -B \"$2/t1/t1_outer.py\" \"$2\" \"$2/launch/session.json\" $HS" > "$2/launch/chain.sh"
  cat "$2/launch/chain.sh"
  nohup setsid nice -n 19 ionice -c3 $ENVV bash "$2/launch/chain.sh" > "$2/launch/chain.txt" 2>&1 < /dev/null &
  CP=$!
  say "LAUNCHED $1 chain_pid=$CP at_ns=$(date +%s%N)"
}
readback() {    # $1 root
  say "READBACK"
  ps -eo pid,ppid,psr,ni,etime,rss,args | grep -F "$1/" | grep -v grep | cut -c1-250
  for p in $(pgrep -f "$1/t1/t1_run.py"); do say "CHILD $p allowed=$(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status) threads=$(ls /proc/$p/task | wc -l)"; done
  say "LOG lines=$( [ -f "$1/admin/log.jsonl" ] && wc -l < "$1/admin/log.jsonl" || echo 0 )"
  say "JOURNAL $(ls -A "$1/journal" | tr '\n' ' ')"
}
finish() {      # $1 attempt, $2 root
  say "CHAIN_END $1"
  if [ -s "$2/admin/exit.json" ]; then say "EXIT $(cat "$2/admin/exit.json")"; else say "EXIT none"; fi
  say "JOURNAL $(ls -A "$2/journal" | tr '\n' ' ')"
  say "LOG lines=$( [ -f "$2/admin/log.jsonl" ] && wc -l < "$2/admin/log.jsonl" || echo 0 )"
}
attempt() {     # $1 attempt, $2 root, $3 measure S5 (1) or not (0): 0 chain ended, 10 rule stop, 20 setup stop
  local CHK=$3 MB="" NB BASE C MC NC miss=0
  say "ATTEMPT $1 root=$2 measure_s5=$CHK"
  setup "$1" "$2" || return 20
  while true; do
    if ! resources; then say "WAIT disk or memory short, again in ${RETRY} s"; sleep "$RETRY"; continue; fi
    pickcores
    if [ "$NFREE" -lt 8 ]; then say "WAIT_CORES usable=$NFREE, again in ${RETRY} s"; sleep "$RETRY"; continue; fi
    if [ "$CHK" = 1 ]; then
      say "S5_BASE ${WIN} s"
      BASE="$(lanecpu base "$WIN")"
      echo "$BASE"
      MB=$(field "$BASE" mean)
      NB=$(field "$BASE" n)
      if [ "$NB" = 0 ]; then say "S5_BASE no lane counted: no S5 measure for $1"; CHK=0; fi
      pickcores
      if [ "$NFREE" -lt 8 ]; then say "WAIT_CORES_AFTER_BASE usable=$NFREE, again in ${RETRY} s"; sleep "$RETRY"; continue; fi
      if ! resources; then say "WAIT disk or memory short after the base, again in ${RETRY} s"; sleep "$RETRY"; continue; fi
    fi
    break
  done
  say "CPUS $1 $CS base_mean=$MB"
  prelaunch "$1" "$2" || return 20
  launch "$1" "$2"
  sleep 120
  readback "$2"
  if ! waitfor "$2" "$CP" $(( WIN - 120 )); then finish "$1" "$2"; return 0; fi
  while true; do
    if [ "$CHK" = 1 ]; then
      C="$(lanecpu check "$WIN")"
      echo "$C"
      NC=$(field "$C" n)
      MC=$(field "$C" mean)
      if ended "$2" "$CP"; then say "CHECK window reached the chain end: not counted"; break; fi
      if [ "$NC" = 0 ]; then
        say "CHECK no lane counted: the S5 measure ends"; CHK=0
      elif awk -v a="$MC" -v b="$MB" 'BEGIN { exit !(a < 0.70 * b) }'; then
        miss=$(( miss + 1 )); say "CHECK below 0.70 of the base: mean=$MC base=$MB in_a_row=$miss"
      else
        miss=0; say "CHECK ok: mean=$MC base=$MB"
      fi
      if [ "$miss" -ge 2 ]; then
        say "S5_SLOWER_TWICE: stopping this chain"
        stopown "$2"
        say "S5_SLOWER_OWN_RUN_STOPPED $1 base=$MB last=$MC"
        return 10
      fi
      waitfor "$2" "$CP" "$GAP" || break
    else
      waitfor "$2" "$CP" 3600 || break
    fi
  done
  finish "$1" "$2"
  return 0
}
if [ "${SUP_PROBE:-0}" = 1 ]; then
  say "PROBE writes nothing, starts nothing"
  resources && say "PROBE resources ok" || say "PROBE resources short"
  pickcores
  say "PROBE cpus=$CS usable=$NFREE"
  say "PROBE peers_wait_cores=[$(waitcores)]"
  for L in A B C; do say "PROBE last_stage $L $(tail -n 1 "$S5/admin/$L.log.jsonl" | grep -oE '"stage":"[^"]*"')"; done
  P="$(lanecpu probe 20)"
  echo "$P"
  say "PROBE field n=$(field "$P" n) mean=$(field "$P" mean)"
  awk -v a="$(field "$P" mean)" -v b=1.000 'BEGIN { exit !(a < 0.70 * b) }' && say "PROBE compare below" || say "PROBE compare not below"
  ended "$R3" 1 && say "PROBE ended(r03, pid 1)=yes" || say "PROBE ended(r03, pid 1)=no"
  ended /nonexistent 1 && say "PROBE ended(none, pid 1)=yes" || say "PROBE ended(none, pid 1)=no"
  ended /nonexistent 999999999 && say "PROBE ended(none, no pid)=yes" || say "PROBE ended(none, no pid)=no"
  for R in "$R7" "$R8" "$RF"; do [ -e "$R" ] && say "PROBE EXISTS $R" || say "PROBE ABSENT $R"; done
  say "PROBE s5_processes=$(pgrep -f "$S5/code/(entry5|outer5)\.py" | paste -sd' ')"
  exit 0
fi
say "SUP start pid=$$"
attempt NDPNet-T1-REHEARSAL-r07 "$R7" 1
RC=$?
if [ "$RC" = 10 ]; then
  say "NO_MORE_CONTENTION: waiting (300 s polls) until no S5 entry5 or outer5 process is left"
  while pgrep -f "$S5/code/(entry5|outer5)\.py" > /dev/null; do sleep 300; done
  say "S5_ALL_EXITED"
  attempt NDPNet-T1-REHEARSAL-r08 "$R8" 0
  RC=$?
fi
say "SUP_END rc=$RC"
SUPEOF
echo "PROBE_RC $?"
date '+DATE %F %T %z'
