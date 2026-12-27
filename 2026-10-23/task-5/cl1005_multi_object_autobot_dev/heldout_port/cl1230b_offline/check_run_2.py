"""Checks of one rehearsal run folder: Q-6 (files, arrays, child), Q-7 (order, seal, main tables equal to the good run), Q-8 (content), Q-10 (names).
usage: python -I -B check_run.py CODE_DIR PRELABEL_CONFIG RUN_DIR OUT.json [GOOD_RUN_DIR]      prints every item; exit 0 only if all hold
       python -I -B check_run.py CODE_DIR PRELABEL_CONFIG --names OUT.json PATH...              Q-10 only, on any files or folders"""
import json
import os
import re
import stat
import sys
from isolation import guard
namespace=globals().get('ordinary_namespace')
code, cfg_path = sys.argv[1:3]
guard(namespace,code,cfg_path,*(sys.argv[4:] if sys.argv[3]=='--names' else sys.argv[3:]))
sys.path.insert(0, code)
import numpy as np  # noqa: E402
import ho_common as U  # noqa: E402
import join_labels as JL  # noqa: E402
cfg = json.load(open(cfg_path))
W = '/home/thsxw/cl999_ho7b_decision'
guard(namespace,W+'/cache',cfg['a1']['root'],cfg['code_r3'])
WORDS = ('阳性', '阴性', 'positive', 'negative')


def tokens():
    c = JL.read_package(cfg['a1']['root'] + '/common.npz')
    rows = [json.loads(x) for x in open(W + '/cache/WINDOWS.jsonl', encoding='utf-8')]
    meta = JL_meta(rows)
    t = {'window key': c['keys'], 'recording': c['recording'], 'vehicle-day': c['day'], 'vehicle': c['vehicle'], 'date': c['date'], 'H5 group': meta}
    return {k: sorted({str(x).encode('utf-8') for x in v}) for k, v in t.items()}


def JL_meta(rows):
    sys.path.insert(0, cfg['code_r3'])
    from cl131 import cache_build as CB
    g = [CB.load_window(W + '/cache', dict(r, npz_file=None))[0].get('h5_group') for r in rows[::50]]
    return [x for x in g if x]


def walk(paths):
    for p in paths:
        guard(namespace,p)
        if os.path.isfile(p):
            yield p
        for d, _, fs in os.walk(p):
            for f in fs:
                yield os.path.join(d, f)


def count(paths, tok):
    """How many different tokens occur in the files (npz members are unpacked first).  Dates are looked for in three spellings."""
    import zipfile
    out = {k: 0 for k in tok}
    for p in walk(paths):
        blobs = [open(p, 'rb').read(), os.path.basename(p).encode()]
        if zipfile.is_zipfile(p):
            with zipfile.ZipFile(p) as z:
                blobs += [z.read(n) for n in z.namelist()]
        for k, ts in tok.items():
            for b in blobs:
                out[k] += found(k, ts, b)
    return out


def found(k, ts, b):
    if k != 'date':
        return sum(t in b for t in ts)
    n = sum(x in b for t in ts for x in (t, t.replace(b'-', b'.')))
    # digits only: eight digits inside a longer run of digits are part of a number (first version of this file counted them)
    return n + sum(re.search(rb'(?<![0-9])' + t.replace(b'-', b'') + rb'(?![0-9])', b) is not None for t in ts)


def planted(tok):
    """Must fail: one name of each class, and a digits-only date, put into a text; each has to be counted."""
    res = {k: found(k, ts, b'{"x": "' + ts[len(ts) // 2] + b'"}') for k, ts in tok.items()}
    res['date, digits only'] = found('date', tok['date'], b'run_' + tok['date'][3].replace(b'-', b'') + b'_x')
    return res


def jl(p):
    return [json.loads(x) for x in open(p, encoding='utf-8')]


def words_in(text):
    return [w for w in WORDS if w in text.lower()]


res, info = {}, {}
tok = tokens()
import audit
targets=sys.argv[5:] if sys.argv[3]=='--names' else [sys.argv[3]]
evidence=audit.ordinary(targets,tok,walk,audit.found)
info['Q10_audit']=evidence
info['strict_raw_pass']=not any(evidence['strict'].values())
info['edited_raw_pass']=not any(evidence['edited'].values())
res['Q-10 reconciled']=evidence['ok'] and audit.planted_dates(tok['date'])
if not res['Q-10 reconciled']:
    os.umask(0o077)
    U.put_json(sys.argv[4],{'results':res,'info':info,'pass':False})
    print(json.dumps(info,ensure_ascii=False))
    sys.exit(4)
info['planted names found'] = planted(tok)
res['Q-10 a planted name of every class is found'] = all(v > 0 for v in info['planted names found'].values())
if sys.argv[3] == '--names':
    out, paths = sys.argv[4], sys.argv[5:]
    info['counts'] = evidence['edited']
    info['must be above 0: the cache list'] = count([W + '/cache/WINDOWS.jsonl'], tok)
    res['Q-10 reconciled scan of the files'] = evidence['ok']
    res['Q-10 the same count finds names in the cache list'] = info['must be above 0: the cache list']['window key'] > 0
else:
    run, out = sys.argv[3:5]
    good = sys.argv[5] if len(sys.argv) > 5 else None
    root, n = run + '/root', cfg['windows']
    E = jl(root + '/run/EVENTS.jsonl')
    stages = [x['stage'] for x in E if x['event'] == 'stage']
    final = [f for f in ('DONE.json', 'STOP.json') if os.path.exists(root + '/run/' + f)]
    fin = json.load(open(root + '/run/' + final[0]))
    info.update(stages=stages, final={k: fin.get(k) for k in ('outcome', 'stage', 'category', 'detail', 'exit_code', 'label_openings', 'windows_read', 'main_sealed', 'seconds', 'child_failures', 'all_action_errors')})
    # Only the isolated ordinary run area is allowed. No retention path is provided.
    files = sorted(os.path.relpath(p, run) for p in walk([run]))
    known = re.compile(r'^(ACCESS_LOG_HO7B_MULTI\.jsonl|root/(RESULTS_MAIN\.json|RESULTS_DESCRIPTIVE\.json|MAIN_SEAL\.json|WRITE_RECEIPT\.json|SCENE_AGGREGATES\.json|'
                       r'run/(EVENTS\.jsonl|ACCESS_HO7B\.jsonl|DONE\.json|STOP\.json)|work/(child_gpu\.json|child_cpu\.json|child\.err)))$')
    info['files'] = [f if known.match(f) else 'unlisted#%d'%i for i,f in enumerate(files)]
    res['Q-6 only the expected files'] = all(known.match(f) for f in files)
    res['Q-10 every file is private (600)'] = all(stat.S_IMODE(os.stat(os.path.join(run, f)).st_mode) == 0o600 for f in files)
    shapes = {}
    for f in files:
        if f.endswith('.npz'):
            with np.load(os.path.join(run, f), allow_pickle=False) as z:
                shapes[f] = {k: list(z[k].shape) for k in z.files}
    info['array shapes'] = {f: sorted({tuple(v) for v in s.values()}) for f, s in shapes.items()}
    res['Q-6 arrays hold one number per window or per action, none per frame'] = all(len(v) == 1 and (v[0] == n or (f.endswith('ALL_ACTION_ERRORS.npz') and k.startswith('error_mm_')))
                                                                                  for f, s in shapes.items() for k, v in s.items())
    child = [x for x in E if x['event'] == 'child_probe'][0]['result']
    info['child probe'] = child
    if child is not None:
        res['Q-6 the child cannot open or see the synthetic label file'] = child == {'probe': child['probe'], 'visible': False} and child['probe'] in ('FileNotFoundError', 'PermissionError')
    conf = [json.load(open(root + '/work/' + f)) for f in ('child_gpu.json', 'child_cpu.json')]
    res['Q-6 the child config names no run folder or ledger outside its refusal list'] = not any(w in json.dumps({k: v for k, v in c.items() if k not in ('deny', 'test')}) for c in conf for w in (run, 'ledger_s', 'private_ho7b', '/h5'))
    info['names'] = evidence['edited']
    res['Q-10 reconciled scan of the run folder'] = evidence['ok']
    if os.path.exists(root + '/MAIN_SEAL.json'):
        seal, R = json.load(open(root + '/MAIN_SEAL.json')), json.load(open(root + '/RESULTS_MAIN.json', encoding='utf-8'))
        res['Q-7 main files equal their seal'] = set(seal)=={'RESULTS_MAIN.json','WRITE_RECEIPT.json'} and all(U.sha_file(root + '/' + f) == d for f, d in seal.items())
        at = [x['event'] if x['event'] != 'stage' else x['stage'] for x in E]
        order = [at.index(x) for x in ('labels_closed', 'check_registered', 'main_scores', 'main_sealed', 'descriptive_forwards')]
        res['Q-7 order: registered check, main result, seal, descriptive'] = order == sorted(order)
        ok = sorted(R['main']) == sorted('S_%d-%s' % (k, b) for k in (2, 3, 5) for b in ('N6', 'S'))
        for c in R['main'].values():
            ok = ok and sorted(c) == ['20261006', '20261007', '20261008', 'average']
            for v in c.values():
                ok = ok and isinstance(v['point'], float) and all(isinstance(v[b][x], float) for b in ('day', 'cluster') for x in ('low', 'high')) and \
                    [p['reference'] for p in v['positions']] == [0.0, 3.1852250056378315] and all(sorted(p) == ['case', 'reference', 'reference_lies'] for p in v['positions'])
        res['Q-8 six contrasts, four rows each, two bands, two reference positions'] = ok
        texts = [open(root + '/' + f, encoding='utf-8').read() for f in ('RESULTS_MAIN.json', 'RESULTS_DESCRIPTIVE.json') if os.path.exists(root + '/' + f)]
        res['Q-8 no verdict word'] = not any(words_in(t) for t in texts)
        res['Q-8 the same search finds a planted word'] = words_in(texts[0] + '阳性') == ['阳性'] and words_in(texts[0] + ' Negative') == ['negative']
        if good:
            G = json.load(open(good + '/root/RESULTS_MAIN.json', encoding='utf-8'))
            same = {k: json.dumps(R[k], sort_keys=True) == json.dumps(G[k], sort_keys=True) for k in ('main', 'against_C_med', 'registered_reproduced', 'acted', 'index_sha256')}
            res['Q-7 main tables equal to those of the good run'] = all(same.values())
            p, q = root + '/RESULTS_DESCRIPTIVE.json', good + '/root/RESULTS_DESCRIPTIVE.json'
            if os.path.exists(p):
                a, b = json.load(open(p)), json.load(open(q))
                res['descriptive tables equal to those of the good run'] = all(json.dumps(a[k], sort_keys=True) == json.dumps(b[k], sort_keys=True) for k in ('gains', 'donor_ratio', 'ratio_to_one_swap', 'additive_approximation'))
    else:
        info['main result'] = 'absent'
os.umask(0o077)
U.put_json(out, {'results': res, 'info': info, 'pass': all(res.values())})
for k, v in res.items():
    print('OK     ' if v else 'NOT OK ', k)
print(json.dumps(info, ensure_ascii=False))
print('PASS' if all(res.values()) else 'FAIL')
sys.exit(0 if all(res.values()) else 4)
