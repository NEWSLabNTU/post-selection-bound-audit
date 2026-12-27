nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# my own stray search from peek_select.sh (empty path variable): identify it, see where it stands, end only that process
date -Is
for p in $(pgrep -u $(id -u) -x grep); do
  a=$(tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null)
  case "$a" in
    *'topk\|argsort\|\.sort(\|argmax\|argmin\|knn_batch --include=*.py'*)
      echo "MINE $p cwd=$(readlink /proc/$p/cwd) started=$(ps -o lstart= -p $p)"
      for f in /proc/$p/fd/*; do readlink $f; done | grep "^/" | grep -v "^/dev" | cut -c1-200
      kill -TERM $p && echo "ENDED $p" ;;
    *) echo "OTHER $p left alone" ;;
  esac
done
sleep 1
pgrep -u $(id -u) -a grep || echo NO_GREP_LEFT
echo STOP_END
