"""CL471 supplement 05 rehearsal driver, on 142, inside a new directory R only.

usage: s05_rehearse_v1.py R
A   positive, natural:   20 stand-in batches; unchanged main loop; first pair -> restart -> third -> all finished
M   matrix:              (no defect + 6 dispatched defects) x (first, restart, third)
N   natural negatives:   the defect is in the data and goes through prepare
X   extra:               latch, pair atomicity, pinned checker, write domain, no overwrite, further fields
B   real child:          real Popen, launcher, entry bytes and nvidia-smi; stopped right after the reservation
B0  the same with v2 bytes and no write domain (the defect v3 closes)
C   real 12 roots:       only batch-set and count refusals may appear
Stand-in records: AutoBot's per-batch counts (read from the reference), fake 0.h5 bytes, file_list.pkl with the real key and value layout.
Expected results are fixed here, before the run.  Nothing outside R is written.
"""
import copy
import glob
import hashlib
import json
import os
import pickle
import re
import shutil
import subprocess
import sys
import time

import numpy as np

R = os.path.abspath(sys.argv[1])
H = os.path.join(R, 'h')
P = os.path.join(R, 'payload')
LIVE = '/home/thsxw/wf_train'
T = '/tmp3/thsxw_wf'
PY = '/home/thsxw/cl464/venv310/bin/python'
MAP_FROM = '/mnt/disk1/thsxw/cl447_wayformer_h5/h5'
RESULTS = []


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def put(path, text):
    with open(path, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)


def result(case, ok, detail):
    RESULTS.append((case, ok))
    print('CASE %-34s %s %s' % (case, 'OK  ' if ok else 'FAIL', detail), flush=True)


def once(text, old, new):
    assert text.count(old) == 1, (old, text.count(old))
    return text.replace(old, new)


AUTO = {re.search(r'batch-(\d{4})', r['root_id']).group(1): r['h_count']
        for r in json.load(open(os.path.join(P, 'autobot_ref.json'), encoding='utf-8'))['fields']['train_roots']['value']}


def product(batch):
    return 'train-s02-batch-%s-wayformer-full%s' % (batch, {'0001': '-a2', '0011': '-a3'}.get(batch, ''))


def make_base():
    base, dummy = {}, np.array([[0.0, 0.0, -1.0]])
    for tag, batch, name, n in ([('p', b, product(b), AUTO[b]) for b in sorted(AUTO)] +
                                [('dup', '0006', 'train-s02-batch-0006-wayformer-full-a9', AUTO['0006']),
                                 ('short', '0007', product('0007'), AUTO['0007'] - 1)]):
        d = os.path.join(R, 'base', tag, name)
        os.makedirs(d)
        with open(os.path.join(d, '0.h5'), 'xb') as f:
            f.write(('CL471 supplement 05 stand-in, not HDF5: %s %s\n' % (tag, name)).encode())
        path = '%s/%s/0.h5' % (MAP_FROM, name)
        listing = {'train-s02-batch-%s_sample-0-0-%d' % (batch, i): {'kalman_difficulty': dummy, 'h5_path': path} for i in range(n)}
        with open(os.path.join(d, 'file_list.pkl'), 'xb') as f:
            pickle.dump(listing, f, protocol=4)
        base[(tag, batch)] = {'name': name, 'dir': d, 'n': n, 'h5': sha(os.path.join(d, '0.h5')),
                              'fl': sha(os.path.join(d, 'file_list.pkl'))}
    print('BASE %d stand-in roots, %d records in the 20' % (len(base), sum(AUTO.values())), flush=True)
    return base


def selection(base, data):
    s = [base[('p', b)] for b in sorted(AUTO)]
    if data in ('missing', 'dup20'):
        s = [x for x in s if x is not base[('p', '0007')]]
    if data in ('dup', 'dup20'):
        s.append(base[('dup', '0006')])
    if data == 'short':
        s = [base[('short', '0007')] if x is base[('p', '0007')] else x for x in s]
    return sorted(s, key=lambda x: (x['name'].split('-batch-')[1][:4], x['name']))


def empty_world(name, inject=None):
    """The live layout as found (records/s05_layout_142_v1.txt): w/{configs,control,entry,frozen,logs,tools}; no write domain."""
    root = os.path.join(R, 'worlds', name)
    w = os.path.join(root, 'w')
    for d in ('configs', 'control', 'frozen', 'logs', 'tools', 'refs'):  # refs is the one new directory a deployment adds
        os.makedirs(os.path.join(w, d))
    for d in ('repack/lzf', 'repack/markers', 'xfer/markers', 'formal_logs'):
        os.makedirs(os.path.join(root, d))
    os.mkdir(os.path.join(w, 'entry'))
    for src in glob.glob(LIVE + '/entry/*.py'):
        shutil.copyfile(src, os.path.join(w, 'entry', os.path.basename(src)))
    for rel in ('GATES_PASSED.json', 'configs/gate2b_s1_pin.json', 'configs/approved_env_exceptions_142.json'):
        shutil.copyfile(os.path.join(LIVE, rel), os.path.join(w, rel))
    shutil.copyfile(os.path.join(P, 'autobot_ref.json'), os.path.join(w, 'refs', 'autobot_formal-s20261007-v1.json'))
    for tool in ('formal_daemon_v3_1.py', 'launch_preconditions_v1.py'):
        shutil.copyfile(os.path.join(P, tool), os.path.join(w, 'tools', tool))
    shutil.copyfile(LIVE + '/tools/formal_daemon.py', os.path.join(w, 'tools', 'formal_daemon_v2.py'))
    lzf = os.path.join(root, 'repack', 'lzf')
    t = open(LIVE + '/tools/make_frozen.py', encoding='utf-8').read()
    t = once(t, "L = '%s/repack/lzf'" % T, "L = '%s'" % lzf)
    t = once(t, "XM = '%s/xfer/markers'" % T, "XM = '%s/xfer/markers'" % root)
    t = once(t, "RM = '%s/repack/markers'" % T, "RM = '%s/repack/markers'" % root)
    put(os.path.join(w, 'tools', 'make_frozen.py'), t)
    t = open(LIVE + '/tools/make_config.py', encoding='utf-8').read()
    t = once(t, "kv.get('entry_dir', '%s/entry')" % LIVE, "kv.get('entry_dir', '%s/entry')" % w)
    t = once(t, "FROZEN = '%s/frozen'" % LIVE, "FROZEN = '%s/frozen'" % w)
    t = once(t, "'cache_path': '%s/repack'" % T, "'cache_path': '%s/repack'" % root)
    t = once(t, "'to_prefix': '%s/repack/lzf'" % T, "'to_prefix': '%s'" % lzf)
    if inject == 'batch64':
        t = once(t, "'train_batch_size': 128", "'train_batch_size': 64")
    if inject == 'epoch100':
        t = once(t, "'max_epochs': 150,", "'max_epochs': 100,")
    put(os.path.join(w, 'tools', 'make_config.py'), t)
    return root


def world(base, name, data='ok', inject=None):
    root = empty_world(name, inject)
    lzf, lines = os.path.join(root, 'repack', 'lzf'), []
    for x in selection(base, data):
        d = os.path.join(lzf, x['name'])
        os.mkdir(d)
        for n in ('0.h5', 'file_list.pkl'):
            os.link(os.path.join(x['dir'], n), os.path.join(d, n))  # stand-in files of R only
        rep = json.dumps({'dst': os.path.join(d, '0.h5'), 'stand_in': True})
        ver = json.dumps({'groups_compared': x['n'], 'differences': 0})
        put(os.path.join(root, 'repack', 'markers', x['name'] + '.ok'), 'REPACK %s\nVERIFY %s\n' % (rep, ver))
        put(os.path.join(root, 'xfer', 'markers', x['name'] + '.verified'), hashlib.sha256(x['name'].encode()).hexdigest() + '\n')
        lines += ['%s  %s/0.h5' % (x['h5'], x['name']), '%s  %s/file_list.pkl' % (x['fl'], x['name'])]
    put(os.path.join(lzf, 'SHA256SUMS_LZF.txt'), '\n'.join(lines) + '\n')
    return root


def freeze(root, names):
    """For worlds that start after prepare: the world's make_frozen, then a freeze record in the daemon's format."""
    w = os.path.join(root, 'w')
    p = subprocess.run([PY, '-B', w + '/tools/make_frozen.py', w + '/entry', w + '/frozen', 'f20'] + names, capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    out = json.loads(p.stdout.strip().splitlines()[-1])
    return out


def seed_state(root, out, where):
    w = os.path.join(root, 'w')
    sums = os.path.join(root, 'repack', 'lzf', 'SHA256SUMS_LZF.txt')
    files = {'manifest': {'path': out['manifest'], 'sha256': out['manifest_sha256']},
             'roots_record': {'path': out['roots_record'], 'sha256': out['roots_sha256']},
             'train_roots': {'path': out['train_roots'], 'sha256': sha(out['train_roots'])},
             'sums': {'path': sums, 'sha256': sha(sums)}}
    rec = w + '/frozen/FREEZE_RECORD_f20.json'
    put(rec, json.dumps({'schema': 'cl471-freeze-record-v1', 'files': files}, indent=1, sort_keys=True))
    runs = {}
    if where == 'restart':
        runs['formal-s20261007-v1'] = {'seed': 20261007, 'card': 'mig0', 'version': 1, 'pid': 0, 'state': 'interrupted_unused',
                                       'restart_pending': True, 'started': 'stand-in'}
    if where == 'third':
        runs['formal-s20261006-v1'] = {'seed': 20261006, 'card': 'gpu1', 'version': 1, 'pid': 0, 'state': 'finished', 'started': 'stand-in'}
    put(w + '/daemon_state.json', json.dumps({'prepared': True, 'runs': runs, 'reported': {}, 'third_started': False, 'peaks': {},
                                              'freeze': {'path': rec, 'sha256': sha(rec)}}, indent=1, sort_keys=True))
    os.mkdir(os.path.join(root, 'train'))  # prepare would have created it


def seeded(base, name, where, data='ok', inject=None):
    root = world(base, name, data, inject)
    seed_state(root, freeze(root, [x['name'] for x in selection(base, data)]), where)
    return root


def run(root, mode, limit, n=1):
    log = os.path.join(root, 'harness_%d.log' % n)
    with open(log, 'x') as f:
        try:
            rc = subprocess.run([PY, '-B', os.path.join(H, 's06_harness_v1.py'), root, mode, str(limit)], stdout=f, stderr=subprocess.STDOUT,
                                timeout=5400).returncode
        except subprocess.TimeoutExpired:
            rc = 'timeout'
    text = open(log, errors='replace').read()
    path = os.path.join(root, 'w', 'daemon_state.json')
    state = json.load(open(path)) if os.path.exists(path) else {}
    sp = os.path.join(root, 'spawned.jsonl')
    return {'rc': rc, 'log': text, 'state': state,
            'spawned': [json.loads(l)['rid'] for l in open(sp)] if os.path.exists(sp) else [],
            'alerts': sorted(os.path.basename(p) for p in glob.glob(os.path.join(root, 'train', 'ALERT_*'))),
            'checked': sorted(os.path.basename(p) for p in glob.glob(os.path.join(root, 'w', 'logs', '*.preconditions.txt')))}


def expect_blocked(case, root, where, needles, latch=True):
    a = run(root, 'stub', 2)
    b = a['state'].get('blocked') or {}
    missing = [n for n in needles if n not in b.get('reason', '')]
    ok = (a['rc'] == 0 and not a['spawned'] and b.get('where') == where and not missing
          and a['alerts'] == ['ALERT_PRECONDITION_%s.txt' % where])
    detail = 'spawned=%d blocked=%s alerts=%s not_found=%s' % (len(a['spawned']), b.get('where'), a['alerts'], missing)
    if latch:
        c = run(root, 'stub', 2, n=2)
        held = not c['spawned'] and c['state'].get('blocked') == b and c['checked'] == a['checked']
        ok = ok and held
        detail += ' held_after_daemon_restart=%s' % held
    first = next((l for l in b.get('reason', '').splitlines() if l.startswith('REFUSE') and all(n in l for n in needles[:1])), '')
    result(case, ok, detail + (' | ' + first[:150] if first else ''))


DEFECTS = [('missing', 'missing', None, ["missing ['0007']", 'REFUSE BATCH']),
           ('duplicate', 'dup', None, ["repeated ['0006']", 'REFUSE BATCH']),
           ('one_short', 'short', None, ['REFUSE COUNT: frozen train roots: batch 0007 has', 'REFUSE COUNT: frozen manifest has']),
           ('batch64', 'ok', 'batch64', ['REFUSE FIELD: train_batch_size: found 64']),
           ('epoch100', 'ok', 'epoch100', ['REFUSE FIELD: max_epochs: found 100']),
           ('manifest_sha', 'ok', None, ['REFUSE FROZEN: manifest'])]


def part_a(base):
    root = world(base, 'A_natural')
    put(os.path.join(root, 'children.json'), json.dumps({'formal-s20261007-v1': 'interrupted'}))
    a = run(root, 'stub', 40)
    want = ['formal-s20261006-v1', 'formal-s20261007-v1', 'formal-s20261007-v2', 'formal-s20261008-v1']
    where = {k: v['where'] for k, v in a['state'].get('launch_records', {}).items()}
    okfiles = [open(p).read().strip().splitlines()[-1].startswith('PRECONDITIONS_OK')
               for p in sorted(glob.glob(root + '/w/logs/*.preconditions.txt'))]
    states = {k: v['state'] for k, v in a['state'].get('runs', {}).items()}
    ok = (a['rc'] == 0 and sorted(a['spawned']) == want and where == dict(zip(want, ['first', 'first', 'restart', 'third']))
          and okfiles == [True] * 4 and not a['alerts'] and 'loop error' not in a['log'] and 'all three seeds finished' in a['log']
          and sorted(states.values()) == ['finished'] * 3 + ['interrupted_unused'])
    result('A natural, three paths', ok, 'spawned=%s paths=%s ok_logs=%d alerts=%s' % (a['spawned'], sorted(where.values()), sum(okfiles), a['alerts']))


def part_matrix(base):
    expected = {'first': ['formal-s20261006-v1', 'formal-s20261007-v1'], 'restart': ['formal-s20261007-v2'], 'third': ['formal-s20261008-v1']}
    for where in ('first', 'restart', 'third'):
        root = seeded(base, 'M_none_' + where, where)
        a = run(root, 'stub', 1)
        result('M none / ' + where, a['rc'] == 0 and a['spawned'] == expected[where] and not a['state'].get('blocked') and not a['alerts'],
               'spawned=%s preconditions=%d' % (a['spawned'], len(a['checked'])))
        for tag, data, inject, needles in DEFECTS:
            root = seeded(base, 'M_%s_%s' % (tag, where), where, data, inject)
            if tag == 'manifest_sha':
                with open(root + '/w/frozen/frozen_h_manifest_f20.jsonl', 'a') as f:
                    f.write('\n')  # the injected change after the freeze, in this stand-in only
            expect_blocked('M %s / %s' % (tag, where), root, where, needles)


def part_natural(base):
    expect_blocked('N 19 batches', world(base, 'N_19', 'missing'), 'prepare', ['AssertionError'])
    expect_blocked('N 21 with a repeat', world(base, 'N_21', 'dup'), 'prepare', ['AssertionError'])
    expect_blocked('N 20 names, one batch twice', world(base, 'N_dup20', 'dup20'), 'first', ["repeated ['0006']", "missing ['0007']"])
    expect_blocked('N one record short', world(base, 'N_short', 'short'), 'first', ['REFUSE COUNT: frozen train roots: batch 0007 has'])
    root = world(base, 'N_existing')
    put(root + '/w/frozen/train_roots_f20.json', '[]\n')
    expect_blocked('N frozen file already there', root, 'prepare', ['not overwriting'])


def part_extra(base):
    root = seeded(base, 'X_pair', 'first')
    put(root + '/w/control/formal-s20261007-v1.stop_request.json', '{}\n')
    expect_blocked('X second of pair refused', root, 'first', ['REFUSE PATH: a stop request'])
    root = seeded(base, 'X_pin', 'restart')
    with open(root + '/w/tools/launch_preconditions_v1.py', 'a') as f:
        f.write('# changed in this stand-in\n')
    expect_blocked('X checker bytes changed', root, 'restart', ['is not the pinned'])
    root = seeded(base, 'X_sums', 'third')
    with open(root + '/repack/lzf/SHA256SUMS_LZF.txt', 'a') as f:
        f.write('\n')
    expect_blocked('X sums changed after freeze', root, 'third', ['REFUSE FROZEN: sums'])
    root = seeded(base, 'X_domain', 'restart')
    os.rename(root + '/train', root + '/train_set_aside')  # this stand-in's own empty directory, kept under another name
    expect_blocked('X write domain absent', root, 'restart', ['REFUSE PATH: write domain'])

    root = seeded(base, 'X_fields', 'first')
    a = run(root, 'stub', 1)
    w = root + '/w'
    rec = a['state']['launch_records']['formal-s20261006-v1']
    doc = json.load(open(rec['config'], encoding='utf-8'))

    def direct(case, edit=None, needle=None, **over):
        cfg, csha = rec['config'], rec['config_sha256']
        if edit:
            d = copy.deepcopy(doc)
            edit(d['fields'])
            cfg = '%s/configs/x_%s.json' % (w, case)
            put(cfg, json.dumps(d, ensure_ascii=False, indent=1, sort_keys=True))
            csha = sha(cfg)
        opt = {'work': w, 'lzf': root + '/repack/lzf', 'out': root + '/train', 'markers': root + '/repack/markers',
               'xfer-markers': root + '/xfer/markers', 'freeze': a['state']['freeze']['path'], 'freeze-sha256': a['state']['freeze']['sha256'],
               'config': cfg, 'config-sha256': csha, 'application': rec['application'], 'application-sha256': rec['application_sha256'],
               'seed': '20261006', 'card': 'gpu1', 'version': '1'}
        opt.update({k.replace('_', '-'): v for k, v in over.items()})
        argv = [PY, '-B', w + '/tools/launch_preconditions_v1.py']
        for k, v in opt.items():
            argv += ['--' + k, v]
        p = subprocess.run(argv, capture_output=True, text=True)
        put('%s/logs/direct_%s.txt' % (w, case), p.stdout + p.stderr)
        last = p.stdout.strip().splitlines()[-1] if p.stdout.strip() else ''
        if needle is None:
            result('X ' + case, p.returncode == 0 and last == 'PRECONDITIONS_OK ' + csha, last[:100])
        else:
            result('X ' + case, p.returncode == 3 and needle in p.stdout, '%s; found %r=%s' % (last, needle, needle in p.stdout))

    def setv(key, value):
        return lambda f: f[key].__setitem__('value', value)

    def swap_counts(f):
        r = f['train_roots']['value']
        r[1]['h_count'], r[2]['h_count'] = r[2]['h_count'], r[1]['h_count']

    direct('unaltered')
    direct('workers4', setv('load_num_workers', 4), 'REFUSE FIELD: load_num_workers')
    direct('pin_false', setv('pin_memory', False), 'REFUSE FIELD: pin_memory')
    direct('deterministic', setv('deterministic', True), 'REFUSE FIELD: deterministic')
    direct('batch_as_float', setv('train_batch_size', 128.0), 'REFUSE FIELD: train_batch_size')
    direct('two_devices', setv('devices', [0, 1]), 'REFUSE FIELD: devices')
    direct('precision16', setv('precision', '16-mixed'), 'REFUSE FIELD: precision')
    direct('shuffle', setv('train_shuffle', True), 'REFUSE FIELD: train_shuffle')
    direct('lr', setv('learning_rate', 0.0002), 'REFUSE FIELD: learning_rate')
    direct('extra_field', lambda f: f.__setitem__('num_nodes', {'value': 1}), 'REFUSE FIELD: num_nodes')
    direct('counts_swapped', swap_counts, 'REFUSE COUNT: config train roots')
    direct('config_sha_differs', None, 'REFUSE FROZEN: config', config_sha256='0' * 64)
    direct('freeze_sha_differs', None, 'REFUSE FROZEN: freeze record', freeze_sha256='0' * 64)
    direct('seed_on_wrong_card', None, 'not in the ruled schedule', card='mig0')


def cards_idle():
    q = subprocess.run(['nvidia-smi', '--query-gpu=memory.used', '--format=csv,noheader,nounits'], capture_output=True, text=True).stdout.split()
    a = subprocess.run(['nvidia-smi', '--query-compute-apps=pid', '--format=csv,noheader'], capture_output=True, text=True).stdout.strip()
    return len(q) == 2 and all(int(x) <= 1024 for x in q) and not a


def last_json(path):
    if not os.path.exists(path):
        return {}
    rows = [l for l in open(path, errors='replace').read().splitlines() if l.startswith('{')]
    return json.loads(rows[-1]) if rows else {}


def part_b(base):
    if not cards_idle():
        result('B real child', False, 'cards not idle: not run')
        return
    root = world(base, 'B_real_v3')
    a = run(root, 'real', 240)
    want = ['formal-s20261006-v1', 'formal-s20261007-v1', 'formal-s20261007-v2', 'formal-s20261008-v1', 'formal-s20261008-v2']
    res = {r: last_json('%s/formal_logs/%s.out' % (root, r)) for r in want}
    reached = all(v.get('rehearsal') and v.get('roots') == 20 and v.get('records') == 705832 and v.get('reserved') and v.get('exit_code') == 0
                  and v.get('output_root_exists') is False for v in res.values())
    ok = (a['rc'] == 0 and sorted(a['spawned']) == want and reached and a['alerts'] == ['ALERT_20261007.txt', 'ALERT_20261008.txt']
          and len(a['checked']) == 5 and not a['state'].get('blocked') and 'loop error' not in a['log']
          and not glob.glob(root + '/train/formal-*/'))
    result('B real child, three paths', ok, 'spawned=%s all_reserved=%s alerts=%s' % (a['spawned'], reached, a['alerts']))
    for r, v in res.items():
        print('  B', r, json.dumps({k: v.get(k) for k in ('status', 'exit_code', 'roots', 'records', 'output_root_exists', 'stopped', 'refused')}), flush=True)

    if not cards_idle():
        result('B0 v2 defect', False, 'cards not idle: not run')
        return
    root = world(base, 'B0_real_v2')
    a = run(root, 'real_v2', 80)
    res = [last_json('%s/w/logs/formal-s%d-v1.out' % (root, s)) for s in (20261006, 20261007)]
    ok = (len(a['spawned']) == 2 and all('unreadable' in str(v.get('stopped')) for v in res) and not a['alerts'] and 'loop error' in a['log'])
    result('B0 v2 defect reproduced', ok, 'spawned=%d exit_codes=%s alerts=%d loop_errors=%d restarts=%d'
           % (len(a['spawned']), [v.get('exit_code') for v in res], len(a['alerts']), a['log'].count('loop error'), max(len(a['spawned']) - 2, 0)))


def part_c():
    root = empty_world('C_real12')
    lzf, live = os.path.join(root, 'repack', 'lzf'), T + '/repack/lzf'
    names = sorted((os.path.basename(p)[:-3] for p in glob.glob(T + '/repack/markers/*.ok')), key=lambda p: p.split('-batch-')[1][:4])
    if len(names) != 12:
        result('C real roots', False, '%d roots present, the case is written for 12: not run' % len(names))
        return
    for p in names:
        os.mkdir(os.path.join(lzf, p))
        for n in ('0.h5', 'file_list.pkl'):
            os.symlink('%s/%s/%s' % (live, p, n), os.path.join(lzf, p, n))
        put('%s/repack/markers/%s.ok' % (root, p), open('%s/repack/markers/%s.ok' % (T, p)).read().replace(live, lzf))
        put('%s/xfer/markers/%s.verified' % (root, p), open('%s/xfer/markers/%s.verified' % (T, p)).read())
    out = freeze(root, names)
    rows = {r['root_id']: r for r in json.load(open(out['roots_record']))['roots']}
    put(lzf + '/SHA256SUMS_LZF.txt', ''.join('%s  %s/0.h5\n%s  %s/file_list.pkl\n' % (rows[p]['artifact_sha256'], p, rows[p]['file_list_sha256'], p) for p in names))
    seed_state(root, out, 'first')
    a = run(root, 'stub', 1)
    log = root + '/w/logs/formal-s20261006-v1.preconditions.txt'
    lines = [l for l in open(log).read().splitlines() if l.startswith('REFUSE ')] if os.path.exists(log) else []
    allowed = ('REFUSE BATCH: frozen train roots: 12 roots', 'REFUSE COUNT: frozen train roots: sum 412269',
               'REFUSE COUNT: frozen manifest has 412269 rows', 'REFUSE BATCH: frozen manifest does not hold',
               'REFUSE BATCH: config train roots: 12 roots', 'REFUSE COUNT: config train roots: sum 412269')
    ok = not a['spawned'] and len(lines) == len(allowed) and all(any(l.startswith(x) for l in lines) for x in allowed)
    result('C real 12 roots', ok, '%d refusal lines, %d expected' % (len(lines), len(allowed)))
    for l in lines:
        print('  C', l[:200], flush=True)
    name = 'acceptance_train-s02-batch-0001-wayformer-full-a2.json'
    mine = open('%s/w/frozen/%s' % (root, name), 'rb').read().replace(lzf.encode(), live.encode())
    result('C acceptance 0001 rewrite identical', mine == open('%s/frozen/%s' % (LIVE, name), 'rb').read(), '%d bytes' % len(mine))


def main():
    print('START', time.strftime('%Y-%m-%dT%H:%M:%S%z'), R, flush=True)
    for f in sorted(glob.glob(P + '/*') + glob.glob(H + '/*')):
        print('INPUT', sha(f), f, flush=True)
    for d in ('worlds', 'base'):
        os.mkdir(os.path.join(R, d))
    base = make_base()
    for part in (part_a, part_matrix, part_natural, part_extra, part_b):
        try:
            part(base)
        except Exception as exc:
            result(part.__name__, False, 'driver error %r' % exc)
    try:
        part_c()
    except Exception as exc:
        result('part_c', False, 'driver error %r' % exc)
    bad = [c for c, ok in RESULTS if not ok]
    print('REHEARSAL_RESULT %s cases=%d failed=%d %s' % ('FAIL' if bad else 'PASS', len(RESULTS), len(bad), bad), flush=True)
    print('END', time.strftime('%Y-%m-%dT%H:%M:%S%z'), flush=True)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
