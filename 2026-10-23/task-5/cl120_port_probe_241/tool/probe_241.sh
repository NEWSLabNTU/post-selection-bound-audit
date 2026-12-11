#!/usr/bin/env bash
# CL120 port probe on 10.4.42.241. Read-only: inspects the copied environment/source/data for absolute-path dependencies
# and checks imports (python -B: no .pyc written). Writes nothing on the server. No GPU memory is allocated.
set -u
export LC_ALL=C
B=/mnt/evo/thsxw/unitraj_av2_v1
ENV=$B/env/miniforge3/envs/unitraj_cu128
PY=$ENV/bin/python
SP=$ENV/lib/python3.10/site-packages
SRC=$B/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
R1=$B/data/h5_trainorder/train-s02-batch-0001-autobot-full
sec() { echo; echo "=== $1"; }
sec "gpu (checked first)"; nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv 2>&1; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv 2>&1
sec "host"; hostname; date -Is; free -g | head -2
sec "editable_finders (MAPPING lines)"; for f in "$SP"/__editable___*_finder.py; do echo "--- $f"; grep -n -E "MAPPING|NAMESPACES|/mnt/" "$f" | head -20; done
sec "abs_paths_in_site_packages (*.pth, *.egg-link, direct_url.json mentioning /mnt/disk1)"; grep -l -r --include='*.pth' --include='*.egg-link' --include='direct_url.json' '/mnt/disk1' "$SP" 2>/dev/null | head -20
sec "shebang_sample"; head -1 "$ENV/bin/pip" 2>&1
sec "copied_tree"; ls "$B/repos" "$SRC" 2>&1 | head -40; ls "$SRC/unitraj" 2>&1 | head -30
sec "file_list.pkl of 0001 (structure, first 2 entries)"
cd /tmp && "$PY" -B -I - "$R1/file_list.pkl" <<'PY_EOF'
import pickle, sys
p = sys.argv[1]
with open(p, "rb") as f:
    obj = pickle.load(f)
print("type", type(obj).__name__, "len", len(obj) if hasattr(obj, "__len__") else "n/a")
items = list(obj.items())[:2] if isinstance(obj, dict) else list(obj)[:2]
for it in items:
    print(repr(it)[:600])
def walk(o, depth=0):
    if depth > 3: return 0
    if isinstance(o, str): return int(o.startswith("/mnt/"))
    if isinstance(o, dict): return sum(walk(k, depth+1) + walk(v, depth+1) for k, v in o.items())
    if isinstance(o, (list, tuple)): return sum(walk(v, depth+1) for v in o)
    return 0
print("strings_starting_with_/mnt/ (first 1000 entries):", walk(dict(list(obj.items())[:1000]) if isinstance(obj, dict) else list(obj)[:1000]))
PY_EOF
sec "unitraj path handling (grep in copied source)"; grep -n -E "h5_path|file_list|cache_path|_get_file|h5py.File|data_path|os.path.join" "$SRC/unitraj/datasets/base_dataset.py" 2>&1 | head -60
sec "train entry / CL107 job: absolute paths"; ls "$B/code/task_CL107_formal_v3" 2>&1 | head -40; grep -c '/mnt/disk1' "$B/code/task_CL107_formal_v3/job_payload.json" 2>&1; grep -l -r '/mnt/disk1' "$B/code/task_CL107_formal_v3" --include='*.py' 2>/dev/null | head -20
sec "import test 1: torch (no GPU memory allocated)"
cd /tmp && "$PY" -B -I -c "import torch, sys; print('torch', torch.__version__, 'cuda', torch.version.cuda); print('cuda_available', torch.cuda.is_available()); print('device_count', torch.cuda.device_count())" < /dev/null 2>&1 | tail -8
sec "import test 2: metadrive / scenarionet with default site (editable finders)"
cd /tmp && "$PY" -B -I -c "
for m in ('metadrive','scenarionet'):
    try:
        mod=__import__(m); print(m, 'OK', getattr(mod,'__file__',None))
    except Exception as e:
        print(m, 'FAIL', repr(e)[:300])
" < /dev/null 2>&1 | tail -6
sec "import test 3: same with PYTHONPATH pointing at the copied repos and UniTraj source"
cd /tmp && PYTHONPATH="$B/repos/MetaDrive:$B/repos/ScenarioNet:$SRC" "$PY" -B -s -c "
import importlib
for m in ('metadrive','scenarionet','unitraj','unitraj.datasets.base_dataset','unitraj.models'):
    try:
        mod=importlib.import_module(m); print(m, 'OK', getattr(mod,'__file__',None))
    except Exception as e:
        print(m, 'FAIL', repr(e)[:400])
" < /dev/null 2>&1 | tail -12
sec "evo_df"; df -B1 /mnt/evo
sec "end"
