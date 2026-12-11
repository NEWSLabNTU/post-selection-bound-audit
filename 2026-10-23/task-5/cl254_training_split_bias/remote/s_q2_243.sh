date -Iseconds; hostname
B=/mnt/disk1/thsxw/unitraj_av2_v1
echo "--- h5_trainorder listing"
ls $B/data/h5_trainorder
ls -la $B/data/h5_trainorder/train-s02-batch-0001-autobot-full | head -20
du -sh $B/data/h5_trainorder 2>/dev/null
echo "--- seed-1 payload / formal dirs"
ls $B/runtime | head -80
ls -la $B/runtime/task_CL107_formal_v3 $B/runtime/task_CL107_formal_v3/formal-s20261006-v3 2>&1 | head -40
nice -n 19 ionice -c2 -n7 find $B/runtime/task_CL107_formal_v3 $B/code -maxdepth 4 \( -name '*payload*' -o -name '*roots*' -o -name 'RUN_LINEAGE*' -o -name '*.json' \) 2>/dev/null | grep -i -E 'payload|root|lineage|CL107|formal' | head -40
ls $B/code | head -80
echo "--- backup dir"
ls -la $B/backup/nuplan_formal_ckpt_2026-11-17 $B/backup/nuplan_formal_ckpt_2026-11-17/s20261006 | head -40
echo "--- env"
PY=$B/env/miniforge3/envs/unitraj_cu128/bin/python
$PY -c "import sys, torch, numpy, h5py; print(sys.version); print('torch', torch.__version__, 'cuda', torch.version.cuda, 'cudnn', torch.backends.cudnn.version(), 'numpy', numpy.__version__, 'h5py', h5py.__version__)"
$PY -c "import omegaconf; print('omegaconf', omegaconf.__version__)"
cd $B/repos/UniTraj && sha256sum unitraj/models/autobot/autobot.py unitraj/models/base_model/base_model.py unitraj/datasets/common_utils.py unitraj/configs/config.yaml unitraj/configs/method/autobot.yaml
lscpu | grep -E 'Model name|Flags' | cut -c1-200 | head -2
