"""CL189: wrapper for CL176's cl176_cross.py (20dabc5a...).  The original file is not changed or copied.

The wrapper imports the original module, replaces the seed-specific values listed in WRAPPER_BINDING.md and the one
direction dictionary inside read_t3 (CL189 supplement 01, item 4), then calls the original entry point
`main(argv, registered, targets, same_target)`:
  REGISTERED[store_2/3, windows_2/3, b7_2/3, cl168_t3]  <- expected SHAs read from SHA-list / record files
  SEED = {'2': seed_a, '3': seed_b}                     <- --seed-a, --seed-b ('2' / '3' are position roles)
  TARGET['23'], TARGET['32']                           <- CL168 T3_oracle_transfer.csv of this seed pair
  TARGET['22'], TARGET['33']                           <- H-bar from each seed's T1_B1.csv
  SAME_A_TARGET                                        <- CL168 T4_supplement_posthoc.csv, table 4 item 1
  read_t3                                              <- `read_t3` below: line-for-line the original, except that the
                                                          direction dictionary is generated from SEED
No computation is touched.  Staging / copy-on-success exactly as wrap_cl168.py.
Output labels that contain 'seed 2' / 'seed 3' and the per-window column suffixes _2 / _3 are position roles; the
role map is written into WRAPPER_VALUES.json (supplement 01, item 3).
"""
import argparse
import csv
import difflib
import hashlib
import importlib.util
import inspect
import json
import os
import shutil
import sys
import types

CL176_SHA = '20dabc5ac06602f08116a4d72be4981822ed92b9020c1e6b46f78057f0abfc0d'
SAME_ITEM = '1: replaceable windows whose oracle swaps are the same action (both non-abstain)'
H_ITEM = 'H (oracle headroom)'


class WrapStop(Exception):
    pass


# ---- replacement for cl176_cross.read_t3 (compiled against the original module's globals; only the `key = {...}` line
#      differs from the original: the direction strings are generated from the module's SEED instead of written out)
def read_t3(path):
    """CL168 table 3: transfer means (2->3, 3->2) and destination H-bar (self targets)."""
    t = {}
    for r in read_csv(path):
        if r['stat'] != 'day-equal mean':
            continue
        key = {'%s -> %s' % (SEED['2'], SEED['3']): '23', '%s -> %s' % (SEED['3'], SEED['2']): '32'}.get(r['direction'])
        if key is None:
            continue
        if r['item'].startswith('oracle-action transfer'):
            t[key] = float(r['value'])
        elif r['item'] == 'H-bar of the destination seed':
            t[{'23': '33', '32': '22'}[key]] = float(r['value'])
    return t


def bind_read_t3(Y):
    return types.FunctionType(read_t3.__code__, Y.__dict__, 'read_t3', read_t3.__defaults__, read_t3.__closure__)


def read_t3_diff(original_fn):
    a = inspect.getsource(original_fn).splitlines()
    b = inspect.getsource(read_t3).splitlines()
    return list(difflib.unified_diff(a, b, 'cl176_cross.read_t3 (original)', 'wrap_cl176.read_t3 (replacement)', lineterm='', n=0))


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def read_sha_list(path, entry):
    hits = []
    with open(path, encoding='utf-8') as f:
        for line in f:
            line = line.rstrip('\r\n')
            if len(line) < 66 or line[64] != ' ':
                continue
            sha, name = line[:64], line[65:].lstrip(' ')
            if name.startswith('*'):
                name = name[1:]
            if name == entry:
                hits.append(sha)
    if len(set(hits)) != 1:
        raise WrapStop('SHA list %s: entry %r found %d times' % (path, entry, len(hits)))
    return hits[0]


def resolve_expected(spec):
    parts = spec.split('::')
    if parts[0] == 'list' and len(parts) == 3:
        sha = read_sha_list(parts[1], parts[2])
        return sha, {'kind': 'list', 'list_file': parts[1], 'list_file_sha256': sha256_file(parts[1]), 'entry': parts[2]}
    if parts[0] == 'json' and len(parts) == 5:
        jpath, key, lpath, entry = parts[1:]
        want = read_sha_list(lpath, entry)
        got = sha256_file(jpath)
        if got != want:
            raise WrapStop('record %s SHA %s != %s (from %s)' % (jpath, got, want, lpath))
        v = json.load(open(jpath, encoding='utf-8'))
        for k in key.split('.'):
            v = v[k]
        if not (isinstance(v, str) and len(v) == 64):
            raise WrapStop('record %s key %s is not a SHA-256' % (jpath, key))
        return v, {'kind': 'json', 'record_file': jpath, 'record_file_sha256': got, 'key': key, 'list_file': lpath,
                   'list_file_sha256': sha256_file(lpath), 'entry': entry}
    raise WrapStop('bad expected-SHA spec %r' % spec)


def read_rows(path):
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def one(rows, path, **eq):
    hit = [r for r in rows if all(r[k] == v for k, v in eq.items())]
    if len(hit) != 1:
        raise WrapStop('%s: %d rows for %r' % (path, len(hit), eq))
    return hit[0]


def targets_from_files(seed_a, seed_b, t3, t4, t1a, t1b):
    rows3, rows4 = read_rows(t3), read_rows(t4)
    ra, rb = read_rows(t1a), read_rows(t1b)
    tg, src = {}, {}
    for dn, s, d in (('23', seed_a, seed_b), ('32', seed_b, seed_a)):
        lab = '%s -> %s' % (s, d)
        hit = [r for r in rows3 if r['table'] == '3' and r['direction'] == lab and r['stat'] == 'day-equal mean'
               and r['item'].startswith('oracle-action transfer')]
        if len(hit) != 1:
            raise WrapStop('%s: %d transfer rows for %s' % (t3, len(hit), lab))
        tg[dn] = float(hit[0]['value'])
        src[dn] = {'file': t3, 'file_sha256': sha256_file(t3), 'column': 'value',
                   'row': {'table': '3', 'direction': lab, 'stat': 'day-equal mean', 'item': hit[0]['item']}}
    for dn, rows, path in (('22', ra, t1a), ('33', rb, t1b)):
        r = one(rows, path, item=H_ITEM, metric='Top-1 ADE', stratum='all', stat='day-equal mean')
        tg[dn] = float(r['value'])
        src[dn] = {'file': path, 'file_sha256': sha256_file(path), 'column': 'value',
                   'row': {'item': H_ITEM, 'metric': 'Top-1 ADE', 'stratum': 'all', 'stat': 'day-equal mean'}}
    r = one(rows4, t4, table='4', item=SAME_ITEM, direction='both', stat='windows')
    same = int(r['value'])
    src['same'] = {'file': t4, 'file_sha256': sha256_file(t4), 'column': 'value',
                   'row': {'table': '4', 'item': SAME_ITEM, 'direction': 'both', 'stat': 'windows'}}
    return tg, same, src


def load_original(path):
    got = sha256_file(path)
    if got != CL176_SHA:
        raise WrapStop('cl176_cross.py SHA %s != %s' % (got, CL176_SHA))
    spec = importlib.util.spec_from_file_location('cl176_cross', path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


ROLE_INPUTS = (('store_2', 'store_a'), ('store_3', 'store_b'), ('windows_2', 'windows_a'), ('windows_3', 'windows_b'),
               ('b7_2', 'b7_a'), ('b7_3', 'b7_b'), ('cl168_t3', 'cl168_t3'))


def parser():
    ap = argparse.ArgumentParser(description='CL189 wrapper for cl176_cross.py')
    req = ['cl176', 'seed-a', 'seed-b', 'cl172-analysis', 'cl152', 'scorer-dir', 'cl168-t4', 't1b1-a', 't1b1-b',
           'staging', 'out']
    for _, k in ROLE_INPUTS:
        req += [k.replace('_', '-'), 'expect-' + k.replace('_', '-')]
    for k in req:
        ap.add_argument('--' + k, required=True)
    ap.add_argument('--stat-inference')
    ap.add_argument('--city-csv')
    ap.add_argument('--city-json')
    return ap


def run(a):
    if a.seed_a == a.seed_b:
        raise WrapStop('the two seed identifiers are equal')
    for d in (a.staging, a.out):
        if os.path.exists(d) and os.listdir(d):
            raise WrapStop('%s exists and is not empty' % d)
    Y = load_original(a.cl176)
    exp, prov = {}, {}
    for key, arg in ROLE_INPUTS:
        exp[key], prov[key] = resolve_expected(getattr(a, 'expect_' + arg))
    tg, same, src = targets_from_files(a.seed_a, a.seed_b, a.cl168_t3, a.cl168_t4, a.t1b1_a, a.t1b1_b)
    registered = dict(Y.REGISTERED)
    registered.update(exp)
    original_read_t3 = Y.read_t3
    original = {'SEED': dict(Y.SEED), 'TARGET': dict(Y.TARGET), 'SAME_A_TARGET': Y.SAME_A_TARGET,
                'REGISTERED_seed_keys': {k: Y.REGISTERED[k] for k in exp}}
    # ---- value replacement + the read_t3 direction dictionary
    Y.SEED = {'2': a.seed_a, '3': a.seed_b}
    Y.REGISTERED, Y.TARGET, Y.SAME_A_TARGET = registered, tg, same
    Y.read_t3 = bind_read_t3(Y)
    argv = ['--cl172-analysis', a.cl172_analysis, '--cl152', a.cl152, '--scorer-dir', a.scorer_dir,
            '--store-2', a.store_a, '--store-3', a.store_b, '--windows-2', a.windows_a, '--windows-3', a.windows_b,
            '--b7-2', a.b7_a, '--b7-3', a.b7_b, '--cl168-t3', a.cl168_t3, '--out', a.staging]
    for k in ('stat_inference', 'city_csv', 'city_json'):
        if getattr(a, k):
            argv += ['--' + k.replace('_', '-'), getattr(a, k)]
    rc = Y.main(argv, registered, tg, same)
    if rc != 0:
        print('[wrap_cl176] original returned rc=%s; nothing written to %s; staging kept at %s' % (rc, a.out, a.staging),
              file=sys.stderr)
        return rc
    os.makedirs(a.out, exist_ok=True)
    files = sorted(os.listdir(a.staging))
    for fn in files:
        shutil.copyfile(os.path.join(a.staging, fn), os.path.join(a.out, fn))
    values = {
        'wrapper': 'wrap_cl176.py', 'original': {'path': a.cl176, 'sha256': CL176_SHA},
        'role_map': {'role 2 (labels "seed 2", columns *_2, --store-2 ...)': a.seed_a,
                     'role 3 (labels "seed 3", columns *_3, --store-3 ...)': a.seed_b},
        'replaced': {
            'SEED': {'2': a.seed_a, '3': a.seed_b},
            'REGISTERED': {k: {'value': exp[k], 'source': prov[k]} for k in exp},
            'TARGET': {dn: {'value': tg[dn], 'source': src[dn]} for dn in ('23', '32', '22', '33')},
            'SAME_A_TARGET': {'value': same, 'source': src['same']},
            'read_t3': {'replacement': 'wrap_cl176.read_t3, compiled against the cl176_cross module globals',
                        'diff_vs_original': read_t3_diff(original_read_t3)},
        },
        'original_values_before_replacement': original,
        'inputs': {k: getattr(a, k) for _, k in ROLE_INPUTS},
        'staging': a.staging, 'copied_files': files, 'original_rc': rc,
    }
    with open(os.path.join(a.out, 'WRAPPER_VALUES.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(values, f, indent=1, sort_keys=True, ensure_ascii=False)
    print('[wrap_cl176] rc=0; %d files copied to %s' % (len(files), a.out), file=sys.stderr)
    return 0


def main(argv=None):
    a = parser().parse_args(argv)
    try:
        return run(a)
    except WrapStop as e:
        print('[wrap_cl176] STOP: %s' % e, file=sys.stderr)
        return 7


if __name__ == '__main__':
    sys.exit(main())
