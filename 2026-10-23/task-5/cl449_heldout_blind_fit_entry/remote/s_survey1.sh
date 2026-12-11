date -Iseconds; uptime; nproc; free -g | head -2
nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader | head -20
df -h /home /mnt/evo 2>/dev/null
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
$PY -c "import sys,numpy,torch,h5py;print(sys.version.split()[0],numpy.__version__,torch.__version__,torch.version.cuda,h5py.__version__)"
which ionice nice setsid timeout
B=/home/thsxw/cl131
ls -d $B/cl44* $B/cl43* 2>/dev/null
for s in 20261006 20261007 20261008; do L=$B/formal_s$s/ledger; echo "== $s"; sha256sum $L/HEADER.json $L/LEDGER.jsonl; wc -l < $L/LEDGER.jsonl; du -sh --apparent-size $L/w 2>/dev/null; ls $L | head; done
C=$B/formal_s20261007/cache_v2; ls $C | head; sha256sum $C/HEADER.json $C/WINDOWS.jsonl; wc -l < $C/WINDOWS.jsonl; du -sh --apparent-size $C 2>/dev/null
F=$B/policy_pipeline_v1_0/features; ls -la $F; sha256sum $F/MANIFEST.json
ls -la $B/policy_pipeline_v1_2_cl224/supp01/code $B/policy_pipeline_v1_2_cl224/supp01/code/cl162 $B/policy_pipeline_v1_2_cl224/supp01/code/inputs 2>/dev/null
sha256sum $B/policy_pipeline_v1_2_cl224/supp01/code/cl162/*.py
ls -la $B/formal_s20261007/code $B/formal_s20261007/code/cl131 2>/dev/null | head -40
ls -la $B/cl259_dirprior/v1 | head -40
find $B -maxdepth 3 -name folds.csv 2>/dev/null | head
