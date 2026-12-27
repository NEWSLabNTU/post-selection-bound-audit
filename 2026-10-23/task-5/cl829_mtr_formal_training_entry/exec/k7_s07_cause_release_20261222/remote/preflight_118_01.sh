nvidia-smi --query-gpu=index,uuid,name,driver_version,memory.free,memory.used,utilization.gpu --format=csv,noheader
date -Is
hostname; id -un
echo "== compute apps"
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
E=/home/thsxw/mtr_eval_118_20261212
P=$E/prod_r1
echo "== site code"
for f in $P/diag_64k7/diag_float64_r3.py $P/diag_64k7/diag_map_selection_r2.py $P/diag_64k7/judge_float64_r2.py $P/tools/ledger_4090_r2.py $P/tools/ledger_4090_s07_pc.py $P/tools/compare_ledgers.py $P/jobs/checks_gpu1_s07/gpu1_originals_s07.json $P/payload/EVAL_07_118_GPU1.json $E/payload/WEIGHTS_07_E40.json $E/payload/A1_DERIVED_FROM_06_SEED07.json $E/tools/formal_model_118.py $E/tree/label_free_entry/throughput/entry_tp.py $E/tree/label_free_entry/throughput/mtr_adapter_tp.py /home/thsxw/cl820/cl823/src/unitraj/models/mtr/MTR.py; do
  if [ -f "$f" ]; then sha256sum "$f"; else echo "ABSENT $f"; fi
done
echo "== names"
ls -ld $P/diag_* 
[ -e $P/diag_64k7_s07_a01 ] && echo "TARGET EXISTS" || echo "target free"
ls -l --time-style=long-iso $P/log/checks_gpu1_s07
echo "== S004 folder, names only"
ls -l --time-style=long-iso /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_originals_s07 | head -8
echo "== own processes"
ps -u thsxw -o pid,etime,rss,args --sort=-rss | cut -c1-190 | head -20
echo "== room"
df -h $P | tail -1
free -g | head -2
for c in setsid nohup tmux timeout; do command -v $c || echo "no $c"; done
echo PREFLIGHT_END
