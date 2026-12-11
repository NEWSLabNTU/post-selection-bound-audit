"""CL162 run comparisons: T6 (byte identity), T4 (leakage), T5 (noise / planted), clipping on/off."""
import csv
import json
import os
import sys

POL = ('H_cv', 'G_direct', 'P_del', 'G_rank', 'forced', 'H_cv_tau0')
SYS = ('20261006', '20261007', '20261008')


def load(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def actions(run, p, s):
    with open(os.path.join(run, 'actions', '%s_s%s.csv' % (p, s)), newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def t6(a, b):
    ma, mb = load(os.path.join(a, 'MANIFEST.json')), load(os.path.join(b, 'MANIFEST.json'))
    diff = sorted(k for k in set(ma) | set(mb) if ma.get(k) != mb.get(k))
    return {'files': len(ma), 'identical': not diff, 'differing_files': diff}


def t4(base, shuf, fold):
    out = {'shuffled_fold': fold, 'by_policy': {}}
    ok = True
    for p in POL:
        for s in SYS:
            try:
                A, B = actions(base, p, s), actions(shuf, p, s)
            except FileNotFoundError:
                continue
            same_f = diff_f = diff_o = n_o = 0
            for x, y in zip(A, B):
                kx, ky = (x['act'], x['o'], x['i']), (y['act'], y['o'], y['i'])
                if x['fold'] == str(fold):
                    same_f += kx == ky
                    diff_f += kx != ky
                else:
                    n_o += 1
                    diff_o += kx != ky
            ok &= diff_f == 0
            out['by_policy']['%s_s%s' % (p, s)] = {'fold_windows_same': same_f, 'fold_windows_changed': diff_f,
                                                   'other_windows': n_o, 'other_windows_changed': diff_o}
    out['pass'] = ok
    return out


def u_table(run):
    r = load(os.path.join(run, 'report_P7.json'))
    out = {}
    for p, ent in r['policies'].items():
        row = {'per_system': {s: v['1_U']['value'] for s, v in ent['per_system'].items()},
               'mean': ent.get('mean_of_systems', {}).get('1_U', {}).get('value'),
               'mean_band': ent.get('mean_of_systems', {}).get('1_U', {}).get('band')}
        sn = {s: v.get('selected_not_nested', {}).get('U_optimistic') for s, v in ent['per_system'].items()}
        if any(x is not None for x in sn.values()):
            row['selected_not_nested_per_system'] = sn
            row['nested_le_not_nested_per_system'] = {s: (row['per_system'][s] <= sn[s]) if sn[s] is not None else None
                                                      for s in sn}
        out[p] = row
    out['positive_control'] = r.get('positive_control')
    out['delta_mm'] = r['delta_mm']
    return out


def clip(a, b):
    ma, mb = load(os.path.join(a, 'MANIFEST.json')), load(os.path.join(b, 'MANIFEST.json'))
    diff = sorted(k for k in set(ma) | set(mb) if ma.get(k) != mb.get(k) and k != 'CONFIG.json')
    acts = {}
    for p in POL:
        for s in SYS:
            try:
                A, B = actions(a, p, s), actions(b, p, s)
            except FileNotFoundError:
                continue
            acts['%s_s%s' % (p, s)] = sum((x['act'], x['o'], x['i']) != (y['act'], y['o'], y['i']) for x, y in zip(A, B))
    ua, ub = u_table(a), u_table(b)
    du = {p: {'no_clip': ua[p]['mean'], 'clip': ub[p]['mean']} for p in ua if isinstance(ua[p], dict) and 'mean' in ua[p]}
    return {'differing_files_excluding_config': diff, 'actions_changed_windows': acts, 'U_mean_of_systems': du}


def main(argv):
    kind = argv[0]
    if kind == 't6':
        res = t6(argv[1], argv[2])
    elif kind == 't4':
        res = t4(argv[1], argv[2], int(argv[3]))
    elif kind == 'u':
        res = u_table(argv[1])
    elif kind == 'clip':
        res = clip(argv[1], argv[2])
    else:
        raise SystemExit('unknown comparison')
    print(json.dumps(res, indent=1, sort_keys=True))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
