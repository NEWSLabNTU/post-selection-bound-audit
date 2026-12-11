#!/bin/bash
# CL968 supplement 08, round 23 on 241 (read-only, no writes anywhere).
# (a) clock, nvidia-smi, free -g, load, df /home;
# (b) item 1 preconditions in /home/thsxw/cl968_h5rehearsal: h5_b/, work_b/, run_b/ absent; h5/, scenes/, inputs/ present;
#     the supplement 07 job ended (run/job_end.txt);
# (c) item 3: mounts (target, fstype, source; /proc /sys /dev /run left out) and the names directly in /mnt, to find where
#     a lab drive is mounted; then, by exact file name, the 11 package names of the 243 zips (REPORT_CL968_H5PRE_SUPP04
#     table, round 7 console lines 19-29) under /home/thsxw and under every directory directly in /mnt; nice -n 19,
#     ionice idle, 900 s per tree; each hit printed with type, size, path and whether its size equals the 243 size;
#     error lines (permission denied and the like) counted, not printed. No digests, no copies, nothing opened.
# Every output line passes fm after an on-server self-test.
set -u
export LC_ALL=C
T=${CL968_T:-/home/thsxw/cl968_h5rehearsal}; MNT=${CL968_MNT:-/mnt}; HD=${CL968_HOME:-/home/thsxw}  # overrides: local smoke only
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test on this server's awk (synthetic token, not a real recording); abort unless masked"
ST=$(printf 'x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\nplain line\n' | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
case "$ST" in *secret_split_name*) echo "SELFTEST FAIL (protected line printed): stop"; exit 3;; esac
{ echo "== host / clock"; hostname; date '+%F %T %z'
  echo "== nvidia-smi"; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader 2>&1
  echo "== free -g"; free -g 2>&1
  echo "== load"; cat /proc/loadavg; echo "nproc $(nproc)"
  echo "== df /home"; timeout 60 df -B1 /home
  echo "== item 1 preconditions"
  for d in h5_b work_b run_b; do if [ -e "$T/$d" ] || [ -L "$T/$d" ]; then echo "EXISTS: $T/$d"; else echo "absent: $T/$d"; fi; done
  for d in h5 scenes inputs run; do [ -d "$T/$d" ] && echo "present: $T/$d" || echo "MISSING: $T/$d"; done
  echo "supplement 07 job_end: $(tr '\n' ' ' < "$T/run/job_end.txt" 2>&1)"
  ls -l --time-style=full-iso "$T/h5"
  echo "files under scenes: $(find "$T/scenes" -type f | wc -l)"
  echo "== mounts (target fstype source), /proc /sys /dev /run left out"
  findmnt -rn -o TARGET,FSTYPE,SOURCE | grep -vE '^/(proc|sys|dev|run)(/|$| )' | sort
  echo "== names directly in $MNT (type, name)"
  find "$MNT" -mindepth 1 -maxdepth 1 -printf '%y %f\n' | sort
} 2>&1 | fm
declare -A SZ=(
 [nuplan-v1.1_test.zip]=95919476643 [nuplan-v1.1_train_boston.zip]=38161149300
 [nuplan-v1.1_train_pittsburgh.zip]=30620248893 [nuplan-v1.1_train_singapore.zip]=34959594178
 [nuplan-v1.1_train_vegas_1.zip]=154406370335 [nuplan-v1.1_train_vegas_2.zip]=152025130331
 [nuplan-v1.1_train_vegas_3.zip]=151596886608 [nuplan-v1.1_train_vegas_4.zip]=143595811311
 [nuplan-v1.1_train_vegas_5.zip]=136371675016 [nuplan-v1.1_train_vegas_6.zip]=175541219902
 [nuplan-v1.1_val.zip]=96957279835 )
echo "names searched: ${#SZ[@]}"
EXPR=(); for n in "${!SZ[@]}"; do [ ${#EXPR[@]} -gt 0 ] && EXPR+=(-o); EXPR+=(-name "$n"); done
TREES=("$HD"); while IFS= read -r d; do TREES+=("$d"); done < <(find "$MNT" -mindepth 1 -maxdepth 1 -type d | sort)
for d in "${TREES[@]}"; do
  S0=$(date +%s)
  R=$(timeout 900 nice -n 19 ionice -c3 find "$d" \( "${EXPR[@]}" \) -printf 'HIT\t%y\t%s\t%p\n' 2>&1; echo "RC $?")
  RC=$(printf '%s\n' "$R" | awk '$1=="RC"{print $2}' | tail -1)
  H=$(printf '%s\n' "$R" | awk -F'\t' '$1=="HIT"' | wc -l)
  E=$(printf '%s\n' "$R" | awk -F'\t' '$1!="HIT" && $1 !~ /^RC /' | wc -l)
  echo "tree $d: find rc $RC (124 = timed out), hits $H, error lines $E, seconds $(( $(date +%s) - S0 ))"
  printf '%s\n' "$R" | awk -F'\t' '$1=="HIT"' | while IFS=$'\t' read -r _ ty sz p; do
    n=${p##*/}; [ "$sz" = "${SZ[$n]}" ] && eq=yes || eq=no
    echo "  hit type $ty size $sz equals 243 size: $eq path $p"; done
done 2>&1 | fm
echo "== end $(date '+%F %T %z')"
