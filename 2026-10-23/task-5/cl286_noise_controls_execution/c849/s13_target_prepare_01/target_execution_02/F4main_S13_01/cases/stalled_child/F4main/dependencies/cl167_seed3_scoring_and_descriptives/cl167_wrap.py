"""CL167 wrapper for cl152_desc.py (supplement 01, ruling: option 甲).

cl152_desc.py (072fa085...) is loaded unchanged.  Before its entry point main() is called, exactly three values that it
holds as seed-2 constants are replaced; nothing else is touched:
  1. REGISTERED['actions']  <- SHA-256 of the actions.csv given with --actions (the cl131.scoring output);
  2. REGISTERED['windows']  <- SHA-256 of the windows.csv given with --windows (the cl131.scoring output);
  3. CL151 (reconciliation targets) <- from that same scoring output: SUMMARY.json aggregate totals of
     H_w_mm, J_S0_mm, minADE_S0_mm, and the number of windows.csv rows with H_w_mm > 0.
The values are read from files only; none is typed in.  SUMMARY.json is taken from the directory of --windows unless
--summary names another file (used only by the synthetic failure test).  All other arguments go to cl152_desc.main
unchanged.

usage: python -B cl167_wrap.py --cl152 PATH [--summary PATH] {preflight|run} <cl152_desc arguments>
"""
import csv
import hashlib
import importlib.util
import json
import os
import sys

CL152_SHA = '072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59'


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def _opt(argv, name):
    """Value of `--name X` in argv (None if absent); argv itself is not changed."""
    for k, a in enumerate(argv):
        if a == name and k + 1 < len(argv):
            return argv[k + 1]
        if a.startswith(name + '='):
            return a.split('=', 1)[1]
    return None


def _take(argv, name):
    """Remove `--name X` from argv and return X."""
    for k, a in enumerate(argv):
        if a == name:
            v = argv[k + 1]
            del argv[k:k + 2]
            return v
    return None


def seed_values(windows, actions, summary):
    """The three replacement values, from the scoring output files."""
    s = json.load(open(summary, encoding='utf-8'))
    agg = s['aggregate']
    csv.field_size_limit(sys.maxsize if sys.maxsize < 2 ** 63 else 2 ** 31 - 1)
    with open(windows, newline='', encoding='utf-8') as f:
        n_pos = sum(1 for r in csv.DictReader(f) if float(r['H_w_mm']) > 0)
    return {'actions_sha256': sha256_file(actions) if actions else None,
            'windows_sha256': sha256_file(windows),
            'targets': {'H_top1': agg['H_w_mm']['total'], 'S0_top1': agg['J_S0_mm']['total'],
                        'S0_min': agg['minADE_S0_mm']['total'], 'n_H_pos': n_pos},
            'sources': {'windows': windows, 'actions': actions, 'summary': summary, 'summary_sha256': sha256_file(summary)}}


def load_cl152(path):
    got = sha256_file(path)
    if got != CL152_SHA:
        raise SystemExit('cl152_desc.py SHA %s != %s' % (got, CL152_SHA))
    sys.path.insert(0, os.path.dirname(os.path.abspath(path)))
    spec = importlib.util.spec_from_file_location('cl152_desc', path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules['cl152_desc'] = mod
    spec.loader.exec_module(mod)
    return mod


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    cl152 = _take(argv, '--cl152')
    summary = _take(argv, '--summary')
    windows, actions = _opt(argv, '--windows'), _opt(argv, '--actions')
    if not cl152 or not windows:
        raise SystemExit('--cl152 and --windows are required')
    summary = summary or os.path.join(os.path.dirname(os.path.abspath(windows)), 'SUMMARY.json')
    D = load_cl152(cl152)
    v = seed_values(windows, actions, summary)
    D.REGISTERED['windows'] = v['windows_sha256']
    if v['actions_sha256']:
        D.REGISTERED['actions'] = v['actions_sha256']
    D.CL151 = dict(v['targets'])
    print('[cl167_wrap] ' + json.dumps(v, sort_keys=True), file=sys.stderr)
    return D.main(argv)


if __name__ == '__main__':
    sys.exit(main())
