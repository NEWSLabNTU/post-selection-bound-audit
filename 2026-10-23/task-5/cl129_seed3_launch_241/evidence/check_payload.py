"""CL129 step 3: item-by-item check of the seed-3 payload. Usage: python -B -I check_payload.py <out dir>"""
import json, os, re, sys, hashlib
out = sys.argv[1]
P = json.load(open(os.path.join(out, 'job_payload.00000000_02_00.0.json'), encoding='utf-8'))
J = json.load(open(os.path.join(out, 'job.00000000_02_00.0.json'), encoding='utf-8'))
A = json.load(open(os.path.join(out, 'formal_application.json'), encoding='utf-8'))
S = open(os.path.join(out, 'start_241.sh'), encoding='utf-8').read()
c = P['common']
def hv(name):
    m = re.search(r'^%s=(.*)$' % name, S, re.M)
    return m.group(1) if m else None
SEED2_DIRS = ('/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007', '/home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007')
def segs_ok(p):
    return not ({s.lower() for s in p.strip('/').split('/')} & {'dev', 'val', 'validation'})
rows = []
def item(name, want, got, ok):
    rows.append((name, want, got, ok))
item('seed', 20261008, [c['seed'], A['runs'][0]['seed']], c['seed'] == 20261008 and A['runs'][0]['seed'] == 20261008)
item('PYTHONHASHSEED', '20261008', P['runs'][0]['env']['PYTHONHASHSEED'], P['runs'][0]['env']['PYTHONHASHSEED'] == '20261008')
item('data_order_seed', 20261008, [c['data_order_seed'], P['rulings']['data_order_seed']], c['data_order_seed'] == 20261008 and P['rulings']['data_order_seed'] == 20261008)
item('run_wait_s', 1814400, P['decisions']['run_wait_s'], P['decisions']['run_wait_s'] == 1814400)
item('others_on_card_policy', 'continue_disclose', P['decisions']['others_on_card_policy'], P['decisions']['others_on_card_policy'] == 'continue_disclose')
q = [c['local_budget']['quota_bytes'], P['runs'][0]['reservation'], int(hv('QUOTA'))]
item('quota bytes (local_budget, runs[0].reservation, start QUOTA)', 4294967296, q, q == [4294967296] * 3)
f = [c['local_budget']['free_floor_bytes'], int(hv('FLOOR')), hv('SPACE_PATH')]
item('/home free floor (local_budget, start FLOOR, df path)', [150000000000, 150000000000, '/home/thsxw'], f, f == [150000000000, 150000000000, '/home/thsxw'])
dirs = [P['deploy_dir'], P['write_domain'], c['write_domain'], hv('DDIR'), hv('WD'), A['runs'][0]['output_dir']]
ok = all(d.startswith('/home/thsxw/unitraj_formal/') and segs_ok(d) for d in dirs) and not any(d.startswith(s) for d in dirs for s in SEED2_DIRS)
item('output dirs under /home/thsxw/unitraj_formal/, no dev/val/validation, not seed 2', 'task_CL129_formal_s20261008', dirs, ok)
roots = [hv('P'), c['cache_path'][:len('/mnt/evo/thsxw/unitraj_av2_v1')]] + sorted({r['h5_dir'][:len('/mnt/evo/thsxw/unitraj_av2_v1')] for r in P['roots']})
item('data root', '/mnt/evo/thsxw/unitraj_av2_v1', roots, set(roots) == {'/mnt/evo/thsxw/unitraj_av2_v1'})
# further
item('run id', 'formal-s20261008-v1', [P['runs'][0]['id'], A['runs'][0]['run_identity']], P['runs'][0]['id'] == A['runs'][0]['run_identity'] == 'formal-s20261008-v1')
item('gpu (bus, index, CUDA_VISIBLE_DEVICES, allowed)', ['00000000:02:00.0', 0, '0', ['00000000:02:00.0']],
     [P['gpu_target']['bus_id'], P['gpu_target']['index'], P['runs'][0]['env']['CUDA_VISIBLE_DEVICES'], P['rulings']['gpu_bus_allowed']],
     [P['gpu_target']['bus_id'], P['gpu_target']['index'], P['runs'][0]['env']['CUDA_VISIBLE_DEVICES'], P['rulings']['gpu_bus_allowed']] == ['00000000:02:00.0', 0, '0', ['00000000:02:00.0']])
item('entry revision rev11, no cpu_numerics_env', ['rev11', None, False], [P['entry_revision'], P['rulings']['cpu_numerics_env'], 'cpu_numerics_env' in c],
     P['entry_revision'] == 'rev11' and P['rulings']['cpu_numerics_env'] is None and 'cpu_numerics_env' not in c)
L = '6088403270102ef312a106440d2ee18a5c090ff43f741fecc329e716d2642606'
item('first_seed_lineage_sha256', L, [c['first_seed_lineage_sha256'], P['rulings']['first_seed_lineage_sha256']], c['first_seed_lineage_sha256'] == P['rulings']['first_seed_lineage_sha256'] == L)
item('corun (min_free_mib, bus_order, fallback)', [16384, ['00000000:02:00.0'], '00000000:02:00.0'], [P['corun']['min_free_mib'], P['corun']['bus_order'], P['corun']['fallback_bus']],
     [P['corun']['min_free_mib'], P['corun']['bus_order'], P['corun']['fallback_bus']] == [16384, ['00000000:02:00.0'], '00000000:02:00.0'])
item('wait (limit, interval)', [86400, 1800], [P['wait']['limit'], P['wait']['interval']], [P['wait']['limit'], P['wait']['interval']] == [86400, 1800])
pb = open(os.path.join(out, 'job_payload.00000000_02_00.0.json'), 'rb').read()
item('job.json binds the payload', hashlib.sha256(pb).hexdigest(), J['job_payload_sha256'], J['job_payload_sha256'] == hashlib.sha256(pb).hexdigest())
item('start script: one candidate (GPU0 only), seed-2 ps lines', 'for cand in 00000000:02:00.0=0; 2 ps lines', [l for l in S.splitlines() if l.startswith('for cand in ')] + [str(S.count('ps -o pid,etime,stat,cmd -p 1466080'))],
     'for cand in 00000000:02:00.0=0; do' in S and '00000000:04:00.0' not in S and S.count('ps -o pid,etime,stat,cmd -p 1466080') == 2)
item('start script: first command is nvidia-smi', 'nvidia-smi', [l for l in S.splitlines() if not l.startswith('#') and '=' not in l.split(' ')[0]][1][:60], S.split('export LC_ALL=C\n', 1)[1].split('QUOTA=', 1)[1].split('\n', 2)[1].startswith('echo "=== gpu (checked first)"; nvidia-smi'))
allok = all(r[3] for r in rows)
for n, w, g, k in rows:
    print('%s | %s | want %s | got %s' % ('OK ' if k else 'BAD', n, json.dumps(w, ensure_ascii=False), json.dumps(g, ensure_ascii=False)))
print('ALL_OK' if allok else 'NOT_OK')
sys.exit(0 if allok else 1)
