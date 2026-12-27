nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read only: is my stray search from peek_select.sh still there, and which directory does it hold open now
date -Is
for p in $(pgrep -u $(id -u) -x grep); do
  echo "GREP $p ppid=$(ps -o ppid= -p $p) started=$(ps -o lstart= -p $p) state=$(ps -o stat= -p $p) cwd=$(readlink /proc/$p/cwd)"
  tr '\0' ' ' < /proc/$p/cmdline | cut -c1-200; echo
  for f in /proc/$p/fd/*; do echo "$(basename $f) $(readlink $f)"; done | cut -c1-240
done
echo WHERE_END
