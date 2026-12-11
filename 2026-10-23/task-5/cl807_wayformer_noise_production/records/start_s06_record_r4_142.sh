#!/usr/bin/env bash
set -eu
root='/tmp3/thsxw_wf/cl807/s06_production_r4'
entry="$root/run_cl807_production_nas_r4.py"
release="$root/PRODUCTION_RELEASE_APPROVED_CL807_S06_NAS_r4.json"
release_sha='cb90f81867dcd0ed25e097a869b3cbc3d556e99702d1e512aad3893ce4227f23'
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
    print('CL807_S06_ATTACHED_COMPLETED',json.dumps(doc,sort_keys=True))
else:
    proc=Path('/proc')/str(doc['pid'])
    ticks=(proc/'stat').read_text().split(') ',1)[1].split()[19]
    command=[v.decode() for v in (proc/'cmdline').read_bytes().split(b'\0') if v]
    if ticks!=doc['pid_start_ticks'] or command!=doc['launcher_command']:raise ValueError('existing launcher identity differs')
    print('CL807_S06_ATTACHED_RUNNING',json.dumps(doc,sort_keys=True))
ATTACH
 exit 0
fi
printf '%s  %s\n' \
 'a0df1c7ce9d6ea7b7053e6f79dee9f40e4bb9a28d43d8d9bb3d12385ae91a25c' "$entry" \
 '4ad6e0452aacd8f3a5121f2e8c836d312cf8c8f6269d02c12160e9a71d498ce1' "$root/cl807_mtr_record_r4.py" \
 'e3cf1d70eba7fe1657050ec7fb4dc52ffba72e52814edbf3a28422654e3995b1' "$root/cl807_nas_input_r1.py" \
 '830217cda859eca08658a62ab200aaa15c2701d384f15600ccb39e86e62b3c78' "$root/MTR_WATCH_BINDING_S06_RECORD_r4.json" \
 'c49c30aa304f999e9ec3654338dce94a30934890e1e61433eb86b261fdc23073' "$root/AUTHORITY_CL807_S06_RECORD_ONLY_r2.md" \
 "$release_sha" "$release" | sha256sum -c
export CUDA_VISIBLE_DEVICES='MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
export CUBLAS_WORKSPACE_CONFIG=':4096:8' CUDA_DEVICE_ORDER='PCI_BUS_ID' PYTHONHASHSEED='20261006' PYTHONBREAKPOINT='0'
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
protected=control.load_control(doc['training_control']);control.identity(protected)
for proc in Path('/proc').iterdir():
    if not proc.name.isdigit():continue
    try:
        if proc.stat().st_uid==os.getuid():
            raw=(proc/'cmdline').read_bytes()
            if (str(root.parent).encode()+b'/') in raw and b'run_cl807_production' in raw and b'\x00parent\x00' in raw:
                raise ValueError('another production parent exists')
    except (FileNotFoundError,ProcessLookupError,PermissionError):continue
print('CL807_S06_SUBMISSION_PREFLIGHT_PASS',flush=True)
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
' cl807_s06_record "$entry" "$release" "$release_sha" "$trace" </dev/null > "$trace/stdout.txt" 2> "$trace/stderr.txt" &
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
    cuda_visible=os.environ['CUDA_VISIBLE_DEVICES'],stop_on_other_failure=True,scope='06_only')
with (Path(trace)/'launch.json').open('xb') as f:
    f.write((json.dumps(receipt,sort_keys=True,indent=2)+'\n').encode());f.flush();os.fsync(f.fileno())
print('CL807_S06_PRODUCTION_SUBMITTED',json.dumps(receipt,sort_keys=True),flush=True)
RECEIPT
