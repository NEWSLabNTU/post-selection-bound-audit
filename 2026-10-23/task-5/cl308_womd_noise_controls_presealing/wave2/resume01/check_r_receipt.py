"""Gate R receipt of seed 20261008 against criteria fixed before the receipt was read.  Offline; references from files.

usage: check_r_receipt.py --rehearse SEED    the same code on a stored wave-1 receipt, inside a stand-in raw output
       check_r_receipt.py                    on records/review_r_20261008/ (written by fetch_receipt.py)

Model-free fields (coverage, batch sizes, call chain, definitions, batch size, stop line) must equal wave-1 seed 07.
Numbers are held to the gate's own rules, recomputed here from the receipt: max <= R_FAIL_M, no Top-1 difference,
T1D scene-equal mean below the stop line, and, above R_INVESTIGATE_M, an investigation that explains.
Thresholds are read from cl308_gpu.py, whose digest is held against the manifest.  Exit 1 on any difference.
"""
import ast
import base64
import hashlib
import json
import pathlib
import re
import sys

W = pathlib.Path(__file__).resolve().parent.parent
R = W / 'records'
REHEARSE = len(sys.argv) == 3 and sys.argv[1] == '--rehearse' and sys.argv[2] in ('20261006', '20261007')
if sys.argv[1:] and not REHEARSE:
    sys.exit('usage')
SEED = sys.argv[2] if REHEARSE else '20261008'
NAME = 'GATE_R_%s.json' % SEED
D = R / ('review_r_' + SEED)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def constants(source, names):
    out = {}
    for node in ast.parse(source.decode('utf-8')).body:
        if isinstance(node, ast.Assign):
            t = node.targets[0]
            if getattr(t, 'id', None) in names:
                out[t.id] = ast.literal_eval(node.value)
            elif isinstance(t, ast.Tuple) and all(getattr(e, 'id', None) in names for e in t.elts):
                out.update(zip([e.id for e in t.elts], ast.literal_eval(node.value)))
    return out


def flat(x, at=''):
    if isinstance(x, dict) and x:
        return {k2: v2 for k, v in x.items() for k2, v2 in flat(v, at + '/' + str(k)).items()}
    if isinstance(x, list) and x:
        return {k2: v2 for i, v in enumerate(x) for k2, v2 in flat(v, '%s/%d' % (at, i)).items()}
    return {at: x}


F = W.parent / 'wave1' / 'fetched' / 'final'
ref_bytes = (F / 'gates' / 'GATE_R_20261007.json').read_bytes()
ref = json.loads(ref_bytes)
manifest = dict((n, d) for d, n in (x.split(None, 1) for x in
                (R / 'manifest_w2.sha256').read_text(encoding='utf-8').splitlines() if x.strip()))
gpu_code = (W.parent / 'wave1' / 'code' / 'cl308_gpu.py').read_bytes()
common = (W.parent / 'wave2_plan' / 'proposed' / 'cl308_common.py').read_bytes()
code_ok = [sha(gpu_code) == manifest['cl308_gpu.py'], sha(common) == manifest['cl308_common.py']]
lim = constants(gpu_code, ('R_FAIL_M', 'R_INVESTIGATE_M'))
ckpt = constants(common, ('CHECKPOINT',))['CHECKPOINT'][SEED]

if REHEARSE:
    old_bytes = (F / 'gates' / NAME).read_bytes()
    old = json.loads(old_bytes)
    manifest = old['bindings']['code_sha256']
    stage = [x for x in (F / 'status' / 'stages.log').read_text(encoding='utf-8').splitlines()
             if re.search(r' r_%s (start|end)' % SEED, x)][-2:]
    raw = ['RC 0', 'RECEIPT_SHA ' + sha(old_bytes), 'RECEIPT_B64 ' + base64.b64encode(old_bytes).decode(), 'STOPS 0',
           'HOME_AVAIL %d' % (2 * 10 ** 12)]
    raw += ['CODE %s  %s' % (d, n) for n, d in manifest.items()]
    raw += ['STAGE ' + x for x in stage]
    raw += ['LOG ' + x for x in (F / 'logs' / ('r_%s.log' % SEED)).read_text(encoding='utf-8').splitlines()]
    raw += ['H5 ' + x for x in (F / 'status' / 'H5GUARD.jsonl').read_text(encoding='utf-8').splitlines()]
    raw = '\n'.join(raw)
else:
    raw = (D / 'RAW.txt').read_text(encoding='utf-8', errors='replace').replace('\r', '')


def field(key):
    return re.findall(r'^%s (.*)$' % key, raw, re.M)


data = base64.b64decode(field('RECEIPT_B64')[0], validate=True)
rec = json.loads(data)
results = []


def check(name, got, want):
    ok = got == want
    results.append(ok)
    if isinstance(want, (dict, list)):
        g, w = flat(got), flat(want)
        print('%s %s: %d items compared' % ('PASS' if ok else 'DIFFERENT', name, len(set(g) | set(w))))
        for k in sorted(set(g) | set(w)):
            if g.get(k, '<absent>') != w.get(k, '<absent>'):
                print('    item', k, 'got', repr(g.get(k, '<absent>')), 'want', repr(w.get(k, '<absent>')))
    else:
        print('%s %s' % ('PASS' if ok else 'DIFFERENT', name) + ('' if ok else ' got %r want %r' % (got, want)))


print('receipt sha256', sha(data))
check('reference code = manifest (gpu, common)', code_ok, [True, True])
if not REHEARSE:
    check('saved receipt = transferred bytes', sha((D / NAME).read_bytes()), sha(data))
check('receipt digest as read on 241', field('RECEIPT_SHA'), [sha(data)])
check('stage rc', field('RC'), ['0'])
for key, want in (('gate', 'R'), ('seed', SEED), ('passed', True), ('numeric_ok', True), ('coverage_ok', True),
                  ('t1d_stop', False), ('truth_read', False), ('stub', False), ('windows_file', None),
                  ('written_bytes', 0), ('fail_samples', [])):
    check('receipt ' + key, rec.get(key), want)
check('field names', sorted(rec), sorted(ref))
check('counts = wave-1 seed 07', rec['counts'], ref['counts'])
check('call chain = wave-1 seed 07', rec['call_chain'], ref['call_chain'])
for key in ('batch_size', 't1d_stop_line_mm'):
    check(key, rec[key], ref[key])
mx, inv, t1d = rec['max_abs_traj_xy30_m'], rec['investigation'], rec['T1D']
hist = rec['row_diff_hist']
check('max at or below R_FAIL_M (%g)' % lim['R_FAIL_M'], mx <= lim['R_FAIL_M'], True)
check('no Top-1 difference', [rec['top1_diff'], rec['counts'].get('top1_diff')], [0, 0])
check('T1D windows and definition', [t1d['windows'], t1d['definition']], [ref['T1D']['windows'], ref['T1D']['definition']])
check('T1D mean below the stop line', t1d['scene_equal_mean_mm'] < ref['t1d_stop_line_mm'], True)
check('histogram sums to the rows', sum(hist.values()), rec['counts']['rows'])
check('histogram has no row above 1e-3', hist.get('>1e-3', 0), 0)
need = mx > lim['R_INVESTIGATE_M']
check('histogram agrees with max on the 1e-4 line', hist.get('<=0.001', 0) > 0, need)
check('investigation needed = max above R_INVESTIGATE_M', rec['needs_investigation_gt_1e-4_m'], need)
extra = 0
if need:
    wins = inv['windows']
    check('investigation: three windows', len(wins), 3)
    check('investigation: first window is the worst row window', wins[0]['scenario_id'], rec['argmax_traj']['scenario_id'])
    check('investigation: E1 bitwise in every window', [x['E1_formal_batch_rebuilt_bitwise_equal'] for x in wins], [True] * len(wins))
    check('investigation: E2 deterministic in every window', [x['E2_repeat_deterministic'] for x in wins], [True] * len(wins))
    check('investigation: explained', inv['explained'], True)
    extra = sum(3 + len(x['r_batch_sizes']) for x in wins)
else:
    check('no investigation', inv, None)
check('adapter calls = batches + investigation calls', rec['adapter_calls'], rec['counts']['batches'] + extra)
env = rec['adapter_env']
idn = env['identity']
check('checkpoint path and digest', [idn['checkpoint_path'], idn['checkpoint_sha256']], [ckpt['path'], ckpt['sha256']])
for key in ('autobot_sha256', 'cuda', 'cudnn', 'deterministic', 'device', 'epoch_completed', 'matmul_precision', 'torch'):
    check('identity ' + key, idn[key], ref['adapter_env']['identity'][key])
for key in ('CUDA_VISIBLE_DEVICES', 'cudnn_benchmark', 'cudnn_deterministic', 'float32_matmul_precision', 'gpu_name',
            'model_training', 'no_grad_in_forward', 'torch_deterministic'):
    if REHEARSE and key == 'CUDA_VISIBLE_DEVICES':
        continue
    check('adapter ' + key, env[key], ref['adapter_env'][key])
b = rec['bindings']
check('bindings code_sha256', b['code_sha256'], manifest)
check('bindings runtime code_sha256', b['runtime']['code_sha256'], manifest)
check('code files on 241 now', {n: d for d, n in (x.split(None, 1) for x in field('CODE'))}, manifest)
for key in ('numpy', 'python', 'tools_sha256', 'torch', 'cuda', 'cudnn'):
    check('runtime ' + key, b['runtime'][key], ref['bindings']['runtime'][key])
check('runtime sandbox', b['runtime']['threads']['sandbox'], 'bwrap')
stage = field('STAGE')
check('one start line and one end line rc=0', [len(stage), ' start ' in stage[0], stage[-1].endswith('end rc=0')],
      [2, True, True])
times = [stage[0][:19], rec['started'][:19], rec['written'][:19], stage[-1][:19]]
check('start <= started <= written <= end', times, sorted(times))
log = field('LOG')
final = [json.loads(m.group(1)) for m in (re.search(r'\] (\{"R": .*\})$', x) for x in log) if m]
check('log result line = receipt', final, [{'R': SEED, 'passed': rec['passed'], 'max_m': mx, 'top1_diff': rec['top1_diff'],
                                           'T1D_mean_mm': t1d['scene_equal_mean_mm']}])
check('log without STOP or traceback', sum(bool(re.search(r'STOP:|Traceback', x)) for x in log), 0)
h5 = [json.loads(x) for x in field('H5')]
check('H5GUARD: one line of this stage', sum(x['argv'] == ['r', '--seed', SEED] for x in h5), 1)
check('H5GUARD: %d lines, calls and refusals zero' % len(h5),
      sum(x['h5py_file_calls'] != 0 or x['h5_open_refused'] != 0 for x in h5), 0)
check('STOP / YIELD files', field('STOPS'), ['0'])
check('/home available at or above 10**12 B', int(field('HOME_AVAIL')[0]) >= 10 ** 12, True)

print('checks %d, different %d' % (len(results), results.count(False)))
print('values: max_abs_traj_xy30_m %r, max_abs_probs %r, T1D mean mm %r, T1D max mm %r, windows > 0.01 mm %r, seconds %r'
      % (mx, rec['max_abs_probs'], t1d['scene_equal_mean_mm'], t1d['max_mm'], t1d['windows_gt_0_01_mm'], rec['seconds']))
print('histogram', json.dumps(hist, sort_keys=True))
print('investigation', json.dumps(inv, sort_keys=True))
print('shown and not compared: run_id %s, config_fingerprint %s, global_step %s, formal device %s'
      % (idn['run_id'], idn['config_fingerprint'], idn['global_step'], env['device_uuid_formal']))
print('not compared: per-row values (the gate stores none); GPU memory; max_abs_probs (the gate sets no limit);'
      ' E3 values; platform, nice and thread settings; wall times')
sys.exit(0 if all(results) else 1)
