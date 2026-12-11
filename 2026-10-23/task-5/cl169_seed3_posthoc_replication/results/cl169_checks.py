"""CL169 helper checks (no analysis computation).

  t2make OUTDIR SUMMARY T2_B2  - writes the two deliberately wrong reconciliation-target files for wrapper test 2:
                                 SUMMARY_wrong.json (aggregate H_w_mm total + 1.0) and T2_B2_wrong.csv (W row value + 1.0).
  compare NEWDIR OLDDIR F...   - SHA of each file in both dirs; RUN_CHECKS.json: every differing key path (values not printed).
  gate T1_155 T1_158 T2_155_RC T2_158_RC STAGE_RC
                               - tests passed, test 1 identical except run-time metadata keys, test 2 rc = 3 for both.
"""
import csv
import hashlib
import io
import json
import os
import sys

META_KEYS = {'/started', '/finished'}


def h(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest() if os.path.exists(p) else None


def paths(o, p=''):
    if isinstance(o, dict):
        out = {}
        for k, v in o.items():
            out.update(paths(v, p + '/' + k))
        return out
    return {p: o}


def t2make(outdir, summary, t2):
    os.makedirs(outdir, exist_ok=True)
    s = json.load(open(summary, encoding='utf-8'))
    s['aggregate']['H_w_mm']['total'] = s['aggregate']['H_w_mm']['total'] + 1.0
    with open(os.path.join(outdir, 'SUMMARY_wrong.json'), 'w', encoding='utf-8') as f:
        json.dump(s, f, indent=1, sort_keys=True)
    with open(t2, newline='', encoding='utf-8') as f:
        rows = list(csv.reader(f))
    hdr = rows[0]
    ci, cm, cs, cv = (hdr.index(k) for k in ('item', 'metric', 'stat', 'value'))
    hit = [r for r in rows[1:] if r[ci] == 'W (worst loss)' and r[cm] == 'Top-1 ADE' and r[cs] == 'day-equal mean']
    if len(hit) != 1:
        raise SystemExit('W row not unique')
    hit[0][cv] = repr(float(hit[0][cv]) + 1.0)
    buf = io.StringIO()
    csv.writer(buf, lineterminator='\n').writerows(rows)
    with open(os.path.join(outdir, 'T2_B2_wrong.csv'), 'w', newline='', encoding='utf-8') as f:
        f.write(buf.getvalue())
    print(json.dumps({'changed': ['SUMMARY aggregate/H_w_mm/total + 1.0', 'T2_B2 W (worst loss) Top-1 day-equal mean + 1.0'],
                      'SUMMARY_wrong.json': h(os.path.join(outdir, 'SUMMARY_wrong.json')),
                      'T2_B2_wrong.csv': h(os.path.join(outdir, 'T2_B2_wrong.csv'))}, sort_keys=True))


def compare(new, old, files):
    res = {'new_dir': new, 'old_dir': old, 'files': {}}
    for f in files:
        a, b = os.path.join(new, f), os.path.join(old, f)
        res['files'][f] = {'new': h(a), 'old': h(b), 'identical': h(a) is not None and h(a) == h(b)}
    a, b = os.path.join(new, 'RUN_CHECKS.json'), os.path.join(old, 'RUN_CHECKS.json')
    if os.path.exists(a) and os.path.exists(b):
        x, y = paths(json.load(open(a, encoding='utf-8'))), paths(json.load(open(b, encoding='utf-8')))
        res['run_checks_differing_keys'] = sorted(k for k in set(x) | set(y) if x.get(k) != y.get(k))
    print(json.dumps(res, indent=1, sort_keys=True))


def gate(t1a, t1b, rc155, rc158, stage):
    st = open(stage, encoding='utf-8').read()
    out = {'tests': all(('%s=0' % k) in st for k in ('tests155_rc', 'tests158_rc', 'tests169_rc'))}
    for name, p in (('t1_cl155', t1a), ('t1_cl158', t1b)):
        r = json.load(open(p, encoding='utf-8'))
        files_ok = all(v['identical'] for f, v in r['files'].items() if f != 'RUN_CHECKS.json')
        keys = set(r.get('run_checks_differing_keys', ['missing']))
        out[name] = files_ok and keys <= META_KEYS
        out[name + '_differing_run_check_keys'] = sorted(keys)
    out['t2_cl155_rc'], out['t2_cl158_rc'] = int(rc155), int(rc158)
    out['ok'] = out['tests'] and out['t1_cl155'] and out['t1_cl158'] and out['t2_cl155_rc'] == 3 and out['t2_cl158_rc'] == 3
    print(json.dumps(out, indent=1, sort_keys=True))
    return 0 if out['ok'] else 5


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 't2make':
        t2make(*sys.argv[2:5])
    elif cmd == 'compare':
        compare(sys.argv[2], sys.argv[3], sys.argv[4:])
    elif cmd == 'gate':
        sys.exit(gate(*sys.argv[2:7]))
    else:
        raise SystemExit('unknown command')
