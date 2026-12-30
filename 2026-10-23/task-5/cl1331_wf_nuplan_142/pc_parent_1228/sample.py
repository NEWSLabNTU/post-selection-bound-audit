"""Entirely invented host, same-pass emitter and day buffer. No I/O."""
from hashlib import sha256
from math import fsum
from types import SimpleNamespace as NS
import json
import numpy as np


def enc(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()


def digest(data):
    return sha256(data).hexdigest()


def xy(x):
    a = np.zeros((30, 2), dtype=np.float64)
    a[:, 0] = x
    return a


def make(lib, parent, events):
    seeds = lib.wire.SEEDS
    n = 10
    windows, meta, roster = [], [], []
    for i in range(n):
        suffix = str(i).zfill(2)
        recording, day = 'toy-record-' + suffix, 'toy-day-' + suffix
        stamp = 30600 + 50 * i
        ego = 'focus'
        key = enc([recording, stamp, ego]).decode()
        raw = dict(recording_id=recording, center_id=ego, anchor_us=stamp)
        wid = digest(enc(raw))
        city = lib.bands.day.CITIES[i % 5]
        vehicle, date = 'toy-car-' + suffix, 'toy-date-' + suffix
        meta.append(dict(key=key, recording=recording, day=day, city=city,
                         date=date, vehicle=vehicle, excess=1))
        roster.append((key, wid, recording, city, day, vehicle, date,
                       tuple((j, 'exit-%02d' % j, 'enter') for j in range(1, 32))))
        slots = [ego] + ['exit-%02d' % j for j in range(1, 32)]
        acts = [dict(kind='S0', slot=-1, candidate=-1, object_id=None, candidate_id=None)]
        for kind in ['D', 'R']:
            for j, obj in enumerate(slots[1:], 1):
                acts.append(dict(kind=kind, slot=j, candidate=0 if kind == 'R' else -1,
                                 object_id=obj, candidate_id='enter' if kind == 'R' else None))
        windows.append(dict(key=raw, window_id=wid, vehicle_day=day, slot_ids=slots,
                            candidate_ids=['enter'], actions=acts))

    total = dict(qualified=n, active_days=n, requested=n, no_eval_days=0, replaceable=n)
    main = NS(keys=[v['key'] for v in meta], n=n, next=0, complete=False, blocked=False,
              coverage=dict(totals=total, bits_checked=30*n), v0=np.full(n, 2.25),
              packages={}, issues={}, data={}, rows={})
    system_days, anchor, predictions = {}, {}, [{} for _ in range(n)]
    for k, s in enumerate(seeds):
        ledger = digest(enc(['toy-ledger', s]))
        day_rows = main.rows[s] = []
        main.issues[s] = [None]*n
        block = dict(window_id=tuple(w['window_id'] for w in windows), S0=[], C_med=[],
                     S=dict(acted=[], output=[], ungated_row=[]), A_S=dict(acted=[], menus=[]),
                     N6=dict(acted=[], ungated_step=[], output=[]), M1=dict(acted=[], output=[]),
                     M2=dict(acted=[], output=[]), n6_pool_code=[1]*n)
        disp = dict(acted=[], rows=[], s_output=[])
        data = main.data[s] = {arm: [] for arm in ('C-med', 'S', 'N6', 'H')}
        for i, (z, w) in enumerate(zip(meta, windows)):
            unit = (i + 3) / 16.
            p = (6 + k) * unit
            c = p + unit
            values = np.full(63, p)
            values[32:] += unit * (1 + np.arange(31) % 4)
            best = 32 + (i * 3 + k) % 31
            values[best] = p - (k + 1) * unit
            active = (i + k) % 3 != 0
            j = best if active else -1
            y = c + (values[j] - p) if active else c
            block['S0'].append(xy(p))
            block['C_med'].append(xy(c))
            block['S']['acted'].append(active)
            block['S']['output'].append(xy(y))
            block['S']['ungated_row'].append(j)
            block['A_S']['acted'].append(active)
            block['A_S']['menus'].append(np.arange(32, 63) if active else np.array([], int))
            disp['acted'].append(active)
            disp['rows'].append(j)
            disp['s_output'].append(xy(y))
            for alt in ('N6', 'M1', 'M2'):
                block[alt]['acted'].append(False)
                block[alt]['output'].append(xy(c))
            block['N6']['ungated_step'].append(xy(0.))
            day_rows.append(dict(key=z['key'], recording=z['recording'], city=z['city'],
                vehicle=z['vehicle'], date=z['date'], vehicle_day=z['day'], window_id=w['window_id'],
                L=1, s_acted=active, arms={'S':'b:%d' % j if active else 'C-med'},
                s_menu=['b:%d' % a for a in range(32, 63)] if active else []))
            idx = ((np.arange(63)+k+i) % 6).astype(np.int16)
            paths = np.zeros((63, 6, 30, 2), np.float32)
            paths[:, :, :, 0] = 250.
            paths[np.arange(63), idx, :, 0] = values[:, None]
            predictions[i][s] = paths, np.eye(6, dtype=np.float32)[idx], idx
            for arm, amount in zip(data, (c, y, c, p-values[best])):
                data[arm].append(1000.*amount)
        for arm in data:
            data[arm] = np.asarray(data[arm])
        for name in ('S0', 'C_med'):
            block[name] = np.stack(block[name])
        for name in ('S', 'N6', 'M1', 'M2'):
            block[name]['acted'] = np.asarray(block[name]['acted'], dtype=bool)
        main.packages[s] = dict(system=s, metadata=dict(rows=meta), windows=tuple(windows),
                                ledger_sha=ledger, private=block, displacement=disp)
        system_days[str(s)] = dict(ledger=ledger, windows=day_rows)
        anchor[str(s)] = dict(status='defined', point=fsum(data['C-med']-data['S']) / n)
    anchor['average'] = dict(status='defined', point=fsum(v['point'] for v in anchor.values()) / 3)
    primary = dict(coverage=main.coverage, bands={'tables':{'S-C-med':anchor}})
    day_bytes = enc(dict(schema='wf31-day-v2', systems=system_days))
    key_sha = digest(enc([(x[0], x[1]) for x in roster]))
    package = digest(enc([system_days[str(s)]['ledger'] for s in seeds] + [key_sha]))
    scope = parent.Scope('pc-new-set', 91, package, key_sha, digest(day_bytes), tuple(roster))

    class Prior:
        def __init__(self, packs, adapter):
            self.calls = 0
        def __call__(self, *args):
            self.calls += 1
        def finish(self):
            if self.calls != 3*n:
                raise AssertionError('P7 count')

    cap = lib.post.Capture(NS(P7=Prior))
    take = cap.P7(main.packages, None)
    h = NS(main=main, s3=NS(), spent=False)

    def push(key, by_seed, target, ok, *, mask30, reason):
        i = main.next
        for s in seeds:
            paths, _, idx = by_seed[s]
            x = paths[np.arange(len(idx)), idx].astype(np.float64)
            ade = 1000. * np.linalg.norm(x-target, axis=2).mean(axis=1)
            take(s, i, key, lib.post.frozen(np.repeat(ade[:, None], 3, axis=1)), reason)
        main.next += 1

    def finish():
        if h.spent or main.next != n:
            raise AssertionError('host reuse or incomplete')
        events.append('finish')
        take.finish()
        h.spent = main.complete = main.blocked = True
        return primary

    h.push, h.finish = push, finish
    for k, pred in zip(main.keys, predictions):
        cap.push(h, k, pred, xy(0.), True, mask30=np.ones(30, bool))
    return h, cap, scope, day_bytes, primary
