nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo "== now $(date -Iseconds)"
echo "== newest dirs in /mnt/disk1/thsxw"
ls -lt --time-style=long-iso /mnt/disk1/thsxw 2>&1 | head -15 | cut -c1-200
echo "== files changed since 12-13 20:00 under /mnt/disk1/thsxw (depth 4, newest 60)"
find /mnt/disk1/thsxw -maxdepth 4 -type f -newermt '2026-12-13 20:00' -printf '%TY-%Tm-%Td %TH:%TM %s %p\n' 2>/dev/null | sort | tail -60 | cut -c1-230
echo "== end"
