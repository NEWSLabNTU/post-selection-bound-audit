nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'
echo "== my processes: command line or working folder in a folder of mine"
for d in /proc/[0-9]*; do
  p=${d#/proc/}
  [ -r $d/cmdline ] || continue
  c=$(tr '\0' ' ' < $d/cmdline 2>/dev/null); w=$(readlink $d/cwd 2>/dev/null)
  case "$c $w" in *cl1341*|*mtr_womd_label_free*|*mtr_womd_first_read*) ;; *) continue;; esac
  [ "$p" = "$$" ] && continue
  echo "$p ppid $(ps -o ppid= -p $p | tr -d ' ') threads $(ls $d/task 2>/dev/null | wc -l) cores $(taskset -cp $p 2>/dev/null | sed 's/.*: //') running $(ps -o etime= -p $p | tr -d ' ') cwd $w | $(echo "$c" | cut -c1-230)"
done
