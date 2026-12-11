"""Capture read-only first server contact locally; existing WSL SSH key only."""
import datetime
import json
import pathlib
import subprocess
import sys
import uuid

BASE = pathlib.Path(__file__).resolve().parent
SSH = ["wsl.exe", "-d", "Ubuntu-22.04", "--", "ssh", "-i", "/home/thsxw/.ssh/id_ed25519",
       "-o", "IdentitiesOnly=yes", "-o", "IdentityAgent=none", "-o", "BatchMode=yes",
       "-o", "PasswordAuthentication=no", "-o", "KbdInteractiveAuthentication=no",
       "-o", "StrictHostKeyChecking=yes", "-o", "ConnectTimeout=15", "thsxw@10.4.42.243"]
REMOTE = r'''nvidia-smi
gpu_query_rc=$?
printf '\nPREFLIGHT_GPU_QUERY_RC=%s\n' "$gpu_query_rc"
date --iso-8601=seconds
hostname
id
pwd
printf '\nGPU_PROCESS_OWNERS\n'
for task_gpu_pid in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader,nounits 2>/dev/null); do
 case "$task_gpu_pid" in *[!0-9]*|'') continue;; esac
 ps -p "$task_gpu_pid" -o user,pid,ppid,stat,etime,comm
done
printf '\nWHOLE_HOST\n'
uptime
vmstat 1 5
if command -v iostat >/dev/null 2>&1; then iostat -xz 1 5; else printf 'IOSTAT_NOT_AVAILABLE\n'; fi
cat /proc/net/dev
df -B1 /mnt/disk1
df -h /mnt/disk1
printf '\nTASK_METADATA\n'
for task_path in /mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/zips /mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2 /mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2_manifest; do
 if [ -e "$task_path" ] || [ -L "$task_path" ]; then ls -ld "$task_path"; else printf 'ABSENT %s\n' "$task_path"; fi
done
find /mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/zips -maxdepth 1 -type f -printf '%f\t%s\n'
printf '\nTASK_MANAGER\n'
python3 - <<'PY'
import json, os, pathlib, subprocess
root=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/manifest')
for name in ['resilient_manager.pid','resilient_manager_state.json']:
 p=root/name
 if p.is_symlink():
  print(name, 'SYMLINK_REFUSED'); continue
 if not p.exists():
  print(name, 'ABSENT'); continue
 if name.endswith('.pid'):
  value=p.read_text().strip()
  print(name,value)
  if value.isdigit():
   subprocess.run(['ps','-p',value,'-o','user,pid,ppid,stat,etime,comm'],check=False)
 else:
  if p.stat().st_size>2000000:
   print(name,'TOO_LARGE'); continue
  print(name,p.read_text())
print('TOOLS')
for cmd in [['python3','--version'],['nice','-n','19','ionice','-c3','python3','-c',
 'import os,subprocess; print("nice",os.getpriority(os.PRIO_PROCESS,0)); subprocess.run(["ionice","-p",str(os.getpid())])']]:
 subprocess.run(cmd,check=False)
PY
exit "$gpu_query_rc"
'''


def main():
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
    run_id = now.strftime('%Y%m%dT%H%M%S%z') + '_' + uuid.uuid4().hex[:8]
    out = BASE / 'result' / run_id
    out.mkdir(parents=True, exist_ok=False)
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    try:
        result = subprocess.run(SSH + [REMOTE], capture_output=True, timeout=65)
        stdout, stderr, code = result.stdout, result.stderr, result.returncode
    except subprocess.TimeoutExpired as exc:
        stdout, stderr, code = exc.stdout or b'', exc.stderr or b'', 124
    for name, data in [('preflight.stdout.txt', stdout), ('preflight.stderr.txt', stderr)]:
        with (out / name).open('xb') as handle:
            handle.write(data)
    record = {'run_id':run_id,'client_started_utc':started,
              'client_ended_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
              'returncode':code,'first_remote_action':'nvidia-smi',
              'authentication':'existing WSL /home/thsxw/.ssh/id_ed25519; no agent or password',
              'remote_mutations':False,'local_result':str(out)}
    with (out / 'preflight_client.json').open('x',encoding='utf-8') as handle:
        json.dump(record,handle,ensure_ascii=False,indent=2)
    print(json.dumps(record,ensure_ascii=False))
    print(stdout.decode('utf-8',errors='replace'))
    if stderr:
        print(stderr.decode('utf-8',errors='replace'),file=sys.stderr)
    return code


if __name__ == '__main__':
    raise SystemExit(main())
