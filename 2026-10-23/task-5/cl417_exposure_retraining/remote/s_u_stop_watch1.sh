date -Iseconds
W=/home/thsxw/cl417_exposure/ctl/watch
for p in $(pgrep -u thsxw -f "watch_241.py $W"); do
  if [ "$(stat -c %U /proc/$p)" = thsxw ] && tr '\0' ' ' < /proc/$p/cmdline | grep -q "$W/watch_241.py"; then echo "TERM watcher $p"; kill -TERM "$p"; fi
done
sleep 3
echo "left=$(pgrep -u thsxw -f "watch_241.py $W" | wc -l)"
python3 -c "import json; s=json.load(open('$W/state.json')); print('MY phase at stop:', s['my']['phase'])"
ls /home/thsxw/cl417_exposure/my 2>&1; nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
