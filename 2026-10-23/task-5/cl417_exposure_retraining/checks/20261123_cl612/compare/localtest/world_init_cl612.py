"""CL612 local test: read_init_records_cl612_r2_241.sh inside its own user, mount and PID namespace (WSL only; nothing runs on 241).
Builds stand-in v3 and M_Y run folders at the server paths with the revision's file layout and record format, from the fixture and the
case; a stand-in interpreter (venv over /usr/bin/python3) and nvidia-smi; makes every tmpfs read-only; pipes the reader's exact bytes into
bash --noprofile --norc -s; prints one OBS line.

usage: python3 -I -B world_init_cl612.py CASE   (inside the namespace)   |   python3 -I -B world_init_cl612.py --list"""
import hashlib, json, os, subprocess, sys

HARNESS = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HARNESS, 'cases_init_cl612.json'), encoding='utf-8') as f:
    DOC = json.load(f)
if sys.argv[1] == '--list':
    print('\n'.join(c['name'] for c in DOC['cases']))
    sys.exit(0)
case = [c for c in DOC['cases'] if c['name'] == sys.argv[1]][0]
FX = DOC['fixture']
H = '/home/thsxw/cl417_exposure'
ENVDIR = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128'
ARMS = {'v3': (H + '/mx_r3/runtime/cl417-mx-s20261007-v3', 'a' * 32), 'my': (H + '/my_r3/runtime/cl417-my-s20261007-v3', 'c' * 32)}
sha = lambda b: hashlib.sha256(b).hexdigest()


def put(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'xb') as f:
        f.write(data if isinstance(data, bytes) else data.encode())


def digests(values):
    entries = [{'name': n, 'kind': k, 'shape': s, 'dtype': 'torch.float32', 'device': 'cuda:0', 'sha256': sha(values.get(n, v).encode())}
               for n, k, s, v in FX['entries']]
    return entries, sha(json.dumps(dict((e['name'], e['sha256']) for e in entries), sort_keys=True).encode())


put(ENVDIR + '/pyvenv.cfg', 'home = /usr/bin\ninclude-system-site-packages = true\nversion = 3.10.12\n')
os.makedirs(ENVDIR + '/bin')
os.symlink('/usr/bin/python3', ENVDIR + '/bin/python')
put('/mnt/fakebin/nvidia-smi', '#!/bin/bash\necho "| NVIDIA-SMI stand-in for the CL612 local test |"\n')
os.chmod('/mnt/fakebin/nvidia-smi', 0o755)
for arm, (root, run_id) in ARMS.items():
    c = case.get(arm, {})
    if c.get('absent'):
        continue
    run_dir = root + '/runs/' + run_id
    put(root + '/RUN_LINEAGE.jsonl', json.dumps({'kind': 'run_start', 'run_id': run_id, 'root_id': os.path.basename(root), 'branch_id': 'b' + run_id[:16]}) + '\n')
    entries, P = digests(c.get('entry_value', {}))
    bentries, B = digests(c.get('build_value', c.get('entry_value', {})))
    state = c.get('state_bytes', FX['state_bytes'])
    S = sha(state.encode())
    rng = dict(FX['rng'])
    rng_after = dict(rng)
    if c.get('rng_after_change'):
        rng_after[c['rng_after_change']] = '9' * 64
    A = FX['allocations']
    objects = {'pl_module_class': 'AutoBotEgo', 'pl_module_is_built_model': True, 'lightning_module_is_pl_module': True,
               'strategy_model_is_pl_module': True, 'training_mode': True}
    if c.get('objects_false'):
        objects[c['objects_false']] = False
    record = {'schema': 'cl612-initial-state-v1', 'revision': 'rev11 + CL612 initial-state record', 'where': 'stand-in',
              'position': {'epoch': 1, 'batch_idx': 0, 'global_step': c.get('global_step', 0), 'lightning_current_epoch': 0}, 'pid': 4242,
              'objects': objects, 'param_bytes_sha256': P, 'entry_count': len(entries), 'entries': entries,
              'state_file': {'name': 'initial_model_state.pt', 'bytes': len(state), 'sha256': S, 'writer': 'entry_budget.save_state_bounded',
                             'limit_bytes': 134217728},
              'rng_before': rng, 'rng_after': rng_after, 'rng_unchanged': rng == rng_after,
              'build_point': {'param_bytes_sha256': B, 'entry_sha256': dict((e['name'], e['sha256']) for e in bentries), 'devices': ['cpu'],
                              'where': 'stand-in', 'equal_to_first_pass': B == P},
              'cuda_allocations': {'before': A, 'after_copy': c.get('after_copy_allocations', A), 'after_save': A}}
    fwP = 'f' * 64 if c.get('forward_change') else P
    forward = {'schema': 'cl612-first-forward-v1', 'where': 'stand-in', 'module': 'agents_dynamic_encoder',
               'position': {'epoch': 1, 'global_step': 0, 'lightning_current_epoch': 0}, 'param_bytes_sha256': fwP,
               'batch_start_param_bytes_sha256': P, 'equal_to_batch_start': fwP == P, 'differing_entries': [] if fwP == P else ['Q'],
               'rng': rng_after, 'rng_equal_to_batch_start_after': True, 'cuda_allocations': {'before': A, 'after_copy': A}}
    put(run_dir + '/initial_state_record.json', c.get('record_text', json.dumps(record, indent=1, sort_keys=True)))
    put(run_dir + '/initial_state_first_forward.json', json.dumps(forward, indent=1, sort_keys=True))
    put(run_dir + '/initial_model_state.pt', c.get('state_file_bytes', state))
    events = [{'kind': 'seeded'}, {'kind': 'initial_state_recorded', 'param_bytes_sha256': P, 'state_file_sha256': S},
              {'kind': 'initial_state_first_forward', 'param_bytes_sha256': fwP}]
    put(run_dir + '/run_events.jsonl', ''.join(json.dumps(r) + '\n' for r in events))
    budget = [{'event': 'before_save', 'epoch': 'initial_state', 'passed': None}, {'event': 'after_save', 'epoch': 'initial_state', 'passed': True,
                                                                                  'checkpoint_sha256': S, 'path': 'initial_model_state.pt'},
              {'event': 'before_save', 'epoch': 1}]
    put(run_dir + '/budget_log.jsonl', ''.join(json.dumps(r) + '\n' for r in budget))
for m in ('/home', '/mnt', '/tmp', '/var/tmp', '/dev/shm', '/run'):
    subprocess.run(['/usr/bin/mount', '-o', 'remount,bind,ro', m], check=True)
mounts = [ln.split()[1] + ':' + ln.split()[3].split(',')[0] for ln in open('/proc/self/mounts')
          if ln.split()[1] in ('/', '/home', '/mnt', '/tmp', '/var/tmp', '/dev/shm', '/run', '/mnt/harness')]
with open(os.path.join(HARNESS, 'read_init_records_cl612_r2_241.sh'), 'rb') as f:
    script = f.read()
env = {'PATH': '/mnt/fakebin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin', 'HOME': '/home/thsxw', 'LANG': 'C.UTF-8', 'SHELL': '/bin/bash'}
r = subprocess.run(['/bin/bash', '--noprofile', '--norc', '-s'], input=script, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env,
                   cwd='/home/thsxw', timeout=300)
print('OBS ' + json.dumps({'case': case['name'], 'rc': r.returncode, 'stdout': r.stdout.decode('utf-8', 'replace'),
                           'stderr': r.stderr.decode('utf-8', 'replace'), 'mounts_in_order': mounts}, sort_keys=True), flush=True)
