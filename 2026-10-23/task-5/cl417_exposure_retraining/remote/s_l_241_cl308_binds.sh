nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Iseconds
for p in $(pgrep -u thsxw bwrap); do echo "== bwrap $p"; tr '\0' '\n' < /proc/$p/cmdline | grep -nE '^/mnt/evo|^/home|bind' | paste - - - 2>/dev/null | grep -i evo | head -30; done
echo "=== CL308/CL307 references to womd_train (path strings, code/ctl only)"
grep -rhoE '(womd_train|cache_v2|converted_v2|womd_probe)[A-Za-z0-9_./-]*' /home/thsxw/cl131/cl308_womd_noise_w1/code /home/thsxw/cl131/cl308_womd_noise_w1/ctl /home/thsxw/cl131/cl307_womd_recompute 2>/dev/null --include='*.py' --include='*.sh' --include='*.json' --include='*.txt' | sort | uniq -c | sort -rn | head -20
echo "=== recent access to womd_train subdirs (atime/mtime of a sample of files)"
for d in cache_v2 converted_v2 raw repilot_a cl208_logs cl211_logs cl268_trbias; do f=$(find /mnt/evo/thsxw/womd_train/$d -type f 2>/dev/null | head -1); echo "$d nfiles=$(find /mnt/evo/thsxw/womd_train/$d -type f | wc -l) sample=$(stat -c '%x | %y' "$f" 2>/dev/null)"; done
f=$(find /mnt/evo/thsxw/womd_probe -type f | head -1); echo "womd_probe nfiles=$(find /mnt/evo/thsxw/womd_probe -type f | wc -l) sample=$(stat -c '%x | %y' "$f")"
findmnt -o TARGET,OPTIONS /mnt/evo
df -B1 /mnt/evo | tail -1
