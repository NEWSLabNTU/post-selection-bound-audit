# Read-only look at the NDPNet T1 first read, attempt NDPNet-CL1330-T1-a01 (research 11, 2026-12-24).  Version 03,
# successor of formal_look_02.sh (23987df3...), for 统筹's 12-24 order (one look now, then hourly, stage lines only).
# From each log line only named fields: time, stage, seed, fit, seconds, policy, steps, and status (written only on the
# 'result' line).  'fit stage' lines are counted per seed; 'policy fit' lines per seed and policy, with the sum of their
# seconds.  A stage name outside the run's own list (t1_run.py, t1_site.py, t1_prog36.py) is printed as UNKNOWN_STAGE.
# Also: processes of the root; the child's cores, threads, resident size and peak (the peak is reset at each seed start
# by t1_prog36); MemAvailable and swap; loadavg, the busy share of the 8 cores over 5 s, and other processes last seen on
# those cores; the size of admin/child.txt (never its text); journal names with times; exit.json if present.
# Writes nothing, signals nothing.
set -u
A=NDPNet-CL1330-T1-a01
R=/home/thsxw/cl1330_ndp_t1_$A
L="$R/admin/log.jsonl"
CORES="8 11 15 16 17 18 21 22"
say() { echo "$(date '+%F %T') $*"; }
say "LOOK3 start $A"
ps -eo pid,ppid,psr,ni,pcpu,etime,rss,args | grep -F "$R/" | grep -v grep | cut -c1-150
CH=""
for p in $(pgrep -f "$R/t1/t1_run.py"); do
  CH=$p
  say "CHILD $p allowed=$(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status) threads=$(ls /proc/$p/task | wc -l) rss_kib=$(awk '/VmRSS/{print $2}' /proc/$p/status) vmhwm_kib=$(awk '/VmHWM/{print $2}' /proc/$p/status)"
done
[ -z "$CH" ] && say "CHILD none"
if [ -f "$L" ]; then
  say "LOG lines=$(wc -l < "$L")"
  awk '
  function val(s, k,   i, r) {
    i = index(s, "\"" k "\": "); if (!i) return "-"
    r = substr(s, i + length(k) + 4)
    if (substr(r, 1, 1) == "\"") { r = substr(r, 2); return substr(r, 1, index(r, "\"") - 1) }
    if (match(r, /^[-0-9.eE+]+/)) return substr(r, 1, RLENGTH)
    return "?"
  }
  BEGIN {
    n = split("accepted settings configured begin fetch reserve primary supplement seed_start seed_scored seed_private seed_written joint_start joint_end fit_start fit_end fit_stage timing policies_start policies_end threads_reset_failed policy_start policy_end policy_fit result", a, " ")
    for (i = 1; i <= n; i++) known[a[i]] = 1
  }
  {
    ns = val($0, "at_ns"); t = val($0, "t"); gsub(/ /, "_", t); sd = val($0, "seed")
    pol = val($0, "policy"); gsub(/ /, "_", pol); sc = val($0, "seconds")
    if (!(t in known)) { print ns "|UNKNOWN_STAGE " t " seed=" sd; next }
    if (t == "fit_stage") { k = "fit_stage seed=" sd; c[k]++; last[k] = ns; next }
    if (t == "policy_fit") { k = "policy_fit seed=" sd " policy=" pol; c[k]++; s[k] += sc; last[k] = ns; next }
    print ns "|" t " seed=" sd " fit=" val($0, "fit") " seconds=" sc " policy=" pol " steps=" val($0, "steps") " status=" val($0, "status")
  }
  END { for (k in c) print last[k] "|COUNT " k " lines=" c[k] (k ~ /^policy_fit/ ? sprintf(" sum_s=%.1f", s[k]) : "") }' "$L" |
  while IFS='|' read -r ns rest; do echo "  $(date -d @$((ns / 1000000000)) '+%F %T') $rest"; done
else
  say "LOG none"
fi
for f in $(ls -tr "$R/journal"); do echo "  JOURNAL $(stat -c '%y' "$R/journal/$f" | cut -c1-19) $f"; done
[ -s "$R/admin/exit.json" ] && say "EXIT $(cat "$R/admin/exit.json")" || say "EXIT none"
say "CHILD_TXT_BYTES $(stat -c %s "$R/admin/child.txt" 2>/dev/null || echo absent)"
say "MEM avail_kib=$(awk '/MemAvailable/{print $2}' /proc/meminfo) total_kib=$(awk '/MemTotal/{print $2}' /proc/meminfo) swap_total_kib=$(awk '/SwapTotal/{print $2}' /proc/meminfo) swap_free_kib=$(awk '/SwapFree/{print $2}' /proc/meminfo)"
snap() { awk '/^cpu[0-9]+ /{t = 0; for (i = 2; i <= NF; i++) t += $i; print $1, t, $5 + $6}' /proc/stat; }
S1=$(snap); sleep 5; S2=$(snap)
B=""
for c in $CORES; do
  b=$(printf '%s\n%s\n' "$S1" "$S2" | awk -v c="cpu$c" '$1 == c { if (n++) { dt = $2 - t; di = $3 - i; printf "%.2f", (dt > 0 ? 1 - di / dt : 0) } else { t = $2; i = $3 } }')
  B="$B cpu$c=$b"
done
say "BUSY_8_5S$B"
say "LOAD $(cut -d' ' -f1-3 /proc/loadavg)"
say "OTHERS_ON_8 (pid user psr pcpu comm; last cpu seen, lifetime cpu share > 5)"
ps -eo pid,user,psr,pcpu,comm --no-headers | awk -v cs=" $CORES " -v me="$CH" 'index(cs, " " $3 " ") && $4 > 5.0 && $1 != me' | head -15
say "HOME_AVAIL_KIB $(df -Pk /home | awk 'NR==2{print $4}')"
say "LOOK3 end"
