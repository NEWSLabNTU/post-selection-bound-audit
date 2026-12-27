# Research 11, read-only: is HP07-a05 still running. Marker names, sizes, times and process counts only.
set -u
D=/home/thsxw/KEYAN11_HP07_A05_ORDER29
H=/home/thsxw/cl131/cl1005_multiobj/heldout/pair1303_a05
date -Is
n=0; for p in 967979 967988 971793; do [ -d /proc/$p ] && n=$((n+1)); done
k=$(pgrep -u "$(id -u)" -fc 'HP07-a05' || true)
for f in "$D/outer.exit" "$H/HP07-a05.exit" "$H/HP07-a05/stop" "$H/HP07-a05/admin.closed" "$H/HP07-a05/pending.pc"; do [ -e "$f" ] && echo "MARK $(basename "$f") $(stat -c '%y %s' "$f")"; done
for s in 20261006 20261007 20261008; do
  [ -e "$H/HP07-a05.lease$s" ] && echo "SEED $s lease $(stat -c %y "$H/HP07-a05.lease$s" | cut -c1-19) records $(( $(stat -c %s "$H/HP07-a05/$s.idx" 2>/dev/null || echo 0) / 48 ))"
done
ls "$H/HP07-a05" 2>/dev/null | grep -E 'fault|wait|split' | sed 's/^/ODD /'
awk '/MemAvailable/{printf "MEM_AVAILABLE_GIB %.2f\n",$2/1048576}' /proc/meminfo
[ -f /home/thsxw/cl788/wfpdiff_cuda_wait/wait.log ] && tail -1 /home/thsxw/cl788/wfpdiff_cuda_wait/wait.log | cut -c1-200
if [ -e "$D/outer.exit" ] || [ -e "$H/HP07-a05/stop" ] || [ "$n" -lt 3 ]; then echo "A05 ENDED_OR_ODD named=$n matching=$k"; else echo "A05 RUNNING named=$n matching=$k"; fi
