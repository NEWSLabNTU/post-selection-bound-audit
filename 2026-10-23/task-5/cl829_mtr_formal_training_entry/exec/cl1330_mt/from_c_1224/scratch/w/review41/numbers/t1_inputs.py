"""Changed label-free inputs or annotations of the ready set varied_ppp, through parent41.py as on the site. My own copies only.
Usage: t1_inputs.py <case> [...]"""
import hashlib, json, os, sys, time
from pathlib import Path
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent')
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w').resolve()
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import issue41, run41
from store41 import wire
H = lambda b: hashlib.sha256(b).hexdigest()


def changed(folder, name, data):
    p = folder / name
    p.write_bytes(data)
    return dict(path=str(p), sha256=H(data))


def make(case, here, parts):
    more = {}
    stage = [json.loads(x) for x in Path(parts['inputs']['stage']['path']).read_bytes().splitlines()]
    roster = {w['meta']['window_id'] for w in json.loads(Path(parts['inputs']['input']['path']).read_bytes())['windows']}
    if case == 'no_type':                                # one object of one window with two or more candidates has no object_type
        r = next(r for r in stage if r['scenario_id'] in roster and len(r['outside']) >= 2)
        del r['outside'][0]['object_type']
    if case == 'type_words':                             # another vocabulary, as in the WOMD proto
        for r in stage:
            for o in r['context'] + r['outside']:
                o['object_type'] = 'TYPE_' + o['object_type']
    if case in ('no_type', 'type_words'):
        parts['inputs']['stage'] = changed(here, 'stage.jsonl', b''.join(map(wire, stage)))
    if case == 'tolerance':
        more['science'] = dict(tolerance=[0.0, 1e-9], cv_rule='last_two_valid', annotation_absent='empty_set')
    if case == 'tolerance_13':
        more['science'] = dict(tolerance=[1e-13, 1e-9], cv_rule='last_two_valid', annotation_absent='empty_set')
    if case == 'int_ids':                                # selected ids as numbers instead of text; one window the roster does not have
        for s in run41.SEEDS:
            a = json.loads(Path(parts['labels']['seeds'][s]['annotations']['path']).read_bytes())
            for v in a.values():
                v['selected'] = list(range(len(v['selected'])))
            a['not in the roster'] = dict(selected=[1], unresolved='x')
            parts['labels']['seeds'][s]['annotations'] = changed(here, 'annotations_%s.json' % s, wire(a))
    return more


def statistics(root, seed='20261006'):
    p, = (root / ('records_' + seed)).glob('*/F_statistics')
    head = json.loads(p.read_bytes().partition(b'\n')[0])
    return head['table']


def main(case):
    print('==', case, flush=True)
    here = HERE / case
    k = 1
    while (HERE / ('%s_%02d' % (case, k))).exists():
        k += 1
    here = HERE / ('%s_%02d' % (case, k))
    here.mkdir()
    parts = json.loads((W / 'run41/v2/varied_ppp/parts.json').read_bytes())
    more = make(case, here, parts)
    release, sha = issue41.issue(here / 'issue', Q / 'code', parts, root=str(here / 'root'), run=case, **more)
    root, t = here / 'root', time.time()
    for step in ('check', 'prelabel', '20261006'):
        code, said, err, seen = run41.play(root, run41.entry(release, sha, step), {'20261006': ['stage', 'end']})
        print('step %-9s exit %s  %.0f s  %s %s' % (step, code, time.time() - t, [(x.get('step'), x.get('state'), x.get('rc'), x.get('category')) for x in said][-3:], err[-300:]), flush=True)
        if code:
            break
    admin = root / 'admin'
    print('prelabel receipts', sum(p.name.startswith('PRELABEL_') for p in admin.iterdir()), '| access record of 06', (admin / 'ACCESS_20261006.jsonl').exists(), '| handed', (admin / 'HANDED_20261006.json').exists())
    for p in sorted(admin.glob('HOLD_*')):
        x = json.loads(p.read_bytes())
        print(p.name, x['state'], x['allowed'], x['fault']['kind'], x['fault']['where'][-1])
    if (admin / 'HANDED_20261006.json').exists():
        x = json.loads((admin / 'HANDED_20261006.json').read_bytes())
        print('acceptance', x['acceptance'], 'unannotated', x['unannotated'])
        t = statistics(root)
        flat = {}

        def walk(a, at=''):
            if isinstance(a, dict):
                if 'n' in a and 'mean' in a:
                    flat[at] = (a['n'], None if a['mean'] is None else round(a['mean'], 4))
                else:
                    for k, v in a.items():
                        walk(v, at + '/' + k)
        walk(t)
        for k, v in flat.items():
            if 'label_in' in k and any(w in k for w in ('selected_rate', 'main', 'type_', 'matched')):
                print('  ', k, 'n, mean =', v)


for c in sys.argv[1:]:
    main(c)
