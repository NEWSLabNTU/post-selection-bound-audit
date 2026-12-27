"""One made-up seed in its own process through staged_r10.py. Test helper: it also saves the donors item 12a drew.
Usage: run_seed40.py <seed> <new folder> <large windows> <good|bad gate> <raw|six> [faults ...]
Faults: a record name whose write must fail; C_breaks; and
  paths_stream, bias_stream     the collection of projection / 12b raises at the tenth window
  paths_compute, bias_compute   the computation raises
  paths_call, bias_call         seed() of either raises before its own guard
  donor_digest                  the digest of the donors of item 12a raises
  cert_stream, cert_call        item 12b on arm C raises in the stream or when called
  ends_stream, ends_compute, ends_call   the same three places for the endpoint aggregates
  finish_fails  with another fault: the first finish() cannot write either, the second can
  no_C          the parent offers no C
  menus, top1, flat, six, still   not faults: kinds of windows of made38.py and made40.py
  acted_call    the record of the acts raises before its first byte
  no_share      the reader finds the executed share absent, as its own guard would say
  FDE_column    an array with one FDE per window is added to F_statistics
  no_status     each of the four analyses returns something that is not a document
  big_D, small_D, big_D_top1    one gain is made 1 m larger, smaller, larger in the Top-1 version
  other_donor   one donor index is changed before use
  drop_outside  windows whose Top-1 is outside its six are left out of the projection
Afterwards the faults are taken away and, if anything is open, staged_r10.finish() is called as the parent would: on a fresh
folder (<folder>/later), with F and C opened once more without truth when a collection failed or a window was wrong."""
import json
import sys
import time
from pathlib import Path

import made40 as d
import numpy as np
import projection39
import profile39
import endpoint40
import staged_r10 as staged

seed, folder, large, good, kind, faults = int(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5], sys.argv[6:]
reads = {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}
KINDS = [f for f in faults if f in ('menus', 'top1', 'flat', 'six', 'still')]
if KINDS:
    d.window, d.certificate, d.seed_inputs = d.change(KINDS)
view, cert, order, binding = d.seed_inputs(seed, large, good == 'good', reads, kind)
if 'C_breaks' in faults:
    cert.stream = d.broken(cert.stream)
sink = d.Folder(folder, faults)
saved = {}
originals = [(m, k, getattr(m, k)) for m, k in ((projection39, 'window'), (projection39, 'identity'), (projection39.C, 'donor_sequence_sha256'),
         (profile39, 'again'), (profile39, 'window'), (profile39.draws, 'strict_band'), (endpoint40, 'window'), (endpoint40.EP, 'scene_summary'),
         (staged, 'statistics_record'), (staged, 'acted_record'), (staged.main.executed29, 'seed'), (projection39, 'seed'), (profile39, 'seed'), (endpoint40, 'seed'))]


def tenth(function, change):
    calls = []

    def inner(*args):
        calls.append(1)
        return change(function(*args)) if len(calls) == 10 else function(*args)
    return inner


def stop(*_):
    raise ValueError('made-up fault')


def moved(method, by):
    def change(w):
        w.fields[method].d[3] += by
        return w
    return change


if 'paths_stream' in faults:
    projection39.window = tenth(projection39.window, stop)
for name, method, by in (('big_D', 'min6', 1000.), ('small_D', 'min6', -20000.), ('big_D_top1', 'top1', 1000.)):
    if name in faults:
        projection39.window = tenth(projection39.window, moved(method, by))
if 'cert_stream' in faults:
    profile39.again = tenth(profile39.again, stop)
if 'ends_stream' in faults:
    endpoint40.window = tenth(endpoint40.window, stop)
if 'ends_compute' in faults:
    endpoint40.EP.scene_summary = stop
if 'FDE_column' in faults:
    right = staged.statistics_record
    staged.statistics_record = lambda out, z: (lambda h, v: (h, dict(v, x=out.errors)))(*right(out, z))
if 'acted_call' in faults:
    staged.acted_record = stop
if 'no_share' in faults:
    staged.main.executed29.seed = lambda *a, **k: dict(absent='independent W1')
if 'bias_stream' in faults:
    profile39.window = tenth(profile39.window, stop)
if 'paths_compute' in faults:
    projection39.identity = stop
if 'bias_compute' in faults:
    profile39.draws.strict_band = stop
real = projection39.seed


def spy(K, number, ids, held, pairs, item12):
    saved.update(pairs=[list(p) for p in pairs], rows=len(held.rows))
    if 'other_donor' in faults:
        i = next(i for i, p in enumerate(pairs) if p)
        pairs = list(pairs)
        pairs[i] = ((pairs[i][0] + 1) % len(ids),) + pairs[i][1:]
    if 'drop_outside' in faults:
        held.rows = [r for r in held.rows if not r.top_outside[0]]
    if kind == 'six':                                    # the same numbers under the site number of NDPNet
        saved['site5'] = real(K, number, ids, held, pairs, item12, 5)
    return real(K, number, ids, held, pairs, item12)


projection39.seed = stop if 'paths_call' in faults else spy
if 'donor_digest' in faults:
    projection39.C.donor_sequence_sha256 = stop
real12b = profile39.seed
profile39.seed = lambda *a: stop() if ('cert_call' if 'C' in a[4:] else 'bias_call') in faults else real12b(*a)
real_ends = endpoint40.seed


def keep_fit(number, ids, held, M, fit=None):
    if fit is not None:                                  # for the independent comparison, made-up data only
        saved.update(calibration=fit.calibration.tolist(), n6=fit.n6_fixed.tolist(), s_choice=[int(k) for k in fit.s_choice],
                     acted={k: [bool(x) for x in v] for k, v in fit.acted.items()})
    return real_ends(number, ids, held, M, fit)


endpoint40.seed = stop if 'ends_call' in faults else keep_fit
if 'no_status' in faults:
    projection39.seed, endpoint40.seed = lambda *a: None, lambda *a: dict(status='failed')
    profile39.seed = lambda *a: {} if 'C' in a[4:] else []
t = time.time()
z = staged.seed_stage(seed, d.ids, range(d.n), view, d.draws, None if 'no_C' in faults else cert, order, sink, binding)
state = lambda reads: dict(handed=staged.handed(z), passed=bool(z.product.gate['pass']), reads=reads, faults=faults,
                          unfinished=staged.unfinished(z), held=z.held is not None, args=[seed, large, good, kind])
(folder / 'receipts.json').write_text(json.dumps(dict(state(dict(reads)), log=sink.log), indent=1, sort_keys=True), 'utf-8', newline='\n')
(folder / 'test_only.json').write_text(json.dumps(saved), 'utf-8', newline='\n')
print(seed, 'gate', z.product.gate, 'reads', reads, 'seconds %.1f' % (time.time() - t))
print('projection', z.projection['status'], z.projection['failure'], '| 12b', z.profile['status'], z.profile['failure'],
      '| 12b C', z.profile_C and z.profile_C['status'], z.profile_C and z.profile_C['failure'], '| endpoints', z.endpoint['status'], z.endpoint['failure'],
      '| unrecorded', z.unrecorded, '| C', z.failure, '| only in this process', staged.unfinished(z))
for m, k, f in originals:
    setattr(m, k, f)
if staged.unfinished(z):
    # d.window() stands for the parent's readers. Its truth is dropped here: finish() gets the decoded inputs only.
    F2 = lambda: ((m, raw) for m, raw, *_ in (d.window(seed, i, large, good == 'good', kind) for i in range(d.n)))
    C2 = lambda: ((m, d.certificate(seed, m.superset_index, raw)) for m, raw in F2())
    again = any(f.endswith('_stream') or f in ('big_D', 'small_D', 'big_D_top1', 'drop_outside') for f in faults)
    def moved():
        """The same F ledger with one deletion of one window half a metre away; S0 untouched."""
        done = False
        for m, raw in F2():
            if not done and len(raw['traj']) > 1:
                done, t = True, np.array(raw['traj'])
                t[1] += .5
                raw = dict(raw, traj=t, kept_traj=t[np.arange(len(t))[:, None], raw['kept_ids']])
            yield m, raw
    def same_S0():
        """The C ledger, but its S0 bit for bit that of F."""
        for m, raw in F2():
            c = {k: np.array(v) for k, v in d.certificate(seed, m.superset_index, raw).items()}
            for k in ('traj', 'probs', 'kept_traj', 'top1'):
                c[k][0] = raw[k][0]
            yield m, c
    def other_ID(C=False):
        """The same ledger with one retained raw ID of one deletion exchanged for one that is no better: every loss stays."""
        done = False
        for i, (m, raw) in enumerate(C2() if C else F2()):
            if not done and len(raw['traj']) > 1:
                k, j = np.array(raw['kept_ids']), 1000 * np.linalg.norm(raw['traj'][1].astype(float) - d.window(seed, i, large, good == 'good', kind)[2], axis=-1).mean(-1)
                p = int(np.argmax(j[k[1]]))
                k[1, p] = next(x for x in range(64) if x not in k[1] and j[x] > j[k[1]].min())
                done, raw = True, dict(raw, kept_ids=k, kept_traj=raw['traj'][np.arange(len(k))[:, None], k])
            yield m, raw
    def other_past():
        """The same ledger and the same current speed, another past track in one window: item 12b would start from it."""
        for i, (m, raw) in enumerate(F2()):
            if i == 11:
                h = {q: np.array(v) for q, v in m.history.items()}
                h['s0_obj_trajs'][0, :19, 0] -= 3.
                m = d.NS(**dict(vars(m), history=h))
            yield m, raw
    refused = []
    if again:                                            # a stream that stops early or is out of order changes nothing
        other = d.SEEDS[(d.SEEDS.index(seed) + 1) % 3]
        for name, bad in (('stops early', lambda: (x for i, x in enumerate(F2()) if i < d.n - 1)), ('out of order', lambda: reversed(list(F2()))),
                          ('F of another seed', lambda: ((m, raw) for m, raw, *_ in (d.window(other, i, large, good == 'good', kind) for i in range(d.n)))),
                          ('C instead of F', C2), ('one deletion moved', moved), ('C with the S0 of F', same_S0),
                          ('one retained ID exchanged', other_ID), ('another past track', other_past)):
            before = (dict(z.receipts), staged.unfinished(z), z.held.rows)
            try:
                staged.finish(z, d.Folder(folder / ('later_' + name.replace(' ', '_'))), d.draws, bad())
                refused.append([name, 'taken'])
            except ValueError:
                refused.append([name, 'refused', before[:2] == (dict(z.receipts), staged.unfinished(z)) and before[2] is z.held.rows])
        try:
            staged.finish(z, d.Folder(folder / 'later_other_draws'), d.draws[::-1], F2(), C2())
            refused.append(['other draws', 'taken'])
        except Exception:
            refused.append(['other draws', 'refused', before[:2] == (dict(z.receipts), staged.unfinished(z)) and before[2] is z.held.rows])
        if 'C' in z.receipts and staged.settled(z.projection) and staged.settled(z.profile) and staged.settled(z.endpoint):
            for name, bad in (('F instead of C', F2), ('one retained ID exchanged in C', lambda: other_ID(True))):
                try:
                    staged.finish(z, d.Folder(folder / ('later_' + name.replace(' ', '_'))), d.draws, None, bad())
                    refused.append([name, 'taken'])
                except ValueError:
                    refused.append([name, 'refused', before[:2] == (dict(z.receipts), staged.unfinished(z)) and before[2] is z.held.rows])
    if 'finish_fails' in faults:
        # the writes of finish() itself fail: what it computed is right, but the sealed document is still the failed one
        box = d.Folder(folder / 'later_no_write', [a + '_%d' % k for a in staged.WHERE for k in range(2, 6)])
        first = staged.finish(z, box, d.draws, *((F2(), C2()) if again else ()))
        refused.append(['writes of finish() fail', first, z.held is not None])
    left = staged.finish(z, d.Folder(folder / 'later'), d.draws, *((F2(), C2()) if again else ()))
    (folder / 'finished.json').write_text(json.dumps(dict(state(reads), left=left, refused=refused), indent=1, sort_keys=True), 'utf-8', newline='\n')
    print('finished later:', sorted(p.name for p in (folder / 'later').iterdir()), '| left', left)
