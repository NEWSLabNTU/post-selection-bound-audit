set -eu
cd /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
date -Is
tmux list-panes -a -F '#S #{pane_pid} #{pane_dead}'|grep -E '^cl1180_n1 |^cl1187_switch |^cl06_parallel_n2 ' || :
ps --ppid 2288322 -o pid,ppid,stat,time,comm
nvidia-smi --query-compute-apps=pid,used_memory --format=csv
grep -E 'START_CHECK|START_FORWARD|WAIT_CARD|PARALLEL_END|RETIRED|SWITCH_START|VERIFIED' parallel06_01/takeover.log
if test -e job_N2_06.log; then tail -6 job_N2_06.log|cut -c1-250; fi
for f in switch_n2_06/start_*/two_a*/timing.jsonl runs/N1_20261006_s32_*/timing.jsonl runs/N2_20261006_s00_*/timing.jsonl;do
 if test -f "$f";then stat -c '%n %s %y' "$f"; grep -c window_setup "$f" || :;fi
done
for f in switch_n2_06/start_*/two.json;do
 if test -f "$f";then sha256sum "$f";cat "$f";echo;fi
done
date -Is
