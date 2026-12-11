nvidia-smi
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
cd /home/thsxw/wf_train
R=$(/home/thsxw/cl464/venv310/bin/python -c "import json;d=json.load(open('daemon_state.json'));print(len(d['runs']), d['prepared'])")
T=$(pgrep -fc '[t]rain_entry.py' || true)
echo "runs,prepared=$R train_entry_procs=$T sums=$(test -e /tmp3/thsxw_wf/repack/lzf/SHA256SUMS_LZF.txt && echo yes || echo no)"
tail -2 logs/formal_daemon.log
case "$R" in 0\ False) ;; *) echo "REFUSE: daemon state not idle"; exit 3;; esac
[ "$T" = "0" ] || { echo "REFUSE: training running"; exit 3; }
p=$(pgrep -f '[t]ools/formal_daemon.py'); echo "stopping launch daemon pid=$p for the DDP test"
kill -TERM "$p"
for i in 1 2 3 4 5 6 7 8 9 10; do test -d /proc/$p || break; sleep 1; done
test -d /proc/$p && echo "still alive" || echo "launch daemon stopped $(date -Iseconds)"
echo "--- stopped for CL471 supplement 03 DDP test $(date -Iseconds)" >> logs/formal_daemon.log
U=/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj
echo "=== norm layers"; grep -nE "Norm|norm\(" $U/models/wayformer/wayformer.py $U/models/wayformer/wayformer_utils.py $U/models/base_model/base_model.py | cut -c1-200
echo "=== loss reduction"; grep -nE "mean\(|sum\(|reduction|/ *batch|\.mean" $U/models/wayformer/wayformer.py | cut -c1-200
/home/thsxw/cl464/venv310/bin/python -c "import pytorch_lightning as pl, torch; print(pl.__version__, torch.__version__, torch.cuda.nccl.version())"
