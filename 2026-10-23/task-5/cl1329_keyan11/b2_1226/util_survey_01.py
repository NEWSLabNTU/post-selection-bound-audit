"""Batch 2, changed item 3 (strong baseline): where does each cell store the per-outer-fold selection utility?
(research 11, 2026-12-26; 241, read-only).  Main board (2) note 47004812 section 3: the utility is the quantity the
fitting program maximised when it chose parameters for an outer fold (fit29/cl298_core.py keeps the chosen candidate,
with its 'U', in per_fold).  This program opens the stored first-read files batch 1's readers bind (deep_02.py
72d391a8, loaded by digest) and prints their structure only: key paths with types, list lengths, array dtypes and
shapes, and identifier strings (<= 48 characters of [A-Za-z0-9_|.:+-]); no number is printed.  Files, per seed:
  NDPNet    <NDP_ROOT>/restricted/<seed>/seed.json
  DenseTNT  <DT_ROOT>/restricted/<seed>/seed.json  (structure to a 0600 file under O; stdout: bytes, digest, and
            whether its key paths equal NDPNet's)
  AutoBot   <AB_ROOT>/<seed>/SEED_AGGREGATES.json, and the header lines of ARM_GAINS.csv and window_quantities.csv
  Wayformer <WF_ROOT>/WF-MAIN-CL1313-<ss>-a01/private/REDUCED.bin (the twelve named parts batch 1 unpacks)
Dicts with more than 40 keys are folded to {*}; list members to [*].  Writes only O/densetnt_struct_<seed>.txt.
usage: python -I -B util_survey_01.py <W> <O>"""
import hashlib
import importlib.util
import json
import os
import re
import sys

import numpy as np

DEEP_SHA = '72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2'
SEEDS = ('20261006', '20261007', '20261008')
A_ROOT = '/home/thsxw/womd_recv_v1/densetnt'
SAFE = re.compile(r'^[A-Za-z][A-Za-z0-9_|.:+\-]*$')
WF_PARTS = ('s', 'draw', 'prelog', 'zv', 'loss', 'pair', 'stats', 'mu', 'receipt', 'rows', 'arms', 'b7')
FOLD = 40


def sha(b):
    return hashlib.sha256(b).hexdigest()


def load_deep(W):
    p = os.path.join(W, 'deep_02.py')
    with open(p, 'rb') as f:
        b = f.read()
    if sha(b) != DEEP_SHA:
        raise SystemExit('STOP deep_02 digest')
    spec = importlib.util.spec_from_file_location('deep02', p)
    mod = importlib.util.module_from_spec(spec)
    sys.modules['deep02'] = mod
    spec.loader.exec_module(mod)
    return mod


def walk(x, path, acc):
    def add(kind, extra=None):
        e = acc.setdefault(path, {'kinds': set(), 'n': 0, 'lens': set(), 'strs': set()})
        e['kinds'].add(kind)
        e['n'] += 1
        if extra is not None:
            e['lens'].add(extra)
    if isinstance(x, dict):
        add('dict', len(x))
        big = len(x) > FOLD
        for k, v in x.items():
            ks = str(k)
            walk(v, path + ('.{*}' if big else '.' + (ks if SAFE.match(ks) and len(ks) <= 48 else '<key>')), acc)
    elif isinstance(x, (list, tuple)):
        add(type(x).__name__, len(x))
        for v in x:
            walk(v, path + '[*]', acc)
    elif isinstance(x, np.ndarray):
        add('array %s %s' % (x.dtype, 'x'.join(str(s) for s in x.shape)))
    elif isinstance(x, str):
        add('str')
        if SAFE.match(x) and len(x) <= 48:
            e = acc[path]
            if len(e['strs']) < 12:
                e['strs'].add(x)
    elif x is None:
        add('None')
    else:
        add(type(x).__name__)


def render(acc):
    out = []
    for p in sorted(acc):
        e = acc[p]
        ln = ''
        if e['lens']:
            ln = ' len %d..%d' % (min(e['lens']), max(e['lens']))
        s = (' strs ' + ','.join(sorted(e['strs']))) if e['strs'] else ''
        out.append('%s %s n=%d%s%s' % (p, '/'.join(sorted(e['kinds'])), e['n'], ln, s))
    return out


def guard(out, files):
    sep = os.sep
    pre = [os.path.abspath(out) + sep] + [os.path.abspath(p) + sep for p in {sys.prefix, sys.base_prefix, sys.exec_prefix}]
    pre += [sep + 'proc' + sep, sep + 'dev' + sep, sep + 'sys' + sep]
    pre = tuple(pre)
    files = {os.path.abspath(f) for f in files}
    words = ('truth', 'converted', 'heldout', 'held_out', 'groundtruth', 'ground_truth', 'label', 'annotation')

    def hook(event, args):
        if event != 'open' or not args or isinstance(args[0], int):
            return
        ap = os.path.abspath(os.fsdecode(args[0]))
        if any(w in ap.lower() for w in words):
            raise PermissionError('guard refused a truth-word path')
        if ap.startswith(A_ROOT + '/'):
            raise PermissionError('guard refused the CL1156 stream folder')
        if ap in files or ap.startswith(pre):
            return
        raise PermissionError('guard refused an open')
    sys.addaudithook(hook)


def main(argv):
    W, O = os.path.abspath(argv[0]), os.path.abspath(argv[1])
    with open(os.path.abspath(__file__), 'rb') as f:
        print('PROGRAM', os.path.basename(__file__), sha(f.read()), 'numpy', np.__version__, flush=True)
    D = load_deep(W)
    cfg = dict(D.CFG)
    fx = os.environ.get('SURVEY_FIXTURE')
    if fx:
        print('FIXTURE', flush=True)
        with open(fx, encoding='utf-8') as f:
            cfg.update(json.load(f))
    if not (os.path.isdir(O) and (fx or (os.stat(O).st_mode & 0o077) == 0)):
        print('STOP out folder 0700')
        return 3
    files = []
    for s in SEEDS:
        files += [os.path.join(cfg['NDP_ROOT'], 'restricted', s, 'seed.json'),
                  os.path.join(cfg['DT_ROOT'], 'restricted', s, 'seed.json')]
        files += D.ab_files(cfg['AB_ROOT'], s)[:3]
        files.append(D.wf_path(cfg['WF_ROOT'], s))
    guard(O, files)
    for probe in ('/home/thsxw/__survey_probe_not_named__', A_ROOT + '/densetnt_20261006_manifest.json'):
        try:
            open(probe, 'rb')
            print('STOP probe accepted')
            return 6
        except PermissionError:
            print('PROBE refused', flush=True)
    ref = {}
    for s in SEEDS:
        for model in ('NDPNet', 'DenseTNT'):
            root = cfg['NDP_ROOT'] if model == 'NDPNet' else cfg['DT_ROOT']
            p = os.path.join(root, 'restricted', s, 'seed.json')
            with open(p, 'rb') as f:
                b = f.read()
            acc = {}
            walk(json.loads(b), '$', acc)
            lines = render(acc)
            if model == 'NDPNet':
                ref[s] = {(k, '/'.join(sorted(v['kinds']))) for k, v in acc.items()}
                print('== NDPNet', s, 'seed.json bytes', len(b), 'sha256', sha(b))
                for line in lines:
                    print('S', line[:400])
            else:
                txt = ('\n'.join(lines) + '\n').encode('utf-8')
                q = os.path.join(O, 'densetnt_struct_%s.txt' % s)
                fd = os.open(q, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
                with os.fdopen(fd, 'wb') as f:
                    f.write(txt)
                same = {(k, '/'.join(sorted(v['kinds']))) for k, v in acc.items()} == ref[s]
                print('DT_FILE', os.path.basename(q), len(txt), sha(txt), 'key_paths_equal_NDPNet', same, flush=True)
        pa, pw, pg = D.ab_files(cfg['AB_ROOT'], s)[:3]
        with open(pg, 'rb') as f:
            b = f.read()
        acc = {}
        walk(json.loads(b), '$', acc)
        print('== AutoBot', s, 'SEED_AGGREGATES.json bytes', len(b), 'sha256', sha(b))
        for line in render(acc):
            print('S', line[:400])
        for p in (pa, pw):
            with open(p, encoding='utf-8') as f:
                head = f.readline().strip()
            print('HEADER', os.path.basename(p), head[:3000])
        z = D.wf_reduced(cfg['WF_ROOT'], s)
        print('== Wayformer', s, 'REDUCED.bin parts', len(z))
        acc = {}
        for name, part in zip(WF_PARTS, z):
            walk(part, '$.' + name, acc)
        for line in render(acc):
            print('S', line[:400])
    print('DONE', flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
