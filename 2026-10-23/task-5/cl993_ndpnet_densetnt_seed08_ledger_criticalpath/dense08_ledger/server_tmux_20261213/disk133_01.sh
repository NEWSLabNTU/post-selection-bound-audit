nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
# Read-only: free space, sizes of this account's folders under /var/tmp, and the largest files written in the last 60 minutes.
date -Is; df -B1 --output=avail,size,target /var/tmp /mnt/p5plus
timeout 60 nice -n 10 du -sx -B1M /var/tmp/thsxw_* 2>/dev/null | sort -rn | head -15
echo "--- files written in the last 60 min, 50 MiB or more"
timeout 60 nice -n 10 find /var/tmp/thsxw_* -xdev -type f -mmin -60 -size +50M -printf '%TT %s %p\n' 2>/dev/null | sort | cut -c1-230 | tail -40
date -Is; df -B1 --output=avail /var/tmp | tail -1
