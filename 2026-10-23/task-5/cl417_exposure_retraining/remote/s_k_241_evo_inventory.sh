nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.total,utilization.gpu --format=csv,noheader
date -Iseconds
df -B1 /mnt/evo /home
echo "=== top-level entries under /mnt/evo (owner, size bytes)"
for d in /mnt/evo/*; do echo "$(stat -c %U "$d") $d"; done
echo "=== thsxw entries"
for d in /mnt/evo/thsxw/* /mnt/evo/thsxw/.[!.]*; do [ -e "$d" ] || continue; echo "$(stat -c '%U %y' "$d" | cut -c1-30) $(du -sxb "$d" 2>/dev/null | cut -f1) $d"; done
echo "=== second level of big thsxw dirs"
for d in /mnt/evo/thsxw/*/; do s=$(du -sxb "$d" 2>/dev/null | cut -f1); if [ "${s:-0}" -gt 20000000000 ]; then for e in "$d"*; do echo "  $(stat -c '%y' "$e" | cut -c1-16) $(du -sxb "$e" 2>/dev/null | cut -f1) $e"; done; fi; done
echo "=== evo paths open or used as cwd/exe by thsxw processes"
for p in $(pgrep -u thsxw); do for f in /proc/$p/cwd /proc/$p/exe /proc/$p/fd/*; do t=$(readlink "$f" 2>/dev/null); case "$t" in /mnt/evo/*) echo "$p $t";; esac; done; done | awk '{split($2,a,"/"); print a[2]"/"a[3]"/"a[4]"/"a[5]"/"a[6]}' | sort | uniq -c
echo "=== evo path strings in CL308 / CL286 / CL306 code and ctl (path strings only)"
for d in /home/thsxw/cl131/cl308_womd_noise_w1/code /home/thsxw/cl131/cl308_womd_noise_w1/ctl /home/thsxw/cl131/cl286_noise_controls_execution /home/thsxw/cl131/cl286_noise_controls_data /home/thsxw/cl131/cl286_rehearsal241_01 /home/thsxw/cl131/cl306*; do [ -d "$d" ] || continue; find "$d" -maxdepth 3 -type f -size -2M \( -name '*.py' -o -name '*.sh' -o -name '*.json' -o -name '*.txt' -o -name '*.toml' -o -name '*.yaml' \) -print0 2>/dev/null | xargs -0 grep -ohE '/mnt/evo/[A-Za-z0-9_./-]+' 2>/dev/null; done | awk -F/ '{print "/"$2"/"$3"/"$4"/"$5"/"$6}' | sort | uniq -c | sort -rn | head -40
ls -d /home/thsxw/cl131/cl306* /home/thsxw/cl131/cl3* 2>/dev/null | head -20
