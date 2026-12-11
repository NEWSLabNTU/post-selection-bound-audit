"""Real start subprocess and procfs, private WSL namespace, synthetic job/entry and clock."""
import builtins
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time

source, case = Path(sys.argv[1]).resolve(), sys.argv[2]
assert os.getpid() == 1 and os.getuid() == 0
subprocess.run(['mount', '--make-rprivate', '/'], check=True)
subprocess.run(['mount', '-t', 'tmpfs', 'tmpfs', '/home'], check=True)
signal.signal(signal.SIGTERM, signal.SIG_DFL)
root = Path('/home/thsxw/cl417_exposure')
watch = root / 'ctl/watch5'
deploy = root / 'smoke/my_r3_b2/code'
job = deploy / 'job_formal_local.py'
entry = deploy / 'train_entry.py'
watch.mkdir(parents=True)
deploy.mkdir(parents=True)
worker = """import os, signal, sys, time
from pathlib import Path
name = Path(sys.argv[0]).name
def stop(*args):
    with open('/home/signals','a') as f: f.write(name+'\\n')
    sys.exit(0)
signal.signal(signal.SIGTERM, stop)
Path('/home/ready'+str(os.getpid())).touch()
while True: time.sleep(.05)
"""
for script in (job, entry):
    script.write_text(worker)
# An already-existing process with identical user, role and deploy path is a negative ownership control.
bystander = subprocess.Popen(['/usr/bin/python3', str(job)])
smoke_id = 'cl417-my-smokeb2-s20261007-v3'
formal_id = 'cl417-my-s20261007-v3'
pins = {}
for rid in (smoke_id, formal_id):
    rel = '00000000_04_00.0/' + rid + '/start_241.sh'
    p = watch / 'scripts' / rel
    p.parent.mkdir(parents=True)
    if rid == formal_id:
        body = 'touch /home/formal-attempt; echo job_pid=123'
    elif case == 'conflict':
        body = 'echo "STOP: target directory already exists"; exit 3'
    else:
        body = f"""
mkdir -p '{deploy}/job' '{deploy.parent}/runtime'
for role in '{job}' '{entry}'; do
    setsid python3 "$role" </dev/null >/dev/null 2>&1 &
    pid=$!
    echo "$pid" >> /home/pids
    until test -f /home/ready"$pid"; do sleep .01; done
done
echo 'job_pid=123'
echo '{{"section":"gpu_sample","state":"read","used_mib":{16385 if case=='peak' else 16384}}}' > '{deploy}/job/job.out'
yes '{{}}' | head -n {63 if case=='timeout' else 64} > '{deploy.parent}/runtime/step_log_rank0.jsonl'
"""
    p.write_text(body)
    pins[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
(watch / 'SCRIPT_SHA256.json').write_text(json.dumps(pins))
sys.argv = [str(source), str(watch)]
spec = importlib.util.spec_from_file_location('candidate', source)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
mod.wait_card = lambda exclude: mod.BUS
class Clock:
    now = 0
    strftime = staticmethod(time.strftime)
    def time(self):
        return self.now
    def sleep(self, seconds):
        self.now += seconds
        time.sleep(.003)
        # Reap the detached children which have exited. The bystander is deliberately live.
        while True:
            try:
                if os.waitpid(-1, os.WNOHANG)[0] == 0:
                    break
            except ChildProcessError:
                break
mod.time = Clock()
def checked_open(path, mode='r', *args, **kwargs):
    if case == 'receipt' and str(path).endswith('/start_'+smoke_id+'.out') and mode=='w':
        raise OSError('receipt write fault')
    if case == 'disk' and str(path).endswith('/watch.log') and mode=='a':
        raise OSError('persistent log write fault')
    return builtins.open(path, mode, *args, **kwargs)
mod.open = checked_open
err = None
try:
    mod.do_arm('my', lambda: set())
except (OSError, RuntimeError) as exc:
    err = str(exc)
pids = [int(p) for p in Path('/home/pids').read_text().split()] if Path('/home/pids').exists() else []
live = [pid for pid in pids if Path('/proc', str(pid)).exists()]
order = Path('/home/signals').read_text().splitlines() if Path('/home/signals').exists() else []
obs = dict(case=case, live=live, bystander_alive=bystander.poll() is None, order=order,
           formal=Path('/home/formal-attempt').exists(), error=err, phase=mod.STATE['my']['phase'])
print(json.dumps(obs), flush=True)
assert obs['bystander_alive'] and not live
assert order == ([] if case=='conflict' else ['train_entry.py','job_formal_local.py'])
assert obs['formal'] == (case=='pass')
assert (err is not None) == (case in ('disk','receipt','conflict'))
if case in ('peak','timeout'):
    assert obs['phase']=='held'
