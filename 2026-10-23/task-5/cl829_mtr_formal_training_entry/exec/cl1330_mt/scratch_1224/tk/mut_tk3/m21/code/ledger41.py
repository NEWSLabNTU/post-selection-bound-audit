"""The label-free inputs of the MTR WOMD first read: lists, histories, the four ledgers of a seed, the correction table.
Guaranteed: every byte used comes from Files.get(path, pin), is the byte that was hashed, and carries a digest that leads back to
the release (list -> history file, ledger pin -> LEDGER.jsonl -> shard, origins -> closing -> fit). One window order holds in INPUT,
SELECTION, stage list and all four ledgers; headers, run identities, checkpoint, seed, precision, batch sizes and totals agree.
Shards of F and C pass downstream.read_shard unchanged; shards of O and O_CERT pass reference(), a copy of highest_order.reference.
Every pass over a ledger is the same generator; it keeps no window once the next one is asked for.
Not guaranteed: that the pins given are the accepted ones (release41), that O fits F (primary_local.order_view.project), what is
in READBACK.json (only its digest is checked), that a ledger was accepted, or that anybody may read a label. No label is opened."""
from collections import namedtuple
from contextlib import contextmanager
from math import fsum
from pathlib import Path
from time import perf_counter, sleep
from types import SimpleNamespace as NS
from zipfile import BadZipFile
import io
import json
import os
import stat

import numpy as np

import downstream
from fit29 import cl247_core, items18_k31, native
from store41 import Refused, digest, need, sha, wire

NAMES = ('HEADER.json', 'RUN_IDENTITY.json', 'LEDGER.jsonl', 'READBACK.json')
ROLE = dict(F=('formal', 128), C=('certificate', 1), O=('formal', 128), O_CERT=('certificate', 1))
TIME = .1 * np.arange(1, 31)
Fixed = namedtuple('Fixed', 'sid ego slots outs physical stage')


@contextmanager
def part(word):
    """A malformed input is a refusal with a fixed word; the text of a foreign exception may hold a value and is dropped."""
    try:
        yield
    except Refused:
        raise
    except downstream.Reject as e:                       # its reasons are fixed words
        raise Refused(word + '_' + str(e).replace(' ', '_')) from None
    except (ValueError, KeyError, TypeError, IndexError, AttributeError, EOFError, BadZipFile):
        raise Refused(word + '_format') from None


def shard(wid):
    return 'w/' + sha(wid.encode())[:24] + '.npz'


def rest(n, spent):
    """An optional brake for a disk that others need: the file named by FIRST_READ_PACE holds the MB/s one process may read, and may be changed at any
    time. Without that name, that file or a number in it nothing happens. It only sleeps."""
    try:
        with open(os.environ['FIRST_READ_PACE']) as f:
            rate = float(f.read())
    except (KeyError, OSError, ValueError):
        return
    if rate > 0:
        sleep(min(60., max(0., n / 1e6 / rate - spent)))


class Files:
    """Bytes by path and digest, never by path alone."""

    def __init__(self):
        self.files = self.bytes = 0
        self.seconds = 0.                                # in the reading call alone, without digests and arithmetic

    def get(self, path, pin):
        need(digest(pin), 'file_pin')
        same = lambda s: (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, stat.S_IFMT(s.st_mode))
        p = Path(path)
        try:
            need(p.is_absolute() and p.resolve(strict=True) == p, 'file_link')
            a = os.lstat(p)
            need(stat.S_ISREG(a.st_mode), 'file_kind')
            with open(os.open(p, os.O_RDONLY | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_BINARY', 0)), 'rb', buffering=0) as f:
                b, t = os.fstat(f.fileno()), perf_counter()
                data = f.read()
                self.seconds += perf_counter() - t
                c = os.fstat(f.fileno())
            d = os.lstat(p)
        except OSError:
            raise Refused('file_unreadable') from None
        need(same(a) == same(b) == same(c) == same(d) and len(data) == a.st_size, 'file_changed')
        need(sha(data) == pin, 'file_digest')
        self.files += 1
        self.bytes += len(data)
        rest(len(data), perf_counter() - t)
        return data


def latest_pair(xy, seen):
    """The gate's rule, as made35.gate_cv: latest consecutive valid pair, from frame 20."""
    for j in range(20, 0, -1):
        if seen[j] and seen[j - 1]:
            return xy[20] + (xy[j] - xy[j - 1]) / .1 * TIME[:, None]
    return None


RULES = dict(last_two_valid=cl247_core.cv_pred, latest_consecutive_pair=latest_pair)


def stage_objects(row, slots, outs):
    """<WF>/physical.py: the stage row re-indexed by object identity in slot and candidate order."""
    items = list(row['context']) + list(row['outside'])
    by = {x['track_id']: x for x in items}
    ids = [x for x in slots[1:] if x is not None]
    need(len(by) == len(items) == row['N'] == len(ids) + len(outs) and set(by) == set(ids + list(outs)), 'stage_objects')
    for i, x in enumerate(items, 1):
        need(x['rank'] == i and type(x['object_type']) is str and type(x['current_valid']) is bool and 0 <= x['history_valid_frames'] <= 21, 'stage_objects')
        d = x['current_distance']
        need(d is not None and np.isfinite(d) and d >= 0 if x['current_valid'] else d is None, 'stage_objects')
    return dict(row, context=[by[k] for k in ids], outside=[by[k] for k in outs], L=len(outs), context_occupancy=len(ids))


def reference(blob, row, role, head):
    """highest_order.reference; name and digest are checked before the bytes come here."""
    with np.load(io.BytesIO(blob), allow_pickle=False) as z:
        a = {k: z[k] for k in z.files}
    side = json.loads(bytes(a.pop('side_json')))
    need(side['packing'] == role and side['window_id'] == row['window_id'] and side['n_actions'] == row['n_actions'], 'order_window_identity')
    need(side['seed'] == head['model']['seed'] and side['checkpoint_sha256'] == head['model']['checkpoint_sha256'], 'order_model_identity')
    return a, side


class Menus:
    """One Fixed per window. The action list is made on access and not kept: 3,150,786 of them take about 0.3 GB."""

    def __init__(self, rows):
        self.rows = rows

    def __len__(self):
        return len(self.rows)

    def __getitem__(self, i):
        sid, slots, outs, stage = self.rows[i]
        return Fixed(sid, slots[0], slots, outs, native.menu(slots, outs), stage)


class Source:
    def __init__(self, files, inputs, ledgers, counts, cv_rule):
        need(cv_rule in RULES, 'cv_rule')
        self.files, self.inputs, self.ledgers, self.counts, self.cv_rule = files, inputs, ledgers, tuple(counts), cv_rule
        self.fixed = self.history = self.center = None
        self.arms = {}

    def roster(self):
        with part('roster'):
            text = {k: self.files.get(self.inputs[k]['path'], self.inputs[k]['sha256']) for k in ('input', 'selection', 'stage')}
            items, selected = (json.loads(text[k])['windows'] for k in ('input', 'selection'))
            stage = [json.loads(x) for x in text['stage'].splitlines()]
            by = {r['scenario_id']: r for r in stage}
            need(len(by) == len(stage) and [r['superset_index'] for r in stage] == list(range(len(stage))), 'stage_order')
            ids = tuple(x['meta']['window_id'] for x in items)
            need(ids and len(set(ids)) == len(ids) and list(ids) == [s['window_id'] for s in selected], 'roster_windows')
            origin = tuple(s['superset_index'] for s in selected)
            need(all(type(k) is int for k in origin) and all(a < b for a, b in zip(origin, origin[1:])), 'roster_superset_order')
            need(set(ids) <= set(by) and origin == tuple(by[w]['superset_index'] for w in ids), 'stage_join')
            rows, totals = [], [0, 0, 0]
            for w, item, s in zip(ids, items, selected):
                m = item['meta']
                slots, outs = tuple(m['slot_ids']), tuple(m['cand_ids'])
                n, actions = sum(x is not None for x in slots) - 1, len(native.menu(slots, outs))
                need(item['file'] == shard(w) and item['sha256'] == s['npz_sha256'] and digest(item['sha256']), 'roster_file')
                need((s['n_actions'], s['n_valid'], s['L_mtr']) == (actions, n + 1, len(outs)), 'roster_counts')
                need(slots[0] == m['target_id'] == by[w]['sdc_id'], 'roster_ego')
                rows.append((w, slots, outs, stage_objects(by[w], slots, outs)))
                totals = [a + b for a, b in zip(totals, (1, actions, n))]
            need(tuple(totals) == self.counts, 'roster_totals')
            # other words would leave the registered cells by type empty without a message
            need({'VEHICLE', 'PEDESTRIAN', 'CYCLIST'} <= {x['object_type'] for r in rows for x in r[3]['context'] + r[3]['outside']}, 'stage_object_types')
            rank = {w: k for k, w in enumerate(sorted(by, key=lambda x: x.encode('utf-8')))}
            self.cuts = tuple(items18_k31.history_tertile_cuts(r[3] for r in rows))
            need(np.isfinite(self.cuts).all(), 'stage_history_cuts')
        self.items, self.selected, self.ids, self.origin, self.scenes = items, selected, ids, origin, len(stage)
        self.lexical = tuple(rank[w] for w in ids)
        self.index = sha(wire([ids, origin, self.lexical, [r[1:3] for r in rows]]))
        self.fixed = Menus(rows)

    def histories(self):
        need(self.fixed is not None, 'roster_first')
        if self.history is not None:
            return
        root, kept, centers, cvs, differ = Path(self.inputs['npz_root']), [], [], [], 0
        for item, (_, slots, outs, stage) in zip(self.items, self.fixed.rows):
            with part('history'):
                with np.load(io.BytesIO(self.files.get(root / item['file'], item['sha256'])), allow_pickle=False) as z:
                    h, seen, cand, center = z['s0_obj_trajs'], z['s0_obj_trajs_mask'], z['cand_obj_trajs_mask'], z['w_center_objects_world']
                need((h.dtype, h.shape, seen.dtype, seen.shape) == (np.float32, (32, 21, 39), np.bool_, (32, 21)), 'history_shape')
                need(not outs or cand.dtype == np.bool_ and cand.shape[1:] == (21,) and len(cand) >= len(outs), 'history_shape')
                need((center.dtype, center.shape) == (np.float32, (10,)) and np.isfinite(center).all(), 'history_shape')
                need(seen[0, 20], 'history_ego_not_current')
                for objects, masks in ((stage['context'], seen[1:]), (stage['outside'], cand)):
                    need(all((x['history_valid_frames'], x['current_valid']) == (int(v.sum()), bool(v[20])) for x, v in zip(objects, masks)),
                         'history_flags')
                both = {k: f(np.asarray(h[0], float)[:, :2], seen[0]) for k, f in RULES.items()}
                x, y = both.values()
                differ += (x is None) != (y is None) or x is not None and not np.array_equal(x, y)
                cv = both[self.cv_rule]
                need(cv is None or cv.shape == (30, 2) and np.isfinite(cv).all(), 'history_cv')
            h.flags.writeable = seen.flags.writeable = False
            kept.append((h, seen))
            centers.append(center)
            cvs.append(cv)
        self.history, self.center, self.cv, self.cv_rules_differ = kept, centers, cvs, int(differ)

    def head(self, seed, arm, spec, checkpoint):
        role, size = ROLE[arm]
        order, root, pins = arm in ('O', 'O_CERT'), Path(spec['root']), spec['pins']
        need(set(pins) >= set(NAMES[:3]) and all(Path(n).name == n for n in pins), 'ledger_pins')
        need(order or (NAMES[3] in pins) == ((seed, arm) != (20261007, 'C')), 'ledger_readback_pin')
        text = {n: self.files.get(root / n, h) for n, h in pins.items()}
        head, run = json.loads(text[NAMES[0]]), json.loads(text[NAMES[1]])
        runs, model = [run], head['model']
        if 'merged_parts' in run:                        # as downstream.stream
            runs = a, b = run['part_A'], run['part_B']
            bare = lambda x: {k: v for k, v in x['model'].items() if k != 'checkpoint'}
            need(role == 'certificate' and a['part'] == 'A' and b['part'] == 'B' and bare(a) == bare(b) and
                 all(a[k] == b[k] for k in ('input_sha256', 'selection_sha256', 'launch_code')), 'ledger_merged_parts')
            run = a
        need(head['version'] == 'mtr-query-ledger-1' and head['packing'] == role and head['batch_size'] == size, 'ledger_role')
        need(run['model'] == model and run['launch_code'] == head['code'], 'ledger_run_identity')
        need(all(x['s4b']['verdict'] == 'pass' for x in runs), 'ledger_s4b')
        need(model['matmul_precision'] == 'highest', 'ledger_precision')
        need(model['seed'] == seed and model['epoch'] == 40 and model['checkpoint_sha256'] == checkpoint, 'ledger_checkpoint')
        need(run['input_sha256'] == head['cache_header_sha256'] == self.inputs['input']['sha256'] and
             run['selection_sha256'] == self.inputs['selection']['sha256'], 'ledger_inputs')
        rows = [json.loads(x) for x in text[NAMES[2]].splitlines()]
        downstream.order(head, rows, self.items, self.selected, list(self.ids))
        need(all(r['file'] == shard(r['window_id']) and digest(r['sha256']) for r in rows), 'ledger_file_names')
        want = [s['n_valid'] - 1 if order else s['n_actions'] for s in self.selected]
        need([r['n_actions'] for r in rows] == want and sum(want) == self.counts[2 if order else 1], 'ledger_totals')
        return NS(root=root, head=head, rows=rows)

    def open(self, seed):
        need(self.fixed is not None, 'roster_first')
        if seed in self.arms:
            return
        with part('ledger'):
            spec = self.ledgers[str(seed)]
            a = {arm: self.head(seed, arm, spec[arm], spec['checkpoint_sha256']) for arm in ROLE}
            for main, beside in (('F', 'O'), ('C', 'O_CERT')):
                need(all(a[main].head[k] == a[beside].head[k] for k in ('model', 'frame')), 'ledger_order_model')
            need(a['F'].head['model'].get('run_identity') == a['C'].head['model'].get('run_identity'), 'ledger_run_identity')
        self.arms[seed] = a

    def meta(self, i, selected=None):
        need(self.history is not None, 'histories_first')
        f, (h, seen) = self.fixed[i], self.history[i]
        return NS(sid=f.sid, ego=f.ego, superset_index=self.origin[i], lexical=self.lexical[i], slots=f.slots, outs=f.outs, physical=f.physical,
                  stage=f.stage, objects=f.stage, selected_ids=selected, history=dict(s0_obj_trajs=h, s0_obj_trajs_mask=seen))

    def window(self, seed, main, beside, i):
        a, side, oarr = self.arms[seed][main], None, None
        row = a.rows[i]
        with part('shard'):
            raw, native_side = downstream.read_shard(self.files.get(a.root / row['file'], row['sha256']), row, self.items[i], self.selected[i], a.head)
        if beside:
            a = self.arms[seed][beside]
            row = a.rows[i]
            with part('order'):
                oarr, side = reference(self.files.get(a.root / row['file'], row['sha256']), row, ROLE[beside][0], a.head)
        return self.meta(i), raw, native_side, side, oarr

    def feed(self, seed, main, beside):
        self.open(seed)
        for i in range(len(self.ids)):
            yield self.window(seed, main, beside, i)     # no name here holds it while the next one is read

    def formal(self, seed, order=True):
        """(m, raw, side, oside, oarr) per window, F beside O. order=False: no shard of O is opened. Nothing is opened before next()."""
        return self.feed(seed, 'F', 'O' if order else None)

    def certificate(self, seed, order=True):
        return self.feed(seed, 'C', 'O_CERT' if order else None)


def context(m):
    """<WF>/inputs.py independent_context(): the 18 context columns and the current speed, written separately from fit29.features."""
    h = m.history
    a = h['s0_obj_trajs']; mask = h['s0_obj_trajs_mask']
    need(a.shape[:2] == mask.shape and mask.shape == (32, 21) and mask[0, 20], 'context')
    v = float(np.hypot(float(a[0, 20, 35]), float(a[0, 20, 36])))
    need(np.isfinite(v), 'context')
    if not m.outs: return np.zeros(18), v
    def walk(i):
        valid = [k for k in range(21) if mask[i, k]]
        need(valid, 'context')
        first, last = valid[0], valid[-1]
        span = (last - first) * .1
        p = np.array(a[i, valid, :2], dtype=np.float64)
        step = np.diff(p, axis=0)
        segments = np.hypot(step[:, 0], step[:, 1])
        rate = fsum(segments)
        speed = 0. if not span else np.hypot(*(step[-1] / (.1 * (last - valid[-2]))))
        if not i: return speed, rate
        d = np.hypot(p[:, 0], p[:, 1])
        u = (p[-1] - p[0]) / span if span else [0., 0.]
        return [*p[-1], *u, d[-1], min(d), fsum(d) / len(d), *a[i, last, 6:9], speed,
                rate / span if span else 0., *a[i, last, 33:35], len(valid) / 21, span]
    rows = [walk(i) for i in range(1, 32)]
    x = np.array([*[fsum(col) / 31 for col in zip(*rows)], *walk(0)], np.float64)
    need(x.shape == (18,) and np.isfinite(x).all(), 'context')
    return x, v


def table(files, spec, seed):
    """Correction table of a seed: nine speed cuts and ten (30, 2) values. Real: the digest chain of feed29.table; the file under
    'files' is the canonical JSON of the candidate's 'files' field, so its own digest is the closing's 'artifact'."""
    def canonical(path, pin):
        b = files.get(path, pin)
        x = json.loads(b)
        need(wire(x) == b, 'table_canonical')
        return x
    with part('table'):
        if 'kind' in spec:
            need(set(spec) == {'kind', 'fit'} and spec['kind'] == 'made-up', 'table_spec')
            fit = json.loads(files.get(spec['fit']['path'], spec['fit']['sha256']))
        else:
            need(set(spec) == {'origins', 'closed', 'files', 'fit'}, 'table_spec')
            rec = canonical(spec['origins']['path'], spec['origins']['sha256'])['c' + str(seed)[-2:]]
            z = canonical(spec['closed']['path'], rec['closed'])
            need(rec['rows'] == 36854 and z['exit_sha256'] == rec['exit_sha'], 'table_closing')
            named = canonical(spec['files']['path'], z['artifact'])
            need(set(named) == {'fit.private', 'residuals.private'} and digest(named['residuals.private']), 'table_files')
            fit = canonical(spec['fit']['path'], named['fit.private'])
            need(len(fit['support']) == 10 and all(type(n) is int and n >= 5 for n in fit['support']), 'table_support')
            need(fit['eligibility']['all'] == rec['rows'] and sum(fit['support']) <= fit['eligibility']['eligible'] <= rec['rows'], 'table_support')
        a, b = (np.asarray(fit[k], dtype=np.float64) for k in ('cuts', 'values'))
        need(a.shape == (9,) and b.shape == (10, 30, 2) and np.isfinite(a).all() and np.isfinite(b).all() and np.all(a[1:] >= a[:-1]), 'table_shape')
    a.flags.writeable = b.flags.writeable = False
    return a, b
