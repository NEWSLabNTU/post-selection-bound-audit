#!/usr/bin/env bash
set -eu
root='/tmp3/thsxw_wf/cl807/s08_production_prep_r1'
entry="$root/run_cl807_production_nas_r4.py"
release="$root/PRODUCTION_RELEASE_APPROVED_CL807_S08_r1.json"
release_sha='adcfc9940f15f18a561f1e531750459dd0abc7fd1f797fcbd3ee3a1c835ffbc2'
trace="$root/production_exec_01"
nvidia-smi -L
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
if test -d "$trace"; then
 /usr/bin/python3 -I -S -B - "$trace" "$release_sha" <<'ATTACH'
from hashlib import sha256
import json,sys
from pathlib import Path
trace=Path(sys.argv[1]);doc=json.loads((trace/'launch.json').read_bytes())
if doc['release_sha256']!=sys.argv[2]:raise ValueError('existing submission release differs')
if (trace/'exit.txt').is_file():
    rc=int((trace/'exit.txt').read_text())
    if rc:raise ValueError('existing production stopped, rc='+str(rc))
    print('CL807_S08_ATTACHED_COMPLETED',json.dumps(doc,sort_keys=True))
else:
    proc=Path('/proc')/str(doc['pid'])
    ticks=(proc/'stat').read_text().split(') ',1)[1].split()[19]
    command=[v.decode() for v in (proc/'cmdline').read_bytes().split(b'\0') if v]
    if ticks!=doc['pid_start_ticks'] or command!=doc['launcher_command']:raise ValueError('existing launcher identity differs')
    print('CL807_S08_ATTACHED_RUNNING',json.dumps(doc,sort_keys=True))
ATTACH
 exit 0
fi
printf '%s  %s\n' \
 '5bfba2c2e961f794bff8d90d86496081f15468511c5feefac5d325a8012244ab' "$entry" \
 '80f5407c5e240a9a023a9094f94c89a9da854fbbd203d2bee684f228bef7d6d4' "$root/cl807_mtr_record_r4.py" \
 'e06b729e85b7e1e59358a9bb65de943df808d1ab0c2e5cd0335bb8ccb69d0fbb' "$root/cl807_nas_input_r1.py" \
 '9f2892e59f8a17b930d5cb3c9459fa0b604ad6f2e97581657da33e2eb5510788' "$root/MTR_WATCH_BINDING_S08_RECORD_r1.json" \
 'ea17872ed0a93fc01abe2dd2336a666fea18cf8f4c978f99421339fb880628fb' "$root/APPROVAL_RECORD_CL807_S08_RELEASE_R1.txt" \
 "$release_sha" "$release" | sha256sum -c
export CUDA_VISIBLE_DEVICES='MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
export CUBLAS_WORKSPACE_CONFIG=':4096:8' CUDA_DEVICE_ORDER='PCI_BUS_ID' PYTHONHASHSEED='20261008' PYTHONBREAKPOINT='0'
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
/usr/bin/python3 -I -S -B - "$root" "$release" <<'PREFLIGHT'
from pathlib import Path
from shutil import disk_usage
import json,os,sys
root=Path(sys.argv[1]);doc=json.loads(Path(sys.argv[2]).read_bytes())
sys.path.insert(0,str(root));import cl807_mtr_record_r4 as control
control.kernels()['gpu0_admission'](__import__('subprocess').check_output(['nvidia-smi','-L'],text=True),
    __import__('subprocess').check_output(['nvidia-smi','--query-compute-apps=gpu_uuid,pid','--format=csv,noheader'],text=True),os.environ['CUDA_VISIBLE_DEVICES'])
if disk_usage(root).free-141615557121<10**12:raise ValueError('projected local output violates existing space reserve')
target=Path(doc['destination'])
if target.exists():raise ValueError('existing formal output without this launcher receipt; attach identity must be resolved')
protected=control.load_control(doc['training_control']);_,mtr_end=control.unless_ended(protected,lambda:control.identity(protected));print('CL807_S08_PREFLIGHT_MTR',json.dumps(dict(identity_checked=mtr_end is None,mtr_end=mtr_end),sort_keys=True),flush=True)
for proc in Path('/proc').iterdir():
    if not proc.name.isdigit():continue
    try:
        if proc.stat().st_uid==os.getuid():
            raw=(proc/'cmdline').read_bytes()
            if (str(root.parent).encode()+b'/') in raw and b'run_cl807_production' in raw and b'\x00parent\x00' in raw:
                raise ValueError('another production parent exists')
    except (FileNotFoundError,ProcessLookupError,PermissionError):continue
print('CL807_S08_SUBMISSION_PREFLIGHT_PASS',flush=True)
PREFLIGHT
mkdir "$trace"
mkdir "$trace/tmp" "$trace/cache"
export TMPDIR="$trace/tmp" TEMP="$trace/tmp" TMP="$trace/tmp"
export XDG_CACHE_HOME="$trace/cache" TORCH_HOME="$trace/cache/torch" MPLCONFIGDIR="$trace/cache/matplotlib" CUDA_CACHE_PATH="$trace/cache/cuda"
cd "$trace"
nohup /usr/bin/bash --noprofile --norc -c '
 /home/thsxw/cl464/venv310/bin/python -B "$1" "$2" "$3" parent
 rc=$?
 printf "%s\n" "$rc" > "$4/exit.txt"
 exit "$rc"
' cl807_s08_record "$entry" "$release" "$release_sha" "$trace" </dev/null > "$trace/stdout.txt" 2> "$trace/stderr.txt" &
pid=$!
printf '%s\n' "$pid" > "$trace/pid.txt"
/usr/bin/python3 -I -S -B - "$pid" "$entry" "$release" "$release_sha" "$trace" <<'RECEIPT'
from datetime import datetime
from hashlib import sha256
import json,os,sys
from pathlib import Path
pid,entry,release,want,trace=sys.argv[1:];root=Path(entry).parent;proc=Path('/proc')/pid
doc=json.loads(Path(release).read_bytes())
receipt=dict(pid=int(pid),pid_start_ticks=(proc/'stat').read_text().split(') ',1)[1].split()[19],
    launcher_command=[v.decode() for v in (proc/'cmdline').read_bytes().split(b'\0') if v],
    at=datetime.now().astimezone().isoformat(timespec='milliseconds'),entry=entry,entry_sha256=sha256(Path(entry).read_bytes()).hexdigest(),
    release=release,release_sha256=want,approval_record_sha256=doc['approval_record_sha256'],
    module_sha256=doc['training_control']['module_sha256'],training_binding_sha256=doc['training_control']['binding_sha256'],
    NAS_binding_sha256=doc['nas_input']['binding_sha256'],mtr_excess_action=doc['mtr_excess_action'],
    destination=doc['destination'],seed=doc['seed'],shares=len(doc['shares']),
    child_command=['/home/thsxw/cl464/venv310/bin/python','-B',entry,release,want,'parent'],
    cuda_visible=os.environ['CUDA_VISIBLE_DEVICES'],stop_on_other_failure=True,scope='08_only')
with (Path(trace)/'launch.json').open('xb') as f:
    f.write((json.dumps(receipt,sort_keys=True,indent=2)+'\n').encode());f.flush();os.fsync(f.fileno())
print('CL807_S08_PRODUCTION_SUBMITTED',json.dumps(receipt,sort_keys=True),flush=True)
RECEIPT
