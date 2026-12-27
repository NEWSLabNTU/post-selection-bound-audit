set -eu
cd /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
date -Is
nvidia-smi --query-gpu=uuid,memory.free,utilization.gpu --format=csv
tmux list-panes -a -F '#S #{pane_pid} #{pane_dead}'|grep -E '^cl1180_n1 |^cl1187_switch |^cl06_parallel_n2 ' || :
for f in job_N1.log job_N2_06.log parallel06_01/takeover.log; do
 echo "== $f"
 if test -f "$f";then tail -10 "$f"|cut -c1-320;fi
done
for arm in N1 N2;do
 echo "$arm";find done -name "${arm}_20261006_*" |wc -l
 f=$(ls -t runs/${arm}_20261006_*/timing.jsonl 2>/dev/null|head -1)
 if [ -n "$f" ];then stat -c '%n %y %s' "$f";grep -c window_setup "$f" || :;fi
done
if [ -e switch_n2_06/START_OK ];then
 f=$(cat switch_n2_06/START_OK)
 case "$f" in "$PWD"/switch_n2_06/start_[0-9]*)
 sha256sum "$f/two.json"
 python3 -IB - "$f/two.json" <<'PY'
import json,sys
v=json.load(open(sys.argv[1]))
print({k:v.get(k) for k in ['seed','product','rows','windows','gate','identity_failed','keys_failed','values_failed','exit']})
PY
 esac
fi
date -Is
