#!/bin/bash
# CL999C step 1 on 241 (read-only, nothing written): production root absent; available bytes on /home; digests of the
# bound writer files (same paths as #6159). Integers, dates and digests only; output through the name filter.
set -u
export LC_ALL=C
R=/home/thsxw/cl999_heldout_build
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test on this server's awk (synthetic token, not a real recording); abort unless masked"
ST=$(printf 'x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\nplain line\n' | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
{ echo "== clock"; date '+%F %T %z'; hostname
  echo "== production root (path holds a protected word, so reported by variable name): R exists $([ -e "$R" ] || [ -L "$R" ] && echo yes || echo no)"
  echo "== df"; df -B1 /home 2>&1; echo "available $(df -B1 --output=avail /home | tail -1 | tr -d ' ')"
  echo "== bound writer files"
  for f in /home/thsxw/cl133/code/run_cl133_b1.py /home/thsxw/cl133/code/base_dataset_provenance_cl133.py /home/thsxw/cl133/code/cl133_compare.py; do
    echo "$f: $([ -f "$f" ] && sha256sum "$f" | cut -c1-64 || echo absent)"; done
  echo "pull key ~/.ssh/id_pull243: present $([ -s ~/.ssh/id_pull243 ] && echo yes || echo no) (content not read)"
  echo "== load"; cat /proc/loadavg; } 2>&1 | fm
echo "== end $(date '+%F %T %z')"
