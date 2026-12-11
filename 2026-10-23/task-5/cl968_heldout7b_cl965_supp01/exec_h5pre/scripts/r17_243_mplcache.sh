#!/bin/bash
# CL968 round 17 on 243 (read-only). Round 16 (#5906, records/r16_243_console.txt line 71): pass A's stderr says
# "Matplotlib is building the font cache", pass B's does not, the driver recorded 0 refused writes and the HOME .cache
# newer count was 0 (line 227). This round looks for where that cache went, without importing matplotlib (importing
# it can create its cache dir): realpath and stat of HOME .cache / .config / .matplotlib and their matplotlib dirs;
# listing of those matplotlib dirs; matplotlib version from the env's dist-info; fontlist / lock files under
# cl968_rehearsal; matplotlib-* entries directly under /tmp newer than the s06 job start; MPLCONFIGDIR / XDG_* in the
# captured converter environ. Times are compared with run06 job_start / convert markers. No writes.
# Output passes fm after an on-server self-test.
set -u
export LC_ALL=C
P=/mnt/disk1/thsxw/unitraj_av2_v1
R=$P/cl968_rehearsal
J=$R/run06
SP=$P/env/miniforge3/envs/convert_nuplan/lib/python3.9/site-packages
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test on this server's awk (synthetic token, not a real recording); abort unless masked"
ST=$(printf 'x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\nplain line\n' | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
case "$ST" in *secret_split_name*) echo "SELFTEST FAIL (protected line printed): stop"; exit 3;; esac
{ echo "== clock"; date '+%F %T %z'; echo "== nvidia-smi"; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader 2>&1
  echo "== free -g"; free -g 2>&1; } | fm
{ echo "== run06 markers"; for f in job_start.txt convert_start_a.txt convert_end_a.txt convert_start_b.txt convert_end_b.txt; do echo "$f: $(cat "$J/$f")"; done
  echo "== HOME dirs (name | realpath | type | mtime)"
  for d in "$HOME/.cache" "$HOME/.config" "$HOME/.matplotlib" "$HOME/.cache/matplotlib" "$HOME/.config/matplotlib"; do
    if [ -e "$d" ] || [ -L "$d" ]; then echo "$d | $(readlink -f "$d") | $(stat -c '%F | %y' "$d")"; else echo "$d | absent"; fi
  done
  for d in "$HOME/.cache/matplotlib" "$HOME/.config/matplotlib" "$HOME/.matplotlib"; do
    [ -d "$d" ] && { echo "-- listing $d (via realpath)"; ls -la --time-style=full-iso "$(readlink -f "$d")/" 2>&1; }
  done
  echo "== matplotlib dist-info in convert_nuplan"; ls -d "$SP"/matplotlib-*.dist-info "$SP"/matplotlib-*.egg-info 2>&1
  echo "== fontlist / lock files under cl968_rehearsal"; find "$R" -name 'fontlist*' -o -name '*matplotlib-lock' 2>&1 | head -20
  echo "== matplotlib-* directly under /tmp, newer than run06 job_start"; find /tmp -maxdepth 1 -name 'matplotlib-*' -newer "$J/job_start.txt" -printf '%p %TY-%Tm-%Td %TT\n' 2>&1 | head -20
  echo "== matplotlib-* directly under /tmp, any time: $(find /tmp -maxdepth 1 -name 'matplotlib-*' 2>/dev/null | wc -l)"
  echo "== fontlist files under HOME .cache (depth 4, via realpath), with times"
  find "$(readlink -f "$HOME/.cache")" -maxdepth 4 -name 'fontlist*' -printf '%p %s %TY-%Tm-%Td %TT\n' 2>&1 | head -20
  echo "== converter environ keys (pass a, pass b)"; for p in a b; do echo "$p: $(cut -d= -f1 "$J/cap_$p/environ.txt" | tr '\n' ' ')"; done
  echo "== xdg dirs of the passes"; for p in a b; do echo "xdg_$p: $(find "$J/xdg_$p" | wc -l) entries"; find "$J/xdg_$p" -mindepth 1 | head -10; done
  echo "== cwd dirs of the passes"; for p in a b; do echo "cwd_$p: $(find "$J/cwd_$p" -mindepth 1 | wc -l) entries"; done
} 2>&1 | fm
echo "== end $(date '+%F %T %z')"
