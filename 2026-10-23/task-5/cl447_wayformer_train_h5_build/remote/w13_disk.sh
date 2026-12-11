# CL447: is the HDD or the link behind a slow relay; read-only, 30 s of kernel counters and our own processes' I/O
nvidia-smi -L
date -Iseconds; uptime; cat /proc/pressure/io
S() { grep -w sda /proc/diskstats | awk '{print $4, $6, $8, $10, $13}'; }
P() { for p in /proc/[0-9]*; do [ "$(stat -c %U $p 2>/dev/null)" = thsxw ] || continue; r=$(awk '/^read_bytes/{r=$2} /^write_bytes/{w=$2} END{print r, w}' $p/io 2>/dev/null); [ -n "$r" ] && [ "$r" != " " ] && echo "${p#/proc/} $r"; done | LC_ALL=C sort; }
a=$(S); x=$(P)
sleep 30
b=$(S); y=$(P)
echo "$a $b" | awk '{printf "sda r/s=%.1f rMB/s=%.1f w/s=%.1f wMB/s=%.1f util=%.1f%%\n",($6-$1)/30,($7-$2)*512/30/1e6,($8-$3)/30,($9-$4)*512/30/1e6,($10-$5)/300}'
LC_ALL=C join <(echo "$x") <(echo "$y") | awk '{d=($4-$2)+($5-$3); if (d>0) print d, ($4-$2)/30e6, ($5-$3)/30e6, $1}' | sort -rn | head -7 | while read -r d r w p; do echo "rMB/s=$r wMB/s=$w pid=$p $(tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null | cut -c1-170)"; done
echo "=== lanes control"; ls -l /mnt/disk1/thsxw/cl447_wayformer_h5/runtime | grep -i "lanes\|stop_v3g\|LOCK"
date -Iseconds
