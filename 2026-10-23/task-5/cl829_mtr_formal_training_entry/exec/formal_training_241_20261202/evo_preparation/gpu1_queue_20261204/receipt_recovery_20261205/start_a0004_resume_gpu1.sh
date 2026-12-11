set -euo pipefail
umask 077
nvidia-smi
root=/home/thsxw/mtr_formal_241
work="$root/formal_training_resume_20261205"
uuid=GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581
nvidia-smi -i "$uuid" --query-gpu=index,uuid,pci.bus_id,memory.total,memory.used,memory.free --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
ps -u thsxw -o pid,comm,pcpu --sort=-pcpu | sed -n '1,14p'
/usr/bin/python3 -I -S -B - <<'CL829_START_CHECK'
import hashlib, json, os, shutil
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241')
for seed,expected in ((20261006,'06dac04294b8150a48e2f1c6280fe6f1cee8ce1dfd2db1d62e4155368effa5f8'),):
    path=root/'evo_receipt_resume_20261205'/f'MTR_WOMD_S{seed}_RESUME.json'
    raw=path.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==expected
    doc=json.loads(raw)
    assert not Path(doc['fields']['output_dir']['value']).exists()
    assert shutil.disk_usage(root).free>=doc['fields']['formal_stage_cap_bytes']['value']
found=[]
for proc in Path('/proc').iterdir():
    if not proc.name.isdecimal() or int(proc.name)==os.getpid():
        continue
    try:
        if proc.stat().st_uid!=os.getuid():
            continue
        args=(proc/'cmdline').read_bytes().split(b'\0')
        cwd=os.readlink(proc/'cwd')
    except (FileNotFoundError,PermissionError,ProcessLookupError):
        continue
    if cwd==str(root) or cwd.startswith(str(root)+'/') or any(arg.startswith((str(root)+'/').encode()) for arg in args):
        found.append({'pid':int(proc.name),'cwd':cwd})
print('CL829_PRELAUNCH_OWN_PROCESSES',json.dumps(found))
assert not found
CL829_START_CHECK
snapshot=$(nvidia-smi -i "$uuid" --query-gpu=uuid,memory.free --format=csv,noheader,nounits)
free=$(printf '%s\n' "$snapshot" | awk -F ', ' -v id="$uuid" '$1==id {print $2}')
[[ "$free" =~ ^[0-9]+$ && "$free" -ge 22528 ]]
mkdir -m 700 -- "$work"
mkdir -m 700 -- "$work/s20261006"
run="$work/s20261006"
mkdir -m 700 -- "$run/home" "$run/tmp" "$run/cache"
set -o noclobber
cat > "$run/run.sh" <<'CL829_RUN_SEED'
set -uo pipefail
root=/home/thsxw/mtr_formal_241
run="$root/formal_training_resume_20261205/s20261006"
config="$root/evo_receipt_resume_20261205/MTR_WOMD_S20261006_RESUME.json"
entry="$root/evo_receipt_resume_20261205/entry_evo/entry_launcher.py"
/usr/bin/env -i PATH=/usr/local/cuda-12.8/bin:/usr/bin:/bin LD_LIBRARY_PATH=/usr/local/cuda-12.8/lib64 HOME="$run/home" TMPDIR="$run/tmp" TMP="$run/tmp" TEMP="$run/tmp" XDG_CACHE_HOME="$run/cache" XDG_CONFIG_HOME="$run/cache" XDG_DATA_HOME="$run/cache" MPLCONFIGDIR="$run/cache" TORCH_HOME="$run/cache" TORCH_EXTENSIONS_DIR="$run/cache" CUDA_CACHE_PATH="$run/cache" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled /home/thsxw/cl870_mtr_5090_short/venv/bin/python -I -S -B "$entry" --mode resume --resume-root-id cl829-mtr-womd-s20261006-a0003 --resume-checkpoint /home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261006-a0003/checkpoints/epoch=001-bafbf17cf9b164e91.ckpt --resume-sha256 fc8c0f314a8bc3ad66b6298306493ba2083936c0945d350b6a788498c9f05bbb --resume-run-id afbf17cf9b164e919071f93b55a9d370 --config "$config" --config-sha256 06dac04294b8150a48e2f1c6280fe6f1cee8ce1dfd2db1d62e4155368effa5f8 > "$run/stdout.txt" 2> "$run/stderr.txt"
rc=$?
/usr/bin/python3 -I -S -B - "$rc" "$run/exit.json" <<'CL829_EXIT'
import json,sys
from datetime import datetime,timezone
from pathlib import Path
with Path(sys.argv[2]).open('x',encoding='utf-8') as stream:
    json.dump({'exit_code':int(sys.argv[1]),'observed_utc':datetime.now(timezone.utc).isoformat()},stream,sort_keys=True)
CL829_EXIT
exit "$rc"
CL829_RUN_SEED
sha256sum "$run/run.sh"
nohup /usr/bin/bash --noprofile --norc "$run/run.sh" > "$run/runner_stdout.txt" 2> "$run/runner_stderr.txt" < /dev/null &
runner_pid=$!
/usr/bin/python3 -I -S -B - "$runner_pid" "$run" <<'CL829_STARTED'
import hashlib,json,sys
from datetime import datetime,timezone
from pathlib import Path
run=Path(sys.argv[2])
record={'runner_pid':int(sys.argv[1]),'run_script':str(run/'run.sh'),
        'run_script_sha256':hashlib.sha256((run/'run.sh').read_bytes()).hexdigest(),
        'config_sha256':'06dac04294b8150a48e2f1c6280fe6f1cee8ce1dfd2db1d62e4155368effa5f8',
        'run_identity':'cl829-mtr-womd-s20261006-a0004',
        'observed_utc':datetime.now(timezone.utc).isoformat()}
with (run/'launch.json').open('x',encoding='utf-8') as stream:
    json.dump(record,stream,indent=2,sort_keys=True)
print('CL829_FORMAL_LAUNCHED',json.dumps(record,sort_keys=True))
CL829_STARTED
