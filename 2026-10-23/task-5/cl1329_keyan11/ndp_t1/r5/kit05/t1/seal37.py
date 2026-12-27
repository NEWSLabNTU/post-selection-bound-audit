"""NDPNet T1 early seal of each seed's main table before its policy training (research 11, 2026-12-23).  T1 entry r6 only.

Governing: SUPP02_NDP_T1_MEMORY_AND_EARLY_SEAL_20261223.md (ed9732bc...) section 2: "策略训练开始之前，把这一颗除策略对照
以外的全部内容先封存一份。"  The reader (p01 package) writes a seed's private files only after its policy training
(main.scoring calls policies.run, then execute calls private()); no reader byte is changed here.

During one T1 call this module:
  1. passes every cl298_core.score_ext call through and keeps, within each main.scoring call, the return of the first
     len(main.VIEWS) calls (the two view fits of the main table) and, from the first call's _debug dict, the per-window
     values exactly as win35.extract computes them (the same pure function on the same dict);
  2. when main.scoring calls policies.run (before the policy training starts): finds main.scoring's and main.execute's
     frames, takes a deep copy of the rows and writes into the copy what flags31.attach and win35.attach will write into
     the real rows after scoring returns (their own attach functions on the copy; the log lines they add for the copy
     are removed again), builds the seed product exactly as main.scoring's return expression builds it, without
     'controls', adds binding and scope as main.execute does, and writes, as main.private writes them, into
     <out>/early_seal/<seed>/: actions.jsonl, components.npz, seed.json (rows and components digests), then SEAL.json
     (the three files' digests and the stage 'before policy training');
  3. after main.private returns: compares <out>/<seed>/ with the seal: actions.jsonl and components.npz byte for byte,
     and seed.json as a dict: final == seal + {'controls': final controls}, nothing else added, dropped or changed;
     writes <out>/early_seal/<seed>/compare.json (ok and the names of what differs, never a value).
The seal is placed beside the seed's folder because main.private creates <out>/<seed>/ exclusively (a folder made there
earlier would make the formal write fail).  Before writing, every item is checked to hold no truth coordinates and no
per-frame errors: no key among BAD_KEYS, no list of 30 numbers or of 30 number pairs, no array with a 30-long axis (every
per-action list of NDPNet K31 has at least 32 items, so this cannot catch a legitimate field).
Every step is in try/except: a failure is logged in LOG (and, where possible, in compare.json) and never raised; the
policy training, main.private and everything after run unchanged.  The real rows and the product are never changed.
The seal never enters joint.json, restricted_summary.json, the endpoint aggregates or the export (they read named files).

Version r2 (seal37, research 11, 2026-12-24, ndp_t1/r5/entry37): on 241 the r07 walk refused all three seals because
the rows' 'slots' and 'outside' lists can hold exactly 30 entries (r07: 105 windows and 33 windows in each seed).  They
are object ids from the label-free roster, which the reader requires to be ints, so they are neither coordinates nor
errors.  write_seal now checks each row with clean_row: these two fields pass when every entry is an integer; every
other field, and an id list holding anything else, is checked by clean() as before.  No other change."""
import copy
import hashlib
import json
import sys

import numpy as np

FOLDER = 'early_seal'
LOG = []
TEST = None
BAD_KEYS = frozenset({'gt', 'target', 'targets', 'paths', 'Y', 'M6', 'history', 'residual', 'xy'})
FRAMES = 30
ID_FIELDS = ('slots', 'outside')       # label-free object ids (the reader requires ints)
ROW_FIELDS = frozenset(('id index fold slots outside winner U32 lexical actions top1 mode_ade minADE6 action_ade abstain '
                        'alignment donor_indices F0-29 F0-36-weight6').split())


def _num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def clean(x):
    """True when x holds no truth coordinates and no per-frame errors (see the module text)."""
    if isinstance(x, dict):
        return not (set(map(str, x)) & BAD_KEYS) and all(clean(v) for v in x.values())
    if isinstance(x, (list, tuple)):
        if len(x) == FRAMES and (all(_num(v) for v in x) or
                                 all(isinstance(v, (list, tuple)) and len(v) == 2 and all(map(_num, v)) for v in x)):
            return False
        return all(clean(v) for v in x)
    if isinstance(x, np.ndarray):
        return FRAMES not in x.shape
    return True


def clean_row(s):
    """clean() for one private row, except that the id lists ID_FIELDS pass when every entry is an integer (int or a
    numpy integer, never bool).  An id list holding anything else, and every other field, is checked by clean()."""
    for k, v in s.items():
        if (k in ID_FIELDS and isinstance(v, (list, tuple))
                and all(isinstance(i, (int, np.integer)) and not isinstance(i, bool) for i in v)):
            continue
        if str(k) in BAD_KEYS or not clean(v):
            return False
    return True


def sha_file(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _frame(main, name):
    f = sys._getframe(1)
    while f is not None:
        if f.f_code.co_name == name and f.f_globals is vars(main):
            return f
        f = f.f_back
    raise RuntimeError('frame %s not found' % name)


def product(main, scenes):
    """The seed product without 'controls', from main.scoring's and main.execute's frames (scoring's return
    expression, then execute's p.update(binding=pin, scope=cfg['scope']))."""
    L = _frame(main, 'scoring').f_locals
    E = _frame(main, 'execute').f_locals
    r, draws = main.r, main.draws
    common = r.common
    M = L['M']
    ids = [x['id'] for x in scenes]
    p = dict(model=L['name'], seed=L['seed'], census=L['census'], scenes=scenes, summary=L['stats'], gate=L['gate'],
             placebos=L['report'], donor_sha=L['donors'], projection=L['projection'], profiles=L['prof'],
             checked=L['count'],
             W3_status='available' if scenes[0][main.VIEWS[0]]['W3'] is not None else 'pending',
             ordered_ids_sha256=common.ids_digest(ids), fold_sha=main.identity([[s['id'], s['fold']] for s in scenes]),
             bootstrap=dict(seed=common.MATRIX_SEED, shape=list(M.shape), sha=draws.matrix_digest(M)),
             pwADE='unavailable', probability_F1='unavailable')
    p.update(binding=E['pin'], scope=E['cfg']['scope'])
    return p, L['parts']


def write_seal(main, folder, p, parts):
    """As main.private, into folder, without 'controls'; then SEAL.json.  Raises on any failure."""
    if 'controls' in p:
        raise ValueError('controls in the seal')
    scenes = p['scenes']
    for s in scenes:
        if set(s) != ROW_FIELDS:
            raise ValueError('scene fields')
    rest = {k: v for k, v in p.items() if k != 'scenes'}
    if not (all(clean_row(s) for s in scenes) and clean(rest) and all(clean(np.asarray(v)) for v in parts.values())):
        raise ValueError('truth coordinates or per-frame errors in an item')
    folder.parent.mkdir(mode=0o700, exist_ok=True)
    folder.mkdir(mode=0o700)
    rows = folder / 'actions.jsonl'
    with rows.open('xb') as f:
        for s in scenes:
            f.write(main.encode(s) + b'\n')
    comp = folder / 'components.npz'
    np.savez_compressed(comp, **parts)
    meta = folder / 'seed.json'
    meta.write_bytes(main.encode(dict(rest, rows=main.l.digest(rows), components=main.l.digest(comp))))
    files = {n: sha_file(folder / n) for n in ('actions.jsonl', 'components.npz', 'seed.json')}
    (folder / 'SEAL.json').write_bytes(main.encode(dict(seed=p['seed'], stage='before policy training', files=files)))
    return files


def compare(seal, final):
    """(ok, reasons): seal + controls == final.  Names only, never values."""
    why = []
    for n in ('actions.jsonl', 'components.npz'):
        if not (seal / n).is_file() or not (final / n).is_file():
            why.append(n + ' missing')
        elif (seal / n).read_bytes() != (final / n).read_bytes():
            why.append(n + ' bytes differ')
    try:
        a = json.loads((seal / 'seed.json').read_bytes())
        b = json.loads((final / 'seed.json').read_bytes())
        if 'controls' in a:
            why.append('seal holds controls')
        if 'controls' not in b:
            why.append('final lacks controls')
        for k in sorted((set(a) | set(b)) - {'controls'}):
            if k not in a:
                why.append('seed.json: ' + k + ' only in the final file')
            elif k not in b:
                why.append('seed.json: ' + k + ' only in the seal')
            elif a[k] != b[k]:
                why.append('seed.json: ' + k + ' differs')
    except Exception as e:
        why.append('seed.json ' + type(e).__name__)
    return not why, why


class attached:
    """Install for one T1 call; restores main.scoring, main.private, policies.run and cl298_core.score_ext on exit."""

    def __init__(self, main, out):
        from pathlib import Path
        self.main, self.out = main, Path(out)

    def __enter__(self):
        import policies
        import flags31
        import win35
        m = self.main
        kernel = m.r.fit.__globals__['cl298_core']
        W, K9 = kernel.W, kernel.K9
        views = tuple(m.VIEWS)
        o = dict(scoring=m.scoring, private=m.private, run=policies.run, score_ext=kernel.score_ext)
        self.orig = (o, kernel, policies)
        st = dict(on=False, kept=[], win=None, sealed={})
        out = self.out

        def score_ext(dev, X, Y0, E, acts, *a, **k):
            if not st['on'] or len(st['kept']) >= len(views):
                return o['score_ext'](dev, X, Y0, E, acts, *a, **k)
            first = not st['kept']
            d = k.get('_debug')
            own = first and d is None
            if own:
                d = {}
                k['_debug'] = d
            res = o['score_ext'](dev, X, Y0, E, acts, *a, **k)
            st['kept'].append(res)
            if first:
                try:
                    st['win'] = (win35.extract(d, res, dev.fold, dev.repl, W, K9), res)
                except Exception as e:
                    st['win'] = e
                if own:
                    d.clear()
            return res

        def run(scenes, actions, targets, speeds, design, fit, history, *, seed, geometry_result=None):
            if st['on']:
                try:
                    rows = copy.deepcopy(scenes)
                    n1, n2 = len(flags31.LOG), len(win35.LOG)
                    try:
                        win35.attach(seed, rows, st['win'])
                        flags31.attach(seed, rows, list(st['kept']), views)
                    finally:
                        del flags31.LOG[n1:]
                        del win35.LOG[n2:]
                    p, parts = product(m, rows)
                    if p['seed'] != seed:
                        raise ValueError('seed')
                    files = write_seal(m, out / FOLDER / str(seed), p, parts)
                    st['sealed'][seed] = files
                    LOG.append((seed, 'sealed', len(rows)))
                except Exception as e:
                    LOG.append((seed, 'seal ' + type(e).__name__, str(e)[:160]))
                if TEST is not None:
                    TEST.setdefault('seal_called', []).append(seed)
            return o['run'](scenes, actions, targets, speeds, design, fit, history, seed=seed,
                            geometry_result=geometry_result)

        def scoring(*args, **kw):
            st['on'], st['kept'], st['win'] = True, [], None
            try:
                return o['scoring'](*args, **kw)
            finally:
                st['on'], st['kept'], st['win'] = False, [], None

        def private(out_, p, parts):
            seed = p.get('seed')
            res = o['private'](out_, p, parts)
            try:
                if seed in st['sealed']:
                    ok, why = compare(out / FOLDER / str(seed), out / str(seed))
                    (out / FOLDER / str(seed) / 'compare.json').write_bytes(
                        m.encode(dict(seed=seed, ok=ok, differs=why)))
                    LOG.append((seed, 'compare ' + ('equal' if ok else 'DIFFERS'), ';'.join(why)[:160]))
                else:
                    LOG.append((seed, 'compare skipped', 'no seal'))
            except Exception as e:
                LOG.append((seed, 'compare ' + type(e).__name__, str(e)[:160]))
            return res

        kernel.score_ext = score_ext
        m.scoring, m.private = scoring, private
        policies.run = run
        return self

    def __exit__(self, *exc):
        o, kernel, policies = self.orig
        self.main.scoring, self.main.private = o['scoring'], o['private']
        policies.run = o['run']
        kernel.score_ext = o['score_ext']
        return False
