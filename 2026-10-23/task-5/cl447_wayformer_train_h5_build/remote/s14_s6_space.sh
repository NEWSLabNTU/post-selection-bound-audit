# CL447 supplement 14: is the fall of evo's free space continuing; whose top-level directory; read-only
nvidia-smi -L
X='confirm|seal|truth|womd|waymo'
ls -l /mnt/evo | grep -v -i -E "$X"
for i in $(seq 1 7); do echo "$(date -Iseconds) $(df -B1 --output=avail /mnt/evo | tail -1)"; [ $i = 7 ] || sleep 30; done
echo "=== our processes with files open for writing on evo (names with protected words are only counted)"
for p in /proc/[0-9]*; do [ "$(stat -c %U $p 2>/dev/null)" = thsxw ] || continue
  for f in $p/fd/*; do t=$(readlink $f 2>/dev/null); case "$t" in /mnt/evo/*) ;; *) continue ;; esac
    fl=$(awk '/^flags/{print $2}' $p/fdinfo/${f##*/} 2>/dev/null); [ -n "$fl" ] && [ $(( 0$fl & 3 )) != 0 ] || continue
    if echo "$t" | grep -q -i -E "$X"; then echo "pid=${p#/proc/} size=$(stat -L -c %s $f 2>/dev/null) (name withheld)"; else echo "pid=${p#/proc/} size=$(stat -L -c %s $f 2>/dev/null) $t"; fi
  done
done
true
