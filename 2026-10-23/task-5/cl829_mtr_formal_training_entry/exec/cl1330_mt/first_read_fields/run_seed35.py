"""One made-up seed in its own process through staged_r6.py. Test helper: it also saves the donors item 12a drew.
Usage: run_seed35.py <seed> <new folder> <large windows> <good|bad gate> <raw|six> [faults ...]
Faults: a record name whose write must fail; C_breaks; and
  paths_stream, bias_stream     the collection of projection / 12b raises at the tenth window
  paths_compute, bias_compute   the computation raises
  paths_call, bias_call         seed() of either raises before its own guard
  donor_digest                  the digest of the donors of item 12a raises
  cert_stream, cert_call        item 12b on arm C raises in the stream or when called
  ends_stream, ends_compute, ends_call   the same three places for the endpoint aggregates
  FDE_column    an array with one FDE per window is added to F_statistics
  big_D, small_D, big_D_top1    one gain is made 1 m larger, smaller, larger in the Top-1 version
  other_donor   one donor index is changed before use
  drop_outside  windows whose Top-1 is outside its six are left out of the projection"""
import json
import sys
import time
from pathlib import Path

import made35 as d
import projection33
import profile33
import endpoint34
import staged_r6 as staged

seed, folder, large, good, kind, faults = int(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5], sys.argv[6:]
reads = {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}
view, cert, order, binding = d.seed_inputs(seed, large, good == 'good', reads, kind)
if 'C_breaks' in faults:
    cert.stream = d.broken(cert.stream)
sink = d.Folder(folder, faults)
saved = {}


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
    projection33.window = tenth(projection33.window, stop)
for name, method, by in (('big_D', 'min6', 1000.), ('small_D', 'min6', -20000.), ('big_D_top1', 'top1', 1000.)):
    if name in faults:
        projection33.window = tenth(projection33.window, moved(method, by))
if 'cert_stream' in faults:
    profile33.again = tenth(profile33.again, stop)
if 'ends_stream' in faults:
    endpoint34.window = tenth(endpoint34.window, stop)
if 'ends_compute' in faults:
    endpoint34.EP.scene_summary = stop
if 'FDE_column' in faults:
    right = staged.statistics_record
    staged.statistics_record = lambda out, z: (lambda h, v: (h, dict(v, x=out.errors)))(*right(out, z))
if 'bias_stream' in faults:
    profile33.window = tenth(profile33.window, stop)
if 'paths_compute' in faults:
    projection33.identity = stop
if 'bias_compute' in faults:
    profile33.draws.strict_band = stop
real = projection33.seed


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


projection33.seed = stop if 'paths_call' in faults else spy
if 'donor_digest' in faults:
    projection33.C.donor_sequence_sha256 = stop
real12b = profile33.seed
profile33.seed = lambda *a: stop() if ('cert_call' if 'C' in a[4:] else 'bias_call') in faults else real12b(*a)
real_ends = endpoint34.seed


def keep_fit(number, n, held, M, fit=None):
    if fit is not None:                                  # for the independent comparison, made-up data only
        saved.update(calibration=fit.calibration.tolist(), n6=fit.n6_fixed.tolist(), s_choice=[int(k) for k in fit.s_choice],
                     acted={k: [bool(x) for x in fit.acted[k + '|F0']] for k in ('S', 'N6')})
    return real_ends(number, n, held, M, fit)


endpoint34.seed = stop if 'ends_call' in faults else keep_fit
t = time.time()
z = staged.seed_stage(seed, d.ids, range(d.n), view, d.draws, cert, order, sink, binding)
(folder / 'receipts.json').write_text(json.dumps(dict(handed=staged.handed(z), passed=bool(z.product.gate['pass']),
    reads=reads, log=sink.log, faults=faults, unfinished=staged.unfinished(z), args=[seed, large, good, kind]), indent=1, sort_keys=True), 'utf-8', newline='\n')
(folder / 'test_only.json').write_text(json.dumps(saved), 'utf-8', newline='\n')
print(seed, 'gate', z.product.gate, 'reads', reads, 'seconds %.1f' % (time.time() - t))
print('projection', z.projection['status'], z.projection['failure'], '| 12b', z.profile['status'], z.profile['failure'],
      '| 12b C', z.profile_C and z.profile_C['status'], z.profile_C and z.profile_C['failure'], '| endpoints', z.endpoint['status'], z.endpoint['failure'], '| unrecorded', z.unrecorded,
      '| C', z.failure, '| only in this process', staged.unfinished(z))
