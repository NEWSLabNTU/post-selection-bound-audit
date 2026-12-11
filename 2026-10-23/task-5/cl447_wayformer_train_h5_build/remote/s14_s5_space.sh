# CL447 supplement 14: free space on 241's evo read several times, and which of our own processes write fastest; read-only
nvidia-smi -L
D() { echo "$(date -Iseconds) $(df -B1 --output=avail /mnt/evo | tail -1)"; }
W() { for p in /proc/[0-9]*; do [ "$(stat -c %U $p 2>/dev/null)" = thsxw ] || continue; b=$(awk '/^write_bytes/{print $2}' $p/io 2>/dev/null); [ -n "$b" ] && echo "${p#/proc/} $b"; done | sort; }
D
A=$(W)
sleep 30; D
sleep 30; D
B=$(W)
join <(echo "$A") <(echo "$B") | awk '{print $3-$2, $1}' | sort -rn | head -6 | while read -r d p; do echo "wrote_in_60s=$d pid=$p $(tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null | cut -c1-200)"; done
