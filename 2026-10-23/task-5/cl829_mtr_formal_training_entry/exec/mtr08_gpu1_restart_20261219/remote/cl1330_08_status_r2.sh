nvidia-smi --query-gpu=index,uuid,name,memory.used,utilization.gpu --format=csv,noheader
set -eu
date -Is
R=/tmp3/thsxw_mtr_formal
B=$R/mtr08_gpu1_20261219
A=cl829-mtr-nuplan-s20261008-a0002
K=$R/control/cl829-mtr-nuplan-s20261008-gpu1
O=$R/runs/$A
N=/home/thsxw/labdrive_home/mtr_formal/nuplan/20261008/a0002
sha256sum "$K/MTR_NUPLAN_S20261008_A0002.json"
cat "$B/state_chain/CHAIN_DONE.json"
tail -n 3 "$B/state_resume/watch.log"
for f in "$B/state_resume/WATCH_DONE.json" "$K/runner-$A/terminal.json" "$O"/runs/*/run_end_record.json; do
 if test -f "$f"; then head -c 700 "$f"; echo; else echo "absent $f"; fi
done
for f in "$O"/runs/*/step_log_rank0.jsonl; do
 stat -c '%y %n' "$f"
 tail -n 1 "$f" | cut -c1-110
done
if test -f "$O/RUN_LINEAGE.jsonl"; then awk '/checkpoint_complete/{n++;last=$0} END{print "complete",n+0,substr(last,1,450)}' "$O/RUN_LINEAGE.jsonl"; fi
for f in "$O"/checkpoints/epoch=*.ckpt; do
 if test -f "$f"; then
 n=$(basename "$f")
 stat -c '%s %n' "$f" "$N/$n.replica"
 sha256sum "$f.tensor_digests.json" "$N/$n.replica.tensor_digests.json"
 fi
done
date -Is