"""CL602 local test: one case of read_init_capture_cl602_241.sh inside its own user, mount and PID namespace (WSL only; nothing runs on 241).

Started by wsl_run_initread_cl602.sh as root of a new user namespace, after the runner put private tmpfs at /home, /mnt, /tmp, /var/tmp,
/dev/shm and /run, made / read-only and bound the harness read-only at /mnt/harness.  This script builds stand-in replay folders at the two
paths the reader reads (/home/thsxw/cl417_exposure/{mx,my}_rp1): the user base with the real frozen hook, the real frozen stop writer, a
stop-writer log, the three capture files, the job's terminal record and the run lineage, all from the fixture and the case; a stand-in
interpreter at the env's python path (a venv over /usr/bin/python3; the reader needs the standard library only) and a stand-in nvidia-smi;
makes every tmpfs read-only; pipes the reader's exact bytes into bash --noprofile --norc -s, as ssh_log.py delivers them; prints one OBS line.

usage: python3 -I -B world_initread_cl602.py CASE   (inside the namespace)   |   python3 -I -B world_initread_cl602.py --list"""
import hashlib, json, os, subprocess, sys

HARNESS = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HARNESS, 'cases_initread_cl602.json'), encoding='utf-8') as f:
    DOC = json.load(f)
if sys.argv[1] == '--list':
    print('\n'.join(c['name'] for c in DOC['cases']))
    sys.exit(0)
case = [c for c in DOC['cases'] if c['name'] == sys.argv[1]][0]
FX = DOC['fixture']
H = '/home/thsxw/cl417_exposure'
ENVDIR = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128'
sha = lambda b: hashlib.sha256(b).hexdigest()
with open(os.path.join(HARNESS, 'usercustomize.py'), 'rb') as f:
    HOOK = f.read()
with open(os.path.join(HARNESS, 'stop_after_epoch1.py'), 'rb') as f:
    STOPW = f.read()


def put(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'xb') as f:
        f.write(data if isinstance(data, bytes) else data.encode())


put(ENVDIR + '/pyvenv.cfg', 'home = /usr/bin\ninclude-system-site-packages = true\nversion = 3.10.12\n')
os.makedirs(ENVDIR + '/bin')
os.symlink('/usr/bin/python3', ENVDIR + '/bin/python')
put('/mnt/fakebin/nvidia-smi', '#!/bin/bash\necho "| NVIDIA-SMI stand-in for the CL602 local test |"\n')
os.chmod('/mnt/fakebin/nvidia-smi', 0o755)

for arm in ('mx', 'my'):
    if arm == 'my' and case.get('my_absent'):
        continue
    g = lambda key, default=None: case.get('%s_%s' % (arm, key), default)
    base = '%s/%s_rp1' % (H, arm)
    rid = 'cl417-%s-s20261007-rp1' % arm
    put(base + '/cl602/userbase/lib/python3.10/site-packages/usercustomize.py', g('hook_file_text', HOOK))
    if g('userbase_extra'):
        put(base + '/cl602/userbase/' + g('userbase_extra'), 'import os\n')
    put(base + '/cl602/stop_after_epoch1.py', STOPW)
    control = base + '/code/control/%s.stop_request.json' % rid
    run_id = hashlib.sha256(arm.encode()).hexdigest()[:32]
    branch_id = 'b' + run_id[:16]
    log = ['2026-11-25T00:00:00+0800 start lineage=%s/runtime/%s/RUN_LINEAGE.jsonl control=%s identity=%s request_id=cl602-%s limit_s=90000 pid=4242'
           % (base, rid, control, rid, arm)]
    if g('stop_log') == 'no_run_start':
        log.append('2026-11-26T01:00:00+0800 no run_start row within the limit: no request written')
    else:
        req = json.dumps({'branch_id': branch_id, 'request_id': 'cl602-' + arm, 'run_id': run_id, 'run_identity': rid, 'schema': 'cl99-stop-request-v1'},
                         sort_keys=True)
        log.append('2026-11-25T00:05:15+0800 placed %s bytes=%d nlink=1 same=True request=%s' % (control, len(req), req))
    put(base + '/cl602/stop_writer.log', '\n'.join(log) + '\n')
    params_src = dict(FX['params'], **g('params_override', {}))
    params = {k: sha(v.encode()) for k, v in params_src.items()}
    state_bytes = g('state_bytes', FX['state_bytes']).encode()
    rng_before = dict(FX['rng'])
    rng_after = dict(FX['rng'])
    if g('rng_after_change'):
        rng_after[g('rng_after_change')] = '9' * 64
    code_dir = g('argv_code_dir', base + '/code')
    record = {'schema': 'cl602-init-capture-v1', 'pid': 4243, 'argv': [ENVDIR + '/bin/python', '-B', code_dir + '/train_entry.py', '--mode', 'train',
                                                                     '--config', base + '/code/configs/run.json'],
              'time_unix_start': 1795000000.0, 'model_class': 'AutoBotEgo', 'hook_sha256': sha(HOOK), 'rng_before': rng_before,
              'param_bytes_sha256': sha(json.dumps(params, sort_keys=True).encode()), 'entries': len(params), 'devices': ['cpu'],
              'dtypes': ['torch.float32'], 'initial_model_state_sha256': sha(state_bytes), 'rng_after': rng_after,
              'rng_unchanged': rng_before == rng_after, 'time_unix_end': 1795000002.0}
    file_params = dict(params)
    for k, v in g('param_file_override', {}).items():
        file_params[k] = sha(v.encode())
    cap = base + '/cl602/capture/'
    put(cap + 'param_sha.json', json.dumps(file_params, sort_keys=True, indent=0))
    put(cap + 'initial_model_state.pt', g('state_file_bytes', g('state_bytes', FX['state_bytes'])))
    put(cap + 'init_capture.json', g('record_text', json.dumps(record, sort_keys=True, indent=1)))
    term = g('terminal', ['completed_controlled_stopped', 'controlled_stopped'])
    put(base + '/code/job/terminal.json', json.dumps({'state': term[0], 'reason': 'stand-in', 'result': {'terminal_state': term[1]}}, sort_keys=True) + '\n')
    lineage = [{'kind': 'run_start', 'run_id': run_id, 'root_id': rid, 'branch_id': branch_id},
               {'kind': 'checkpoint_complete', 'run_id': run_id, 'root_id': rid, 'branch_id': branch_id, 'epoch': 1,
                'global_step': FX['global_step'][arm], 'checkpoint_path': '%s/runtime/%s/checkpoints/epoch=001-%s.ckpt' % (base, rid, branch_id)}]
    put('%s/runtime/%s/RUN_LINEAGE.jsonl' % (base, rid), ''.join(json.dumps(r, sort_keys=True) + '\n' for r in lineage))

for m in ('/home', '/mnt', '/tmp', '/var/tmp', '/dev/shm', '/run'):
    subprocess.run(['/usr/bin/mount', '-o', 'remount,bind,ro', m], check=True)
mounts = [ln.split()[1] + ':' + ln.split()[3].split(',')[0] for ln in open('/proc/self/mounts')
          if ln.split()[1] in ('/', '/home', '/mnt', '/tmp', '/var/tmp', '/dev/shm', '/run', '/mnt/harness')]
with open(os.path.join(HARNESS, 'read_init_capture_cl602_241.sh'), 'rb') as f:
    script = f.read()
env = {'PATH': '/mnt/fakebin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin', 'HOME': '/home/thsxw', 'LANG': 'C.UTF-8', 'SHELL': '/bin/bash'}
r = subprocess.run(['/bin/bash', '--noprofile', '--norc', '-s'], input=script, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env,
                   cwd='/home/thsxw', timeout=300)
print('OBS ' + json.dumps({'case': case['name'], 'rc': r.returncode, 'stdout': r.stdout.decode('utf-8', 'replace'),
                           'stderr': r.stderr.decode('utf-8', 'replace'), 'mounts_in_order': mounts}, sort_keys=True), flush=True)
