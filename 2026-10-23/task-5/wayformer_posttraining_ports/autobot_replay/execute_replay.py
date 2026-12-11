"""Transfer the bound code bundle and run the authorized replay in the foreground."""
import hashlib
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
REMOTE = '/home/thsxw/cl131/wayformer_autobot_replay_20261205_r1'
PYTHON = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
SSH = ['ssh', '-oBatchMode=yes', '-oStrictHostKeyChecking=yes', '-oConnectTimeout=15',
       '-oServerAliveInterval=15', '-oServerAliveCountMax=4', 'thsxw@10.4.42.241']
payload = (HERE / 'replay_bundle.tar').read_bytes()
if hashlib.sha256(payload).hexdigest() != '814f1c080a9d11a92e8f2ffcf88488a83e1cddd83498b35323de3a32687733e6':
    raise SystemExit('bundle identity changed')
subprocess.run(SSH + [f'mkdir {REMOTE} && tar -xf - -C {REMOTE}'], input=payload, check=True)
command = (f'cd {REMOTE} && env CUDA_VISIBLE_DEVICES= OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 '
           f'nice -n 19 {PYTHON} -B wayformer_posttraining_ports/autobot_replay/replay_archive.py')
(HERE / 'EXECUTION_COMMAND.txt').write_text(command + '\n', encoding='utf-8')
with (HERE / 'EXECUTION_LOG.txt').open('w', encoding='utf-8') as log:
    process = subprocess.Popen(SSH + [command], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    for line in process.stdout:
        log.write(line)
        log.flush()
        print(line, end='', flush=True)
    code = process.wait()
    log.write(f'EXIT_CODE={code}\n')
raise SystemExit(code)
