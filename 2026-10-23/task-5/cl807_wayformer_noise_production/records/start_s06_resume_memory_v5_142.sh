#!/usr/bin/env bash
set -eu
root='/tmp3/thsxw_wf/cl807/s06_resume_memory_v5'
entry="$root/run_cl807_resume_memory_v5.py"
release="$root/CONTINUATION_S06_MIG_MEMORY_v5.json"
release_sha='232c09b5b4be26bda3c55224098b473e39154f1a0d74331dba3060c5613265be'
trace="$root/attempt01"
printf '%s  %s\n' \
 '951e6420381ad4543abee485a12e5db9d4ec3e1c76979375ee984ed4f93f81c1' "$entry" \
 'a860b81ad397c711f30708a230b48af37053edb770c8ca3c6692e97150a79449' "$root/cl807_mig_memory_admission_v5.py" \
 "$release_sha" "$release" \
 '4bf233f648d0b40872379061fc62cdc2308b5516fd36bb9029ef63921ba04b1b' "$root/INCOMING_S06_MEMORY_ADMISSION_AUTHORIZATION.txt" | sha256sum -c
test ! -e "$trace"
mkdir "$trace"
mkdir "$trace/tmp" "$trace/cache"
export CUDA_VISIBLE_DEVICES='MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
export CUBLAS_WORKSPACE_CONFIG=':4096:8' CUDA_DEVICE_ORDER='PCI_BUS_ID' PYTHONHASHSEED='20261006' PYTHONBREAKPOINT='0'
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export TMPDIR="$trace/tmp" TEMP="$trace/tmp" TMP="$trace/tmp"
export XDG_CACHE_HOME="$trace/cache" TORCH_HOME="$trace/cache/torch" MPLCONFIGDIR="$trace/cache/matplotlib" CUDA_CACHE_PATH="$trace/cache/cuda"
cd "$trace"
nohup /usr/bin/bash --noprofile --norc -c '
 for share in "N1b 0 S" "N1b 1 R" "N1b 1 S" "N1b 2 R" "N1b 2 S" "N1b 3 R" "N1b 3 S" "N2 0 R" "N2 0 S" "N2 1 R" "N2 1 S"; do
  read -r method amplitude version <<< "$share"
  /home/thsxw/cl464/venv310/bin/python -B "$1" "$2" "$3" share "$method" "$amplitude" "$version"
  rc=$?
  printf "%s\n" "$rc" > "$4/${method}_a${amplitude}_${version}_exit.txt"
  if test "$rc" -ne 0; then printf "%s\n" "$rc" > "$4/exit.txt"; exit "$rc"; fi
 done
 /home/thsxw/cl464/venv310/bin/python -B "$1" "$2" "$3" manifest
 rc=$?
 printf "%s\n" "$rc" > "$4/manifest_exit.txt"
 printf "%s\n" "$rc" > "$4/exit.txt"
 exit "$rc"
' cl807_resume_memory_v5 "$entry" "$release" "$release_sha" "$trace" </dev/null > "$trace/stdout.txt" 2> "$trace/stderr.txt" &
pid=$!
printf '%s\n' "$pid" > "$trace/pid.txt"
/usr/bin/python3 -I -S -B - "$pid" "$entry" "$release" "$release_sha" "$trace" <<'PY'
from datetime import datetime
from hashlib import sha256
import json,os,sys
from pathlib import Path
pid,entry,release,want,trace=sys.argv[1:];doc=json.loads(Path(release).read_bytes());proc=Path('/proc')/pid
receipt=dict(at=datetime.now().astimezone().isoformat(timespec='milliseconds'),pid=int(pid),
    pid_start_ticks=(proc/'stat').read_text().split(') ',1)[1].split()[19],
    command=[s.decode() for s in (proc/'cmdline').read_bytes().split(b'\0') if s],
    entry=entry,wrapper_sha256=sha256(Path(entry).read_bytes()).hexdigest(),continuation_sha256=want,
    admission_sha256=doc['admission_sha256'],prediction_release_sha256=doc['prediction_release_sha256'],
    fixed_baseline_sha256=doc['fixed_baseline_sha256'],remaining_shares=doc['remaining_shares'],
    already_completed=doc['already_completed'],initial_partial_pairs=524,seed=20261006,
    CUDA_VISIBLE_DEVICES=os.environ['CUDA_VISIBLE_DEVICES'],attempt_directory=trace)
with (Path(trace)/'launch.json').open('xb') as f:
    f.write((json.dumps(receipt,sort_keys=True,indent=2)+'\n').encode());f.flush();os.fsync(f.fileno())
print('CL807_S06_MEMORY_RESUME_SUBMITTED',json.dumps(receipt,sort_keys=True),flush=True)
PY
