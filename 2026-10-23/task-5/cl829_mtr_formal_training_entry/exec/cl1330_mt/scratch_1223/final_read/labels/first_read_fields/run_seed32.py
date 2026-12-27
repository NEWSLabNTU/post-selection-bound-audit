"""One made-up seed in its own process through staged_r4.py. Test helper: it also saves the donors item 12a drew.
Usage: run_seed32.py <seed> <new folder> <large windows> <good|bad gate> <raw|six> [faults ...]
Faults: a record name whose write must fail; C_breaks; and
  paths_stream, bias_stream     the collection of projection / 12b raises at the tenth window
  paths_compute, bias_compute   the computation raises
  big_D         one gain is made 1 m larger            other_donor   one donor index is changed before use
  drop_outside  windows whose Top-1 is outside its six are left out of the projection"""
import json
import sys
import time
from pathlib import Path

import made32 as d
import projection32
import profile32
import staged_r4 as staged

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


def larger(w):
    w.fields['min6'].d[3] += 1000.
    return w


if 'paths_stream' in faults:
    projection32.window = tenth(projection32.window, stop)
if 'big_D' in faults:
    projection32.window = tenth(projection32.window, larger)
if 'bias_stream' in faults:
    profile32.window = tenth(profile32.window, stop)
if 'paths_compute' in faults:
    projection32.identity = stop
if 'bias_compute' in faults:
    profile32.draws.strict_band = stop
real = projection32.seed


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


projection32.seed = spy
t = time.time()
z = staged.seed_stage(seed, d.ids, range(d.n), view, d.draws, cert, order, sink, binding)
(folder / 'receipts.json').write_text(json.dumps(dict(handed=staged.handed(z), passed=bool(z.product.gate['pass']),
    reads=reads, log=sink.log, faults=faults, args=[seed, large, good, kind]), indent=1, sort_keys=True), 'utf-8', newline='\n')
(folder / 'test_only.json').write_text(json.dumps(saved), 'utf-8', newline='\n')
print(seed, 'gate', z.product.gate, 'reads', reads, 'seconds %.1f' % (time.time() - t))
print('projection', z.projection['status'], z.projection['failure'], '| 12b', z.profile['status'], z.profile['failure'],
      '| unrecorded', z.unrecorded, '| C', z.failure)
