"""One bounded real-input prelabel rehearsal; no valid audit ACK can exist."""
import datetime, hashlib, json, pathlib, subprocess
here=pathlib.Path(__file__).resolve().parent
entry=here/'join_entry.COVERAGE_RECEIPT_CANDIDATE.py'
expected='41673659348855d8de38ca2d8163356d43a6151aca23df337224f87b753bec70'
blob=entry.read_bytes()
if hashlib.sha256(blob).hexdigest()!=expected: raise SystemExit('Candidate bytes differ')
remote=r'''
set -eu
umask 077
old=/home/thsxw/cl999_ho7b_decision/label_join_7b_release_20261209
root="$old/rehearsal_coverage_r2"
mkdir -m 700 "$root"
(cd "$old" && printf '%s\n' '1864e7286f2e214a3f7b008b9d4da2638159113b0e9d6f6e9fa598fd07c411d2  CODE_SHA256.txt' | sha256sum -c --status -)
(cd "$old/code" && sha256sum -c --status ../CODE_SHA256.txt)
cp -a "$old/code" "$root/code"
cat > "$root/code/join_entry.py"
printf '%s\n' '41673659348855d8de38ca2d8163356d43a6151aca23df337224f87b753bec70  join_entry.py' | (cd "$root/code" && sha256sum -c -)
date -Is
nohup bash -c 'set +e; root="$1"; old="$2"; env CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B -u "$root/code/run_join_preserving_audit_pipe_UNSIGNED.py" "$old/REAL_BINDING_PC_AUDIT.json" 6cd441ffb7e5653a7e5844c2faa7b796940129fc291664b26c4357e02166c246 "$root/output" </dev/null; status=$?; printf "%s\n" "$status" > "$root/exit.txt"; exit "$status"' rehearsal "$root" "$old" </dev/null > "$root/audit_request_and_shell.log" 2>&1 &
echo PRELABEL_ONLY_NO_ACK_PID=$!
'''
now=lambda:datetime.datetime.now().astimezone().isoformat(timespec='seconds')
start=now()
sub=subprocess.run(['ssh','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15','-o','ServerAliveInterval=15','-o','ServerAliveCountMax=4','thsxw@10.4.42.241',remote],input=blob,capture_output=True,timeout=90)
r={'start':start,'end':now(),'exit':sub.returncode,'stdout':sub.stdout.decode(errors='replace'),'stderr':sub.stderr.decode(errors='replace')}
with (here/'COVERAGE_R2_PRELABEL_REHEARSAL_LAUNCH.json').open('x',encoding='utf-8') as f: json.dump(r,f,indent=2)
print(json.dumps(r))
raise SystemExit(sub.returncode)
