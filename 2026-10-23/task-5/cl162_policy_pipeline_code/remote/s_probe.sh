nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
nvidia-smi --query-gpu=index,pci.bus_id,name,memory.used,memory.total,utilization.gpu --format=csv,noheader
date -Iseconds
nproc; free -g | head -2; uptime
df -B1 /home/thsxw/cl131 | tail -1
test -e /home/thsxw/cl131/policy_pipeline_v1_0 && echo "EXISTS policy_pipeline_v1_0" || echo "absent policy_pipeline_v1_0"
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
$PY -B -c "import torch, numpy, sys; print('torch', torch.__version__, 'cuda', torch.version.cuda, 'numpy', numpy.__version__, sys.version.split()[0]); print('threads', torch.get_num_threads())" < /dev/null
C=/home/thsxw/cl131/formal_s20261007/cache_v2
sha256sum $C/HEADER.json
ls $C | head; head -c 600 $C/WINDOWS.jsonl; echo
M=$(head -1 $C/WINDOWS.jsonl | $PY -c "import json,sys; print(json.loads(sys.stdin.read())['meta_file'])")
$PY -c "import json; d=json.load(open('$C/$M')); print(sorted(d.keys())); print({k:d[k] for k in d if k not in ('slot_ids','cand_ids')})" < /dev/null | cut -c1-1500
ls -la /home/thsxw/cl131/policy_features_v0_1/code/inputs/
head -2 /home/thsxw/cl131/policy_features_v0_1/code/inputs/development_v2_full_recordings.csv
ps -eo pid,user,etime,args | grep -E "python|mps" | grep -v grep | cut -c1-160
echo === end
