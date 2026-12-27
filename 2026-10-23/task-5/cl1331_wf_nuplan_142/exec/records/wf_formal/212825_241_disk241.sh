nvidia-smi -L >/dev/null
date '+NOW %F %T'
R=/home/thsxw/wf_nuplan_7b_241_a01
ps -p 2459773 -o pid,stat,etimes,wchan:22 --no-headers; echo "ORPHAN ABOVE"
grep -E ' sdb ' /proc/diskstats; sleep 5; grep -E ' sdb ' /proc/diskstats
cat /proc/loadavg; ps -eo stat,user:14,etimes,args | awk '$1 ~ /^D/' | cut -c1-150 | head -20
for f in s20261007/INDEX.json s20261008/INDEX.json s20261006/HEADER.json s20261006/INDEX.json; do s=$(date +%s); o=$(timeout 12 sha256sum $R/$f); echo "$f rc $? $(( $(date +%s)-s ))s $o"; done
ls -l $R/s2026100?/INDEX.json
dmesg 2>&1 | grep -iE 'sdb|I/O error|ata[0-9]' | tail -n 6
