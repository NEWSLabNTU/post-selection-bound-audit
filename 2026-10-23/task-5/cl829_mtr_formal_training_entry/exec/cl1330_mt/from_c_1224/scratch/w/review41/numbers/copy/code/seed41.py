"""One seed of the first read in its own process, from the checked release to its accepted records.
Before the label source is opened: release, prelabel receipts of all three seeds, room on disk and in memory, folders. A refusal
there spends nothing. Then ACCESS_<seed>.jsonl is created exclusively and synced, and only then the source is opened, once. The truth
stays in this process. staged_r10.seed_stage() makes F first and C after it.
The process does not end while staged_r10.unfinished() names anything: it calls finish() on a new private folder, twice by itself,
each time with F and C opened once more through the same reader; what is then still open, a fault of the stage itself, or a record
that check_records40.py refuses is written to HOLD_<seed>_<k>.json and the process waits, with everything in memory, for
orders/ORDER_<seed>_<k>.json = {"action", "by", "hold", "seed"}; hold = the digest of that HOLD file. Actions:
  finish  finish() once more on a new folder      check   run the acceptance once more
  stage   the whole stage once more in a new folder with the truth still in memory; only where the stage itself failed
  accept  a person has judged what the acceptance refused; the records stay as they are
  end     end the process; what is open stays named and is lost with it
The label source is never opened a second time. SIGHUP, SIGINT and SIGTERM are ignored from the access on.
HANDED_<seed>.json is written last. Exit 0 done, 10 refused with nothing spent, 20 ended by an order.
Usage (by parent41.py): seed41.py <release> <sha256> <seed>"""
import json
import signal
import subprocess
import sys
import time
from types import SimpleNamespace as NS

import numpy as np

import common41 as c
import labels41
import ledger41
import staged_r10 as staged
from store41 import Refused, Sink, digest, fresh, need, put, read_json, sha, wire

BY_ITSELF = 2
ROOM_GB, MEMORY_GB = 5., 16.


class Truth:
    """The one opening of the label source."""

    def __init__(self, r, src, seed):
        self.r, self.src, self.seed, self.y, self.selected, self.opened = r, src, seed, None, None, False

    def take(self):
        if self.y is None:
            need(not self.opened, 'label_source_consumed')
            r, src, doc = self.r, self.src, self.r.doc
            source = labels41.attach(r.rel, src.files, self.seed)
            try:
                put(r.path('ACCESS', self.seed), wire(dict(
                    seed=self.seed, attempt=1, at=c.clock(), run=doc['run'], release=r.rel.sha, purpose=doc['kind'], labels=doc['labels'],
                    ledgers={k: doc['ledgers'][str(self.seed)][k] for k in ('F', 'C', 'O', 'O_CERT')}, shared_log=doc['access_log'])))
            except FileExistsError:
                raise Refused('attempt_consumed')
            self.opened = True
            for s in ('SIGHUP', 'SIGINT', 'SIGTERM'):
                if hasattr(signal, s):
                    signal.signal(getattr(signal, s), signal.SIG_IGN)
            y = []
            for i, (sid, valid, t) in enumerate(source.scan([dict(scenario_id=f.sid, sdc_id=f.ego, superset_index=src.origin[i]) for i, f in enumerate(src.fixed)])):
                need(i < len(src.ids) and sid == src.ids[i] and np.shape(valid) == (30,) and np.asarray(valid).all(), 'label_window')
                t = np.array(t, dtype=np.float64)
                need(t.shape == (30, 2) and np.isfinite(t).all(), 'label_window')
                y.append(t)
            need(len(y) == len(src.ids), 'label_count')
            found = source.annotations(src.ids)
            absent = frozenset() if doc['science']['annotation_absent'] == 'empty_set' else None
            self.selected = [frozenset(found[s]['selected']) if s in found else absent for s in src.ids]
            self.unannotated = sum(s not in found for s in src.ids)
            self.y = y
        return self.y


class Seed:
    def __init__(self, rel, seed):
        self.r, self.seed, self.t0, self.holds, self.folders = c.Run(rel), seed, time.time(), 0, []
        r, doc = self.r, rel.doc
        need(not r.path('ACCESS', seed).exists(), 'attempt_consumed')
        for s in c.SEEDS:
            p = read_json(r.path('PRELABEL', s))
            need(p['release'] == rel.sha and p['seed'] == s, 'prelabel_receipt')
            if s < seed:
                need(read_json(r.path('HANDED', s))['release'] == rel.sha, 'order_of_seeds')
        need(c.free_gb(r.root) >= ROOM_GB, 'room_on_disk')
        need(c.available_gb() >= MEMORY_GB or rel.mode == 'made-up', 'memory')
        self.src = src = c.reader(rel, 'seed_%d' % seed)
        src.roster()
        need(src.index == p['index'] == read_json(r.path('PRELABEL', seed))['index'], 'roster_changed')
        src.histories()
        src.open(seed)
        self.table = ledger41.table(src.files, doc['tables'][str(seed)], seed)
        self.draws = c.registered(len(src.ids))
        self.binding = c.binding(src, doc, seed)
        self.truth = Truth(r, src, seed)
        self.log = c.line(r.admin / ('STORE_%d.jsonl' % seed))
        for spare in (False, True):
            if r.spare or not spare:
                r.records(seed, spare).mkdir(mode=0o700, exist_ok=True)

    def folder(self, kind, spare=False):
        base = self.r.records(self.seed, spare)
        k = 1 + sum(p.name.startswith(kind + '_') for b in {self.r.records(self.seed), base} for p in b.iterdir())
        new = fresh(base, '%s_%02d' % (kind, k))
        return Sink(new, self.log), new

    def stage(self):
        src, seed, doc, truth = self.src, self.seed, self.r.doc, self.truth
        sink, where = self.folder('stage')
        pair = c.paired(src, doc, seed)

        def stream():
            y = truth.take()
            yield from c.formal(src, seed, pair, y, truth.selected)

        def second():
            yield from c.second_view(src, seed, truth.y)
        view = NS(seed=seed, model='MTR', cuts=src.cuts, table=self.table, tolerance=tuple(float(x) for x in doc['science']['tolerance']),
                  stream=stream(), independent=second())
        cert = NS(seed=seed, ordered=src.ids, stream=c.certificate(src, seed, pair))
        self.folders = [where]
        return staged.seed_stage(seed, src.ids, src.origin, view, self.draws, cert, pair.orders(), sink, self.binding)

    def finish(self, out, spare=False):
        """Whatever finish() raises leaves the seed as it was."""
        sink, where = self.folder('finish', spare)
        self.folders.append(where)
        return staged.finish(out, sink, self.draws, c.again(self.src, self.seed, 'F'), c.again(self.src, self.seed, 'C'))

    def accept(self):
        k = 1 + len(list(self.r.admin.glob('CHECK_%d_*' % self.seed)))
        p = subprocess.run([sys.executable, '-B', '-s', str(c.HERE / 'check_records40.py'), *map(str, self.folders)], capture_output=True)
        put(self.r.path('CHECK', self.seed, k), wire(dict(rc=p.returncode, folders=[str(f) for f in self.folders],
                                                          out=p.stdout.decode('utf-8', 'replace'), err=p.stderr.decode('utf-8', 'replace')[-4000:])))
        return p.returncode

    def wait(self, state, allowed, **more):
        """Name what is open and wait for a person. Returns the order."""
        self.holds += 1
        k = self.holds
        data = wire(dict(more, seed=self.seed, state=state, allowed=list(allowed), run=self.r.doc['run'], at=c.clock(), folders=[str(f) for f in self.folders]))
        kept = False
        c.say(step='seed', seed=self.seed, state='holding', why=state, hold=sha(data), order='ORDER_%d_%02d.json' % (self.seed, k))
        while True:
            if not kept:                                 # a full disk must not end the wait
                try:
                    put(self.r.path('HOLD', self.seed, k), data)
                    kept = True
                except FileExistsError:
                    kept = True
                except OSError:
                    pass
            try:
                x = json.loads((self.r.orders / ('ORDER_%d_%02d.json' % (self.seed, k))).read_bytes())
                if x['seed'] == self.seed and x['hold'] == sha(data) and x['action'] in allowed and x['by']:
                    c.say(step='seed', seed=self.seed, state='order taken', action=x['action'])
                    return x
            except (OSError, ValueError, KeyError, TypeError):
                pass
            time.sleep(self.r.doc['poll_seconds'])

    def run(self):
        out, judged = None, 'none'
        while out is None:
            try:
                out = self.stage()
            except BaseException as e:
                if not self.truth.opened:
                    raise
                x = self.wait('stage_failed', ('stage', 'end') if self.truth.y is not None else ('end',), fault=c.fault(e))
                if x['action'] == 'end':
                    return 20
        c.say(step='seed', seed=self.seed, state='stage over', open=staged.unfinished(out), C='sealed' if 'C' in out.receipts else 'absent')
        tries, action = 0, 'finish'
        while True:
            while staged.unfinished(out):
                last = 'none'
                try:
                    self.finish(out, spare=bool(self.r.spare) and tries % 2 == 1)
                except BaseException as e:
                    last = c.fault(e)
                tries += 1
                if staged.unfinished(out) and tries >= BY_ITSELF:
                    x = self.wait('records_open', ('finish', 'accept', 'end'), open=staged.unfinished(out), unrecorded=dict(out.unrecorded), fault=last)
                    if x['action'] == 'end':
                        return 20
                    if x['action'] == 'accept':
                        break
            try:
                rc, why = self.accept(), 'none'
            except BaseException as e:
                rc, why = -1, c.fault(e)
            c.say(step='seed', seed=self.seed, state='acceptance', rc=rc)
            if rc in (0, 3):
                break
            x = self.wait('acceptance_refused', ('check', 'accept', 'end'), rc=rc, fault=why)
            if x['action'] == 'end':
                return 20
            if x['action'] == 'accept':
                judged = sha(wire(x))
                break
        done = dict(release=self.r.rel.sha, seed=self.seed, handed=staged.handed(out), folders=[str(f) for f in self.folders], acceptance=rc, judged=judged,
                    unannotated=self.truth.unannotated, files=self.src.files.files, bytes=self.src.files.bytes, seconds=round(time.time() - self.t0),
                    peak_mb=c.peak_mb())
        while True:                                      # the records are sealed; only this receipt keeps the process
            try:
                put(self.r.path('HANDED', self.seed), wire(done))
                break
            except OSError as e:
                self.wait('receipt_not_written', ('finish',), fault=c.fault(e))
        c.say(step='seed', seed=self.seed, state='handed', seconds=done['seconds'], peak_mb=done['peak_mb'])
        return 0


if __name__ == '__main__':
    seed, s = int(sys.argv[3]), None
    try:
        need(seed in c.SEEDS, 'seed')
        s = Seed(c.release(sys.argv[1], sys.argv[2]), seed)
        rc = s.run()
    except BaseException as e:
        if s and s.truth.opened:
            s.wait('unexpected', ('end',), fault=c.fault(e))
            sys.exit(20)
        c.say(step='seed', seed=seed, state='refused, nothing spent', **c.fault(e))
        sys.exit(10)
    sys.exit(rc)
