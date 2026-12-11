#!/usr/bin/env bash
# CL522: local rehearsal of remote/hold_sums_v1.sh on stand-ins.  142 is not touched.
# usage: bash checks/s09_rehearse_hold_v1.sh NEW_DIR_NAME_UNDER_records
# Substituted: the root (argument) and nvidia-smi (a stub on PATH).  The script runs unchanged, through `bash -s` as ssh142.py sends it.
# Compared per case: exit code, first printed word, whether the hold file is as expected afterwards; plus the send guard's deny pattern.
set -C
H="$(cd "$(dirname "$0")/.." && pwd)"
R="$H/records/$1"
mkdir "$R" || exit 2
mkdir "$R/bin"
printf '#!/bin/sh\nexit 0\n' > "$R/bin/nvidia-smi"
chmod +x "$R/bin/nvidia-smi"
bad=0
total=0
one() {  # $1 name, $2 number of .ok, $3 pre-existing item, $4 expected rc, $5 expected word, $6 expected hold (new|old|absent)
  W="$R/$1"
  mkdir -p "$W/repack/lzf"
  M="$W/repack/markers"
  if [ "$3" != nomarkers ]; then
    mkdir "$M"
    for i in $(seq 1 "$2"); do echo ok > "$M/p$i.ok"; done
  fi
  case "$3" in
    sums) echo x > "$W/repack/lzf/SHA256SUMS_LZF.txt";;
    part) echo x > "$W/repack/lzf/SHA256SUMS_LZF.txt.part";;
    hold) echo old > "$M/HOLD_CL522.running";;
  esac
  out=$(PATH="$R/bin:$PATH" bash --noprofile --norc -s -- "$W" < "$H/remote/hold_sums_v1.sh" 2>&1); rc=$?
  h=absent
  if [ -f "$M/HOLD_CL522.running" ]; then
    if [ "$(cat "$M/HOLD_CL522.running")" = old ]; then h=old; else h=new; fi
  fi
  total=$((total + 1))
  if [ "$rc" = "$4" ] && [ "${out%% *}" = "$5" ] && [ "$h" = "$6" ]; then r=OK; else r=DIFF; bad=$((bad + 1)); fi
  echo "$r $1 rc=$rc/$4 word=${out%% *}/$5 hold=$h/$6"
}
one now_14        14 none      0 HOLD_PLACED  new
one last_safe_19  19 none      0 HOLD_PLACED  new
one late_20       20 none      3 HOLD_REFUSED absent
one sums_exist    14 sums      3 HOLD_REFUSED absent
one part_exists   14 part      3 HOLD_REFUSED absent
one sent_twice    14 hold      3 HOLD_REFUSED old
one no_markers     0 nomarkers 3 HOLD_REFUSED absent
total=$((total + 1))
LC_ALL=C.UTF-8 grep -qP '\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps|docker|podman)\b|\brm\s' "$H/remote/hold_sums_v1.sh"
g=$?
if [ "$g" != 1 ]; then  # 0 = a word is there; 2 = grep itself failed, which must not pass
  echo "DIFF guard_words grep_rc=$g"; bad=$((bad + 1))
else
  echo "OK guard_words none"
fi
if [ $bad = 0 ]; then echo "HOLD_SCRIPT_REHEARSAL cases=$total differences=0 PASS"; exit 0; fi
echo "HOLD_SCRIPT_REHEARSAL cases=$total differences=$bad FAIL"
exit 1
