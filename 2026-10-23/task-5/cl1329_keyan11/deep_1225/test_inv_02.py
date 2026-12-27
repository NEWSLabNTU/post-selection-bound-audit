"""Local test of inv_02.py on fixture files (research 11, 2026-12-25).  New fixture folder t0_fix/<label>.
  U1 full run: rc 0, probe refused, END; key lists of the same set are grouped (NDP ids across seeds, AutoBot csv
     window_id = ledger scenario_id, Wayformer REDUCED id = ledger window_id); the replaceable sets are counted; no
     fixture key appears in the output; the npz in a subdirectory is found and its name printed.
  U2 must fail: a copy whose key-format line prints the first key -> the key check of U1 reports a leak.
  U3 must fail: a copy that also opens an unnamed file beside a named json -> ERR PermissionError for that item.
usage: python -I -B test_inv_02.py <label>"""
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PY = sys.executable
PROG = HERE / 'inv_02.py'


def enc(x):
    if isinstance(x, tuple):
        return ['t', [enc(v) for v in x]]
    if isinstance(x, list):
        return ['l', [enc(v) for v in x]]
    if isinstance(x, dict):
        return ['map', [[k, enc(v)] for k, v in x.items()]]
    return x


def build(root):
    keys = ['kq%04dzz' % i for i in range(6)]
    wfk = ['%064x' % (0xabc000 + i) for i in range(6)]
    L = [0, 2, 1, 0, 3, 1]
    items = []
    for s in ('06', '07'):
        p = root / ('t1_%s.jsonl' % s)
        with open(p, 'w', encoding='utf-8', newline='\n') as f:
            for i, k in enumerate(keys):
                f.write(json.dumps(dict(id=k, index=100 + i, outside=list(range(L[i])), actions=[['S0', 0, -1]])) + '\n')
        items.append(('NDP_%s' % s, 'ids_t1', p))
    p = root / 'wq.csv'
    with open(p, 'w', encoding='utf-8', newline='') as f:
        f.write('window_id,L_w,n_occ\n' + ''.join('%s,%d,2\n' % (k, l) for k, l in zip(keys, L)))
    items += [('AB_wq', 'ids_ab', p), ('AB_wqcols', 'csv', p)]
    p = root / 'abidx.json'
    p.write_text(json.dumps([dict(scenario_id=k, superset_index=100 + i, file='w/%s.npz' % k, sha256='0', actions=3)
                             for i, k in enumerate(keys)]), encoding='utf-8')
    items.append(('AB_idx', 'ids_abidx', p))
    rows = tuple((w, list(range(l)), [0.5] * (1 + l)) for w, l in zip(wfk, L))
    b7 = tuple((w, l, 1.0, 2.0, 3.0, None) for w, l in zip(wfk, L))
    z = (1, 2, 3, {'gate': {'pass': True}}, 5, 6, 7, 8, 9, rows, None, b7)
    head = json.dumps(enc(z)).replace('null', 'null')
    hb = head.encode('utf-8')
    p = root / 'REDUCED.bin'
    p.write_bytes(len(hb).to_bytes(8, 'big') + hb)
    items += [('WF_red', 'ids_wf', p), ('WF_redsig', 'reduced', p)]
    p = root / 'wfidx.json'
    p.write_text(json.dumps(dict(windows=[dict(window_id=w, shard_sha256='0', slot_ids=[1, None],
                                               candidate_ids=list(range(l)), actions=[]) for w, l in zip(wfk, L)])),
                 encoding='utf-8')
    items.append(('WF_idx', 'ids_wfidx', p))
    d = root / 'ledger'
    (d / 'w').mkdir(parents=True)
    np.savez(d / 'w' / ('%s.npz' % keys[0]), traj=np.zeros((3, 6, 30, 2), np.float32), top1=np.zeros(3, np.int16))
    items.append(('AB_shard', 'npzfirst', d))
    p = root / 'meta.json'
    p.write_text(json.dumps({'a': 1, 'b': [1, 2]}), encoding='utf-8')
    (root / 'secret.json').write_text('{}', encoding='utf-8')
    items.append(('META', 'json', p))
    return items, keys + wfk


def run(prog, items):
    args = [a for it in items for a in (it[0], it[1], str(it[2]))]
    r = subprocess.run([PY, '-I', '-B', str(prog)] + args, capture_output=True, text=True, encoding='utf-8',
                       errors='backslashreplace')
    return r.returncode, (r.stdout + r.stderr).replace('\r', '')


def u1_check(rc, out, keys):
    lines = out.splitlines()
    leak = [k for k in keys if k in out]
    same = [l for l in lines if l.startswith('SAMESET')]
    want = [{'NDP_06.id', 'NDP_07.id', 'AB_wq.window_id', 'AB_idx.scenario_id'},
            {'WF_red.b7_0', 'WF_red.rows_0', 'WF_idx.window_id'}, {'NDP_06.index', 'NDP_07.index', 'AB_idx.superset_index'}]
    groups = [set(l.split()[1:]) for l in same]
    keyed = ('NDP_06.id', 'NDP_07.id', 'AB_wq.window_id', 'WF_red.b7_0', 'WF_idx.window_id')
    repl = [l for l in lines if l.startswith('REPL ') and l.split()[1] in keyed]
    ok = (rc == 0 and 'PROBE refused' in lines and lines[-1] == 'END' and not leak and all(w in groups for w in want)
          and len(repl) == 5 and all(' n=4 ' in l for l in repl) and any(l.startswith('NPZDIR') for l in lines)
          and not any(l.startswith('ERR') for l in lines))
    return ok, dict(rc=rc, leak=len(leak), groups=len(groups), repl=len(repl))


def main(label):
    root = HERE / 't0_fix' / label
    root.mkdir(parents=True)
    items, keys = build(root)
    res = []
    rc, out = run(PROG, items)
    (root / 'u1_out.txt').write_text(out, encoding='utf-8')
    ok, info = u1_check(rc, out, keys)
    res.append(('U1', ok, info))
    src = PROG.read_text(encoding='utf-8')
    m2 = src.replace("        return 'types=' + '/'.join(t)\n", "        return 'types=' + '/'.join(t) + str(keys[0])\n", 1)
    m2 = m2.replace("    return 'str len_min=%d", "    return str(keys[0]) + ' str len_min=%d", 1)
    assert m2 != src
    p2 = root / 'mut_leak.py'
    p2.write_text(m2, encoding='utf-8')
    rc2, out2 = run(p2, items)
    ok2, info2 = u1_check(rc2, out2, keys)
    res.append(('U2', not ok2 and info2['leak'] > 0, info2))
    m3 = src.replace("    if kind == 'json':\n        with open(path, 'rb') as f:\n",
                     "    if kind == 'json':\n        open(os.path.join(os.path.dirname(path), 'secret.json'), 'rb').close()\n"
                     "        with open(path, 'rb') as f:\n", 1)
    assert m3 != src
    p3 = root / 'mut_open.py'
    p3.write_text(m3, encoding='utf-8')
    rc3, out3 = run(p3, items)
    hit = [l for l in out3.splitlines() if l.startswith('ERR META PermissionError')]
    res.append(('U3', len(hit) == 1, dict(rc=rc3, hits=len(hit))))
    for name, ok, info in res:
        print(name, 'PASS' if ok else 'FAIL', json.dumps(info, sort_keys=True))
    print('TESTS %d/%d %s' % (sum(1 for r in res if r[1]), len(res), 'PASS' if all(r[1] for r in res) else 'FAIL'))
    return 0 if all(r[1] for r in res) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
