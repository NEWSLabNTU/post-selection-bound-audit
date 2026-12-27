"""CL1187 section 2 item 6, host 118: checks of one shard of the DenseTNT reading subset at 0.1 m (arms N1 0.1, N1b 0.1, N2 0.01, N2 0.1), read from open databases (the shard still in memory, or files). CPU, no labels.
The plan is derived here anew from the registration (NOISE_CONTROLS_REGISTRATION_v1_0 sections 1-3: stream [20261117, experiment 1/2/3, amplitude index, window index], angle 2 pi u, order of draws; addendum 04: window index = rank of scenario_id in UTF-8 order over all 5,858) and from the raw scene; nothing is imported from the entry.
  KEYS      per window and arm exactly the keys of the plan, rows and landed displacements; the windows done are the list, in order
  IDENTITY  model, seed, weight, entry, window table, product, amplitude, real predictor, O left out of N2
  LANDED    every stored displacement, object by object and frame by frame, is float64(float32(x + A cos)) - float64(float32(x)) of the raw scene at its valid frames, NaN elsewhere: the planned objects, the planned angle, the planned length
  VALUES    6 x 30 x 2 and 6 float64, finite, top_index the first largest score
  REACHED   the noise reaches the output: draws of a window differ from each other, and the two N2 amplitudes differ from each other, somewhere in the shard
Codes: 0 all hold; 2 keys or identity; 3 landed; 5 values or reached; 4 a negative control did not fail."""
import gzip, hashlib, json
from pathlib import Path
import numpy as np
ARMS = {'N1_0.1': ('N1', .1, 1, 0), 'N1b_0.1': ('N1b', .1, 3, 0), 'N2_0.01': ('N2', .01, 2, 0), 'N2_0.1': ('N2', .1, 2, 1)}
def scene_class(schema):
    from google.protobuf import descriptor_pb2, descriptor_pool, message_factory
    pool = descriptor_pool.DescriptorPool()
    for d in descriptor_pb2.FileDescriptorSet.FromString(Path(schema).read_bytes()).file: pool.Add(d)
    return message_factory.GetMessageClass(pool.FindMessageTypeByName('waymo.open_dataset.Scenario'))
def scene(cls, inputs, row):
    raw = gzip.decompress((Path(inputs) / row['payload']).read_bytes()); assert hashlib.sha256(raw).hexdigest() == row['payload_sha256']; s = cls.FromString(raw)
    return {t.id: (np.array([(v.center_x, v.center_y) for v in t.states[:21]], '<f8'), np.array([v.valid for v in t.states[:21]], bool)) for t in s.tracks}
def planned(product, amp, exp, level, row, index):
    """[(key, [(object, dx, dy), ...]), ...] in the order of the draws."""
    g = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261117, exp, level, index]))); near, far = row['roster'][1:], row['outside']
    def one(o): a = 2 * np.pi * g.random(); return (o, amp * np.cos(a), amp * np.sin(a))
    if product == 'N1': return [(f'N1:{i}:{q}', [one(o)]) for i, o in enumerate(near, 1) for q in range(len(far))]
    if product == 'N1b': return [(f'N1b:{q}', [one(o) for o in near]) for q in range(len(near) * len(far))]
    return [('N2:window', [one(o) for o in near + far])]
def row_keys(product, row):
    n, L = len(row['roster']) - 1, len(row['outside'])
    return 1 + n + n * L if product == 'N2' else n * L
def want_landed(tracks, moves):
    d = np.full((len(moves), 21, 2), np.nan)
    for m, (o, dx, dy) in enumerate(moves): xy, ok = tracks[o]; d[m, ok] = (xy[ok] + np.array([dx, dy])).astype('<f4').astype('<f8') - xy[ok].astype('<f4').astype('<f8')
    return np.array([o for o, _, _ in moves], '<i8'), d
def landed_bad(stored, tracks, plan):
    """Keys of one window whose stored objects or displacements are not the plan's; a key too many or too few counts as one."""
    bad = [k for k in set(stored) ^ {k for k, _ in plan}]
    for k, moves in plan:
        if k not in stored: continue
        o, d = want_landed(tracks, moves); so, sd = stored[k]
        if so != o.tobytes() or len(sd) != d.size * 8 or not np.array_equal(np.frombuffer(sd, '<f8').reshape(d.shape), d, equal_nan=True): bad.append(k)
    return bad
def value_ok(t, x, s):
    if len(x) != 2880 or len(s) != 48: return False
    x, s = np.frombuffer(x, '<f8'), np.frombuffer(s, '<f8'); return bool(np.isfinite(x).all() and np.isfinite(s).all() and t == int(s.argmax()))
def identity(m, arm, seed, x):
    p, a = ARMS[arm][:2]; return [k for k, ok in dict(model=m['model'] == 'densetnt', seed=m['seed'] == seed, weight=m['checkpoint_sha256'] == x['weight'], entry=m['n0_sha256'] == x['entry'], table=m['action_table_sha256'] == x['table'], product=(m['product'], m['amplitude'], m['stream_amplitude']) == (p, a, a), predictor=m['predictor'] == 'model', o_left_out=p != 'N2' or m.get('excluded_actions') == 'O').items() if not ok]
def check(cons, seed, wins, done, table, inputs, schema, acts, expect, say=print):
    """cons: arm name -> open connection; done: windows in the order the run finished them; table: rows of windows.jsonl; acts: shared_actions.actions; expect: entry, weight, table digests."""
    by, idx = {r['window_id']: r for r in table}, {s: i for i, s in enumerate(sorted((r['scenario_id'] for r in table), key=lambda s: s.encode()))}; assert len(idx) == 5858; cls = scene_class(schema)
    res = dict(seed=seed, windows=len(wins), arms={a: dict(rows=0, landed=0, landed_values=0, distinct_rows=0, windows_with_draws=0) for a in ARMS}, keys_failed=[], identity_failed=[], landed_failed=[], values_failed=0, n2_rows_that_differ_between_amplitudes=0); neg = {}
    if set(cons) != set(ARMS): res['keys_failed'].append(f'arms {sorted(cons)}')
    if done != wins: res['keys_failed'].append('windows done are not the list')
    meta = {a: {k: json.loads(v) for k, v in c.execute('SELECT key, value FROM metadata')} for a, c in cons.items()}
    for a, m in meta.items(): res['identity_failed'] += [f'{a} {k}' for k in identity(m, a, seed, expect)]
    for a, c in cons.items():
        for t in ('rows', 'landed'):
            extra = {w for (w,) in c.execute(f'SELECT DISTINCT window_id FROM {t}')} - set(wins); extra and res['keys_failed'].append(f'{a} {t} windows not in the list {len(extra)}')
    for w in wins:
        row = by[w]; tracks = scene(cls, inputs, row); n2 = {}
        for a, c in cons.items():
            product, amp, exp, level = ARMS[a]; r = res['arms'][a]; plan = planned(product, amp, exp, level, row, idx[row['scenario_id']]); got = {k: (t, x, s) for k, t, x, s in c.execute('SELECT key, top_index, xy30, scores FROM rows WHERE window_id=?', (w,))}; st = {k: (o, d) for k, o, d in c.execute('SELECT key, objects, dxy FROM landed WHERE window_id=?', (w,))}
            want = {k for k, *_ in acts(row) if not k.startswith('O:')} if product == 'N2' else {k for k, _ in plan}; assert len(want) == row_keys(product, row)
            if set(got) != want: res['keys_failed'].append([a, w, len(got), len(want)])
            bad = landed_bad(st, tracks, plan); bad and res['landed_failed'].append([a, w, len(bad), sorted(bad)[:3]]); r['rows'] += len(got); r['landed'] += len(st); r['landed_values'] += sum(len(d) // 8 for _, d in st.values()); res['values_failed'] += sum(not value_ok(*v) for v in got.values()); r['distinct_rows'] += len(set(got.values())); r['windows_with_draws'] += bool(got)
            if product == 'N2': n2[a] = got
            if not neg.get(a) and len(st) > (0 if product == 'N2' else 1) and not bad:
                k = plan[0][0]; o, d = st[k]; v = np.frombuffer(d, '<f8').copy(); i = int(np.flatnonzero(np.isfinite(v))[0]) if np.isfinite(v).any() else None
                if i is not None:
                    v[i] = np.nextafter(v[i], 9.); zero = np.where(np.isfinite(np.frombuffer(d, '<f8')), 0., np.nan); other = lambda **q: bool(landed_bad(st, tracks, planned(product, q.get('amp', amp), q.get('exp', exp), q.get('level', level), row, q.get('index', idx[row['scenario_id']]))))
                    neg[a] = dict(one_value_one_float64_step=bool(landed_bad({**st, k: (o, v.tobytes())}, tracks, plan)), no_displacement=bool(landed_bad({**st, k: (o, zero.tobytes())}, tracks, plan)), another_object=bool(landed_bad({**st, k: ((np.frombuffer(o, '<i8') + 1).tobytes(), d)}, tracks, plan)), one_missing=bool(landed_bad({x: y for x, y in st.items() if x != k}, tracks, plan)), next_window_stream=other(index=idx[row['scenario_id']] + 1), other_experiment=other(exp=exp % 3 + 1), other_level=other(level=level + 1), double_length=other(amp=2 * amp), other_seed=bool(identity(meta[a], a, seed + 1, expect)), other_weight=bool(identity(meta[a], a, seed, dict(expect, weight='x'))), stand_in_forward=bool(identity(dict(meta[a], predictor='marker'), a, seed, expect)))
        if len(n2) == 2: p, q = n2.values(); res['n2_rows_that_differ_between_amplitudes'] += sum(p[k] != q.get(k) for k in p)
    if got: t, x, s = next(iter(got.values())); neg['values'] = dict(not_finite=not value_ok(t, np.full(360, np.nan).tobytes(), s), other_first_choice=not value_ok((t + 1) % 6, x, s), short=not value_ok(t, x[:-8], s))
    draws = lambda a: res['arms'][a]['distinct_rows'] > res['arms'][a]['windows_with_draws']
    res['reached'] = {'N1_0.1': draws('N1_0.1'), 'N1b_0.1': draws('N1b_0.1'), 'N2': res['n2_rows_that_differ_between_amplitudes'] > 0}; flat = {f'{a} {k}': v for a, d in neg.items() for k, v in d.items()}; res['negatives'] = {k: 'fails as required' if v else 'DID NOT FAIL' for k, v in flat.items()}
    res['exit'] = 2 if res['keys_failed'] or res['identity_failed'] else 3 if res['landed_failed'] else 5 if res['values_failed'] or not all(res['reached'].values()) else 4 if set(neg) != set(ARMS) | {'values'} or not all(flat.values()) else 0
    return res
