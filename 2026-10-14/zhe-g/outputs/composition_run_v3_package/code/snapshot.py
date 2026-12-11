"""Read-only stat snapshot of the existing directories this run reads (size and mtime_ns per file).

usage: snapshot.py take <out.json.gz>
       snapshot.py compare <before.json.gz> <after.json.gz> <out.json>
Never opens file contents; never writes outside composition_run_v3.
"""
import gzip, json, os, sys, time

ROOTS = ['/root/autodl-tmp/data_size_learning_curve_v1', '/root/autodl-tmp/h_run_v1',
         '/root/autodl-tmp/matching_subset_v1', '/root/autodl-tmp/confirmation_assets_v1',
         '/root/autodl-tmp/selector_selection_conditioned_v1', '/root/autodl-tmp/new_log_seed_workspace_v1',
         '/root/autodl-tmp/envs', '/root/autodl-tmp/composition_run_v2']   # r3: the stopped v2 root is only read
OWN = '/root/autodl-tmp/composition_run_v3'


def check(c, m):
    if not c:
        raise SystemExit('CHECK FAILED: ' + m)


def own(path):
    p = os.path.abspath(path)
    check(p.startswith(OWN + os.sep), 'write outside run root: ' + p)
    check(not os.path.exists(p), 'output exists: ' + p)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    return p


def take(out):
    snap = {'utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'roots': {}}
    for r in ROOTS:
        if not os.path.isdir(r):
            snap['roots'][r] = 'MISSING'
            continue
        ent = {}
        for dp, dn, fn in os.walk(r, followlinks=False):
            dn.sort()
            for f in sorted(fn):
                p = os.path.join(dp, f)
                try:
                    st = os.lstat(p)
                except FileNotFoundError:
                    continue
                ent[os.path.relpath(p, r)] = [st.st_size, st.st_mtime_ns]
        snap['roots'][r] = ent
    with gzip.open(own(out), 'wt', encoding='utf-8') as h:
        json.dump(snap, h)
    print('snapshot', out, {r: (v if isinstance(v, str) else len(v)) for r, v in snap['roots'].items()})


def compare(a, b, out):
    with gzip.open(a, 'rt', encoding='utf-8') as h:
        A = json.load(h)
    with gzip.open(b, 'rt', encoding='utf-8') as h:
        B = json.load(h)
    res = {'before_utc': A['utc'], 'after_utc': B['utc'], 'roots': {}}
    same = True
    for r in ROOTS:
        x, y = A['roots'].get(r), B['roots'].get(r)
        if isinstance(x, str) or isinstance(y, str):
            d = {'before': x if isinstance(x, str) else 'present', 'after': y if isinstance(y, str) else 'present'}
            same = same and x == y
        else:
            added = sorted(set(y) - set(x)); removed = sorted(set(x) - set(y))
            changed = sorted(k for k in set(x) & set(y) if x[k] != y[k])
            d = {'files': len(y), 'added': added[:200], 'removed': removed[:200], 'changed': changed[:200],
                 'n_added': len(added), 'n_removed': len(removed), 'n_changed': len(changed)}
            same = same and not (added or removed or changed)
        res['roots'][r] = d
    res['result'] = 'IDENTICAL' if same else 'DIFFERENT'
    with open(own(out), 'w', encoding='utf-8') as h:
        json.dump(res, h, indent=1)
    print('compare', res['result'])


if __name__ == '__main__':
    if sys.argv[1] == 'take':
        take(sys.argv[2])
    elif sys.argv[1] == 'compare':
        compare(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        raise SystemExit('usage')
