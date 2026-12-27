# Read-only: how both certificate parts stand (shared coordination folder on the NAS, trigger logs), the registry of the login manager.
echo "PARTS $(date -Iseconds) $(hostname)"; R=/var/tmp/thsxw_mtr_womd08_139_20261212; [ -d /mnt/wd/thsxw ] || R=/var/tmp/thsxw_mtr_womd08_133_20261212
grep -hE '^(PART_|B_DONE|TRIG|GATE|MERGE|[0-9T:+-]+ )' $R/trig/s08.log $R/gate_a/*.log 2>/dev/null | cut -c1-260 | tail -n 14
C=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s08_certificate_coord_20261212; ls -la --time-style=full-iso $C | cut -c1-200 | tail -n 20
for f in $C/*; do [ -f "$f" ] && [ "$(stat -c %s "$f")" -lt 3000 ] && echo "FILE $(basename $f): $(head -c 600 "$f" | tr '\n' ' ')"; done
for q in A B; do f=$R/production/certificate_$q/PART_PROGRESS.jsonl; [ -f $f ] && { echo "PROGRESS $q lines $(wc -l < $f)"; tail -n 1 $f | cut -c1-300; }; done
busctl get-property org.freedesktop.login1 /org/freedesktop/login1 org.freedesktop.login1.Manager KillUserProcesses 2>&1 | sed 's/^/KILL_USER_PROCESSES /'
echo "NAS_MOUNT $(grep labdrive_home /proc/mounts | cut -c1-200)"; echo PARTS_END
