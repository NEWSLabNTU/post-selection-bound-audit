# Read-only: which cgroup the NDPNet T1 first-read processes (attempt NDPNet-CL1330-T1-a01) belong to on 241, and whether
# a memory-pressure terminator (systemd-oomd, earlyoom, nohang) covers that cgroup (research 11, 2026-12-24, 统筹 item 3).
# Reads /proc of the three processes; the cgroup files of the child's cgroup and each ancestor; whether the terminator
# processes run; their configuration files and the systemd drop-ins that set ManagedOOM for the root slice, user slices and
# user@.service; oomctl's monitored list (header and System Context, the monitored paths that are T1's cgroup or one of
# its ancestors, and a count of the other paths); today's termination lines in those services' journals; the kernel's
# oom counter.  The ssh wrapper refuses the service manager's command line tool, so unit settings are read from files.
# Changes nothing, signals nothing.
set -u
A=NDPNet-CL1330-T1-a01
R=/home/thsxw/cl1330_ndp_t1_$A
say() { echo "$(date '+%F %T') $*"; }
say "CG start $A"
say "CGROUP_FS $(stat -fc %T /sys/fs/cgroup)"
CH=""
for p in $(pgrep -f "$R/"); do
  echo "PROC $p comm=$(cat /proc/$p/comm) cgroup=$(tr '\n' ' ' < /proc/$p/cgroup) oom_score=$(cat /proc/$p/oom_score) oom_score_adj=$(cat /proc/$p/oom_score_adj)"
  case "$(tr '\0' ' ' < /proc/$p/cmdline)" in *"$R/t1/t1_run.py"*) CH=$p ;; esac
done
[ -z "$CH" ] && { say "CHILD none"; say "CG end"; exit 0; }
CG=$(awk -F: '$1 == "0" {print $3}' /proc/$CH/cgroup)
say "CHILD $CH cgroup=$CG"
P="$CG"
while :; do
  D="/sys/fs/cgroup$P"
  echo "== $P"
  for f in memory.current memory.max memory.high memory.swap.current memory.swap.max memory.oom.group; do
    [ -r "$D/$f" ] && echo "  $f $(cat "$D/$f")"
  done
  [ -r "$D/memory.events" ] && echo "  memory.events $(tr '\n' ' ' < "$D/memory.events")"
  [ -r "$D/memory.pressure" ] && echo "  memory.pressure $(tr '\n' ' ' < "$D/memory.pressure")"
  [ "$P" = "/" ] && break
  P=$(dirname "$P")
done
say "TERMINATOR_PROCESSES"
ps -eo pid,user,etime,args --no-headers | grep -E 'systemd-oomd|earlyoom|nohang' | grep -v grep | cut -c1-200
say "UNIT_FILES"
for f in /usr/lib/systemd/system/systemd-oomd.service /lib/systemd/system/systemd-oomd.service /usr/lib/systemd/system/earlyoom.service /lib/systemd/system/earlyoom.service; do
  [ -e "$f" ] && echo "  present $f"
done
for f in /etc/systemd/system/multi-user.target.wants/systemd-oomd.service /etc/systemd/system/multi-user.target.wants/earlyoom.service; do
  [ -e "$f" ] && echo "  enabled-link $f"
done
say "MANAGEDOOM_DROPINS"
for f in /usr/lib/systemd/system/-.slice.d/*.conf /lib/systemd/system/-.slice.d/*.conf /etc/systemd/system/-.slice.d/*.conf \
         /usr/lib/systemd/system/user.slice.d/*.conf /lib/systemd/system/user.slice.d/*.conf /etc/systemd/system/user.slice.d/*.conf \
         /usr/lib/systemd/system/user-.slice.d/*.conf /lib/systemd/system/user-.slice.d/*.conf /etc/systemd/system/user-.slice.d/*.conf \
         /usr/lib/systemd/system/user@.service.d/*.conf /lib/systemd/system/user@.service.d/*.conf /etc/systemd/system/user@.service.d/*.conf; do
  [ -r "$f" ] && { echo "  -- $f"; grep -v -E '^\s*(#|$)' "$f" | sed 's/^/    /'; }
done
say "OOMD_CONF"
for f in /etc/systemd/oomd.conf /etc/systemd/oomd.conf.d/*.conf /usr/lib/systemd/oomd.conf.d/*.conf; do
  [ -r "$f" ] && { echo "  -- $f"; grep -v -E '^\s*(#|$)' "$f" | sed 's/^/    /'; }
done
say "EARLYOOM_CONF"
[ -r /etc/default/earlyoom ] && grep -v -E '^\s*(#|$)' /etc/default/earlyoom | sed 's/^/    /'
say "OOMCTL"
if command -v oomctl > /dev/null; then
  oomctl dump 2>&1 | awk -v cg="$CG" '
    /^[^ \t]/ { sect = $0; inside = 0; print "  " $0; next }
    /Path: / { p = $2; inside = (p == "/" || index(cg "/", p "/") == 1); if (inside) print "  " $0; else other[sect]++; next }
    inside || sect ~ /System Context/ { print "  " $0 }
    END { for (k in other) print "  OTHER_PATHS " k " " other[k] }'
else
  echo "  oomctl absent"
fi
say "TERMINATION_LINES_TODAY"
for s in systemd-oomd earlyoom nohang; do
  n=$(journalctl -u $s --since today --no-pager -q 2>&1 | grep -ciE 'kil[l]|insufficient permissions')
  echo "  $s lines=$n"
  journalctl -u $s --since today --no-pager -q -o short-iso 2>&1 | grep -iE 'kil[l]|insufficient permissions' | tail -5 | cut -c1-220
done
say "VMSTAT oom_kill $(awk '/^oom_kill /{print $2}' /proc/vmstat)"
say "CG end"
