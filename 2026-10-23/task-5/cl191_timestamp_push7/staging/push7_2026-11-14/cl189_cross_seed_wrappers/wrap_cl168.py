"""CL189: wrapper for CL168's cl168_cross.py (ed64ad2a...).  The original file is not changed or copied.

The wrapper imports the original module, replaces only the seed-specific values listed in WRAPPER_BINDING.md, then
calls the original entry point `main(argv, registered, recon)`:
  REGISTERED['actions_s'/'windows_s'/'actions_t'/'windows_t']  <- expected SHAs read from SHA-list / record files
  SEED_S, SEED_T                                                 <- --seed-a, --seed-b
  RECON                                                          <- H-bar and H-bar^del read from each seed's T1_B1.csv
  M_MM and classify.__defaults__                                 <- --m-mm (both, asserted equal to RUN_CHECKS m_mm)
No computation is touched.  The original writes into a staging directory; only when it returns 0 are its files copied
byte for byte into --out, together with WRAPPER_VALUES.json.  On any non-zero return nothing is written into --out
and the staging directory is kept.

Expected-SHA specs (CL189 supplement 01, item 1; configurable for seed 1):
  list::<sha-list file>::<entry>                         a line "<sha>  <entry>" of a SHA-list file
  json::<json file>::<dotted key>::<sha-list>::<entry>   a field of a JSON record, after checking the JSON file itself
                                                         against "<sha>  <entry>" of the SHA-list file
"""
import argparse
import csv
import hashlib
import importlib.util
import json
import os
import shutil
import sys

CL168_SHA = 'ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902'
T1B1_ROWS = {'H': 'H (oracle headroom)', 'Hdel': 'H^del (policy-legal deletion oracle)'}


class WrapStop(Exception):
    pass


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
    """Returns (expected sha, provenance dict)."""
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


def read_t1b1(path):
    """H-bar and H-bar^del (Top-1 ADE, all windows) from a CL152-format T1_B1.csv, full precision, by column name."""
    out = {}
    with open(path, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    for q, item in T1B1_ROWS.items():
        hit = [r for r in rows if r['item'] == item and r['metric'] == 'Top-1 ADE' and r['stratum'] == 'all'
               and r['stat'] == 'day-equal mean']
        if len(hit) != 1:
            raise WrapStop('%s: %d rows for %r' % (path, len(hit), item))
        out[q] = float(hit[0]['value'])
    return out, {'file': path, 'file_sha256': sha256_file(path), 'column': 'value',
                 'rows': {q: {'item': it, 'metric': 'Top-1 ADE', 'stratum': 'all', 'stat': 'day-equal mean'}
                          for q, it in T1B1_ROWS.items()}}


def load_original(path):
    got = sha256_file(path)
    if got != CL168_SHA:
        raise WrapStop('cl168_cross.py SHA %s != %s' % (got, CL168_SHA))
    spec = importlib.util.spec_from_file_location('cl168_cross', path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def parser():
    ap = argparse.ArgumentParser(description='CL189 wrapper for cl168_cross.py')
    for k in ('cl168', 'seed-a', 'seed-b', 'actions-a', 'windows-a', 'actions-b', 'windows-b',
              'expect-actions-a', 'expect-windows-a', 'expect-actions-b', 'expect-windows-b', 't1b1-a', 't1b1-b',
              'm-mm', 'cl152', 'stat-inference', 'city-csv', 'scorer-dir', 'staging', 'out'):
        ap.add_argument('--' + k, required=True)
    return ap


def run(a, _test_common=None):
    if a.seed_a == a.seed_b:
        raise WrapStop('the two seed identifiers are equal')
    for d in (a.staging, a.out):
        if os.path.exists(d) and os.listdir(d):
            raise WrapStop('%s exists and is not empty' % d)
    X = load_original(a.cl168)
    m = float(a.m_mm)
    exp, prov = {}, {}
    for role, spec in (('actions_s', a.expect_actions_a), ('windows_s', a.expect_windows_a),
                       ('actions_t', a.expect_actions_b), ('windows_t', a.expect_windows_b)):
        exp[role], prov[role] = resolve_expected(spec)
    ra, pa = read_t1b1(a.t1b1_a)
    rb, pb = read_t1b1(a.t1b1_b)
    registered = dict(X.REGISTERED)
    registered.update(exp)
    if _test_common:                                   # synthetic tests only (not reachable from the CLI)
        registered.update(_test_common)
    recon = {a.seed_a: ra, a.seed_b: rb}
    original = {'SEED_S': X.SEED_S, 'SEED_T': X.SEED_T, 'M_MM': X.M_MM, 'classify_default_m': X.classify.__defaults__[0],
                'RECON': X.RECON, 'REGISTERED_seed_keys': {k: X.REGISTERED[k] for k in exp}}
    # ---- value replacement only
    X.SEED_S, X.SEED_T = a.seed_a, a.seed_b
    X.REGISTERED, X.RECON = registered, recon
    X.M_MM = m
    X.classify.__defaults__ = (m,)
    argv = ['--actions-s', a.actions_a, '--windows-s', a.windows_a, '--actions-t', a.actions_b, '--windows-t', a.windows_b,
            '--cl152', a.cl152, '--stat-inference', a.stat_inference, '--city-csv', a.city_csv, '--scorer-dir', a.scorer_dir,
            '--out', a.staging]
    rc = X.main(argv, registered, recon)
    if rc != 0:
        print('[wrap_cl168] original returned rc=%s; nothing written to %s; staging kept at %s' % (rc, a.out, a.staging),
              file=sys.stderr)
        return rc
    rcj = json.load(open(os.path.join(a.staging, 'RUN_CHECKS.json'), encoding='utf-8'))
    m_checks = rcj['checks']['m_mm']
    if not (X.M_MM == X.classify.__defaults__[0] == m_checks == m):
        print('[wrap_cl168] M_MM / classify default / RUN_CHECKS m_mm disagree; nothing written to %s' % a.out,
              file=sys.stderr)
        return 5
    os.makedirs(a.out, exist_ok=True)
    files = sorted(os.listdir(a.staging))
    for fn in files:
        shutil.copyfile(os.path.join(a.staging, fn), os.path.join(a.out, fn))
    values = {
        'wrapper': 'wrap_cl168.py', 'original': {'path': a.cl168, 'sha256': CL168_SHA},
        'seeds': {'seed_a (original SEED_S, suffix _s)': a.seed_a, 'seed_b (original SEED_T, suffix _t)': a.seed_b},
        'replaced': {
            'SEED_S': a.seed_a, 'SEED_T': a.seed_b,
            'REGISTERED': {k: {'value': exp[k], 'source': prov[k]} for k in exp},
            'RECON': {a.seed_a: {'value': ra, 'source': pa}, a.seed_b: {'value': rb, 'source': pb}},
            'M_MM': {'value': m, 'source': '--m-mm command-line argument %r' % a.m_mm},
            'classify.__defaults__': [m],
        },
        'm_consistency': {'module_M_MM': X.M_MM, 'classify_default_m': X.classify.__defaults__[0],
                          'RUN_CHECKS_m_mm': m_checks, 'equal': True},
        'original_values_before_replacement': original,
        'inputs': {'actions_a': a.actions_a, 'windows_a': a.windows_a, 'actions_b': a.actions_b, 'windows_b': a.windows_b},
        'staging': a.staging, 'copied_files': files, 'original_rc': rc,
        'test_only_common_override': _test_common or None,
    }
    with open(os.path.join(a.out, 'WRAPPER_VALUES.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(values, f, indent=1, sort_keys=True, ensure_ascii=False)
    print('[wrap_cl168] rc=0; %d files copied to %s' % (len(files), a.out), file=sys.stderr)
    return 0


def main(argv=None, _test_common=None):
    a = parser().parse_args(argv)
    try:
        return run(a, _test_common)
    except WrapStop as e:
        print('[wrap_cl168] STOP: %s' % e, file=sys.stderr)
        return 7


if __name__ == '__main__':
    sys.exit(main())
