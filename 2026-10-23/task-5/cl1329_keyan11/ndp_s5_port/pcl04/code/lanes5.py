"""NDPNet S5 E9, research 11 PC candidate 2026-12-22. Fixed-lane runner replacing the old parent/child scheduler.
No dynamic admission, no resampling, no restart, no retry. Each lane is one independent process that runs a fixed,
pre-assigned list of whole buckets (j draws) in the given order, one fresh Series per bucket, groups inside a bucket in
the original order (s5_buckets_pc.run_bucket, unchanged).  The lane holding bucket 0 runs it last, then waits for the
nineteen other bucket packets, verifies them and reduces all 107 groups with s5_buckets_pc.reduce_buckets (unchanged).
Timing and stopping follow the K6 a03 budget rule: after the lane's first group, estimate = init + G + 1.25 G (n-1) + tail;
the lane continues only if that fits the limit and the absolute end; before every later group the remaining charge is
checked again.  Any exception writes one fault record (stage, type, time, package frames by file/function/line only;
no message, locals, paths or values) and marks the lane stopped; every other lane stops at its next stage mark.
The caller (entry5 on 241, or the PC fixture) supplies env and the recorder; this module opens no input itself."""
import os, pickle, time, hashlib, traceback
from pathlib import Path

ORDER = (*range(1, 20), 0)
LANES3 = {'A': (1, 4, 5, 6, 7, 8, 9), 'B': (2, 10, 11, 12, 13, 14, 15), 'C': (3, 16, 17, 18, 19, 0)}
SERIAL = {'S': ORDER}
SIZE = {j: (7 if j == 0 else 12 if j <= 3 else 4) for j in ORDER}
STAGES = ('setup', 'bind', 'series', 'plants', 'reference', 'seed', 'fit_F0-29', 'fit_F0-36-weight6', 'policies',
          'joint', 'group_end', 'packet', 'wait_peers', 'verify_peers', 'reduce', 'sink', 'close')


class Hold(RuntimeError):
    """Stop without a fault: budget, absolute end, or a peer lane stopped.  No next group, no new attempt."""


def need(ok, what='S5 lane'):
    if not ok:
        raise ValueError(what)


def plan_check(lanes):
    """Every bucket exactly once over all lanes, bucket 0 last in its lane, lane names short and distinct."""
    need(isinstance(lanes, dict) and 1 <= len(lanes) <= 3, 'lane count')
    flat = [j for b in lanes.values() for j in b]
    need(sorted(flat) == sorted(ORDER) and len(flat) == 20, 'each bucket exactly once')
    need(all(name.isalpha() and len(name) == 1 for name in lanes), 'lane names')
    owner = [n for n, b in lanes.items() if 0 in b]
    need(len(owner) == 1 and lanes[owner[0]][-1] == 0, 'bucket 0 last')
    return owner[0]


def groups_of(buckets):
    return sum(SIZE[j] for j in buckets)


def frames(exc, root):
    """Package frames only: [relative file, function, line].  Frames outside the package are counted, not named."""
    out, outside = [], 0
    for t in traceback.extract_tb(exc.__traceback__):
        try:
            rel = Path(t.filename).resolve().relative_to(root).as_posix()
        except ValueError:
            outside += 1
            continue
        out.append([rel, t.name, t.lineno])
    return out, outside


def verify_rows(e, buckets, j, packet):
    # Copied unchanged in substance from the old lane.py (verify_rows); checks only aggregates of one bucket.
    tag, rows, desc = packet
    need(tag == j and tuple(rows) == buckets.partition(e)[j] and tuple(desc) == e.SEEDS, 'packet bucket')
    zero = rows[j, 'P0', 0, 0]
    for g, row in rows.items():
        good = row['passing']
        need(good == tuple(s for s in e.SEEDS if s in good), 'packet passing')
        joint = len(good) >= 2 and good == zero['passing']
        need(row['matched_joint'] == joint and row['views'] == 6, 'packet joint')
        need(row['eligible'] == {s: s in good and s in zero['passing'] for s in e.SEEDS}, 'packet eligible')
        supports = [(s,) for s in e.SEEDS] + ([good] if joint else [])
        need(set(row['cells']) == {(u, v) for u in supports for v in e.VIEWS}, 'packet cells')
        for k, cell in row['cells'].items():
            need(set(cell) == {'W2', 'W4'}, 'packet cell keys')
            for key, val in cell.items():
                need(val.W0 == zero['cells'][k][key].U, 'packet W0')


def collect(e, buckets, context, items):
    """items: [(j, raw bytes, recorded sha)] for every bucket except 0.  Rejects a missing, extra, repeated,
    mislabelled or altered packet before anything is reduced."""
    js = [j for j, _, _ in items]
    need(len(js) == len(set(js)), 'repeated bucket')
    need(set(js) == set(range(1, 20)), 'missing or extra bucket')
    out = {}
    for j, raw, h in items:
        need(hashlib.sha256(raw).hexdigest() == h, 'packet digest')
        tag, packet = pickle.loads(raw)
        need(tag == context, 'packet context')
        verify_rows(e, buckets, j, packet)
        out[j] = packet
    return [out[j] for j in range(1, 20)]


class Lane:
    def __init__(self, env, rec, cfg, lane):
        """cfg: dict(context, attempt, lanes, limit_s, tail_s, factor_permille, end_ns, worker_bytes, eps)."""
        self.env, self.rec, self.cfg, self.name = env, rec, cfg, lane
        self.owner = plan_check(cfg['lanes'])
        self.buckets = tuple(cfg['lanes'][lane])
        self.n = groups_of(self.buckets)
        need(cfg['factor_permille'] >= 1000 and 0 < cfg['tail_s'] < cfg['limit_s'] and 0 < cfg['eps'] <= 1e-6)
        self.start = time.monotonic_ns()
        self.where = dict(bucket=None, group=None, stage='setup', seed=None)
        self.serial = 0
        self.done = 0
        self.first_ns = None
        self.charge_ns = None
        self.stopped = False

    # ----- clock and limits
    def elapsed(self):
        return time.monotonic_ns() - self.start

    def fits(self, remaining_ns):
        return (self.elapsed() + remaining_ns <= self.cfg['limit_s'] * 10 ** 9 and
                time.time_ns() + remaining_ns < self.cfg['end_ns'])

    def guard(self):
        if self.rec.peer_stopped(self.name):
            raise Hold('peer')
        if time.time_ns() >= self.cfg['end_ns'] or self.elapsed() >= self.cfg['limit_s'] * 10 ** 9:
            raise Hold('limit')

    # ----- stage marks (also called through bridge.staged_inputs and runtime.mark)
    def stage(self, g, name, seed):
        need(name in STAGES, 'stage name')
        high = self.env.peak_bytes()
        need(type(high) is int and 0 < high <= self.cfg['worker_bytes'], 'memory')
        self.serial += 1
        self.where = dict(bucket=None if g is None else g[0], group=None if g is None else list(g), stage=name, seed=seed)
        self.rec.log('stage', serial=self.serial, **self.where, cpu_ns=time.process_time_ns(),
                     peak_bytes=high, mono_ns=self.elapsed())
        self.guard()

    # ----- the group gate, called by run_bucket in place of engine.one
    def one(self, e, main, boundary, runtime, *args, **kw):
        from bridge import staged_inputs
        g = runtime.group
        self.guard()
        if self.done:
            remaining = (self.n - self.done) * self.charge_ns + self.cfg['tail_s'] * 10 ** 9
            if not self.fits(remaining):
                raise Hold('budget')
        main, runtime = staged_inputs(main, runtime)
        t0 = time.monotonic_ns()
        r = e.one(main, boundary, runtime, *args, **kw)
        self.done += 1
        self.stage(g, 'group_end', None)
        self.rec.log('group', group=list(g), done=self.done, of=self.n, group_ns=time.monotonic_ns() - t0,
                     cpu_ns=time.process_time_ns(), peak_bytes=self.env.peak_bytes())
        if self.done == 1:
            self.decide(time.monotonic_ns() - self.bucket_t0)
        return r

    def decide(self, group_ns):
        """K6 a03 rule: estimate = init + G + factor*G*(n-1) + tail; continue only if it fits limit and end."""
        f = self.cfg['factor_permille']
        self.first_ns = group_ns
        self.charge_ns = (group_ns * f + 999) // 1000
        estimate = self.init_ns + group_ns + self.charge_ns * (self.n - 1) + self.cfg['tail_s'] * 10 ** 9
        cap = (self.cfg['limit_s'] * 10 ** 9 - self.cfg['tail_s'] * 10 ** 9 - self.init_ns) * 1000 // (1000 + f * (self.n - 1))
        go = estimate <= self.cfg['limit_s'] * 10 ** 9 and time.time_ns() + estimate - self.elapsed() < self.cfg['end_ns']
        self.rec.log('decision', init_s=self.init_ns / 1e9, first_group_s=group_ns / 1e9, groups=self.n,
                     estimate_s=estimate / 1e9, first_group_cap_s=cap / 1e9, limit_s=self.cfg['limit_s'],
                     tail_s=self.cfg['tail_s'], factor_permille=f, peak_bytes=self.env.peak_bytes(),
                     choice='continue' if go else 'stop')
        if not go:
            raise Hold('budget')

    # ----- one lane, start to end
    def run(self):
        e, B = self.env.engine, self.env.buckets
        try:
            self.rec.prepare()               # exclusive records of this lane; a repeated bucket stops here
        except BaseException:
            return 2
        try:
            self.rec.log('start', lane=self.name, buckets=list(self.buckets), groups=self.n, pid=os.getpid(),
                         context=self.cfg['context'], attempt=self.cfg['attempt'])
            self.stage(None, 'bind', None)
            self.env.open(self)              # binds inputs once (and on 241 isolates the process)
            self.init_ns = self.elapsed()
            self.rec.log('cache', init_s=self.init_ns / 1e9, peak_bytes=self.env.peak_bytes())
            j0 = None
            for j in self.buckets:
                self.rec.claim(j)            # exclusive per-bucket use: a second run of a bucket cannot start
                self.bucket_t0 = time.monotonic_ns()
                self.stage((j, 'P0', 0, 0), 'series', None)
                s = self.env.new_series()
                gate = _Gate(self, e)

                def make(g, s=s):
                    return self.env.make(s, g)
                packet = B.run_bucket(gate, s, j, make)
                need(packet[0] == j and tuple(packet[1]) == B.partition(e)[j], 'bucket result')
                if j:
                    self.stage((j, 'P0', 0, 0), 'packet', None)
                    raw = pickle.dumps((self.cfg['context'], packet), protocol=5)
                    self.rec.put_packet(j, raw)
                else:
                    j0 = (s, packet)
                del s, packet
            if j0 is not None:
                self.reduce(*j0)
            self.rec.log('closed', lane=self.name, groups=self.done, elapsed_s=self.elapsed() / 1e9,
                         cpu_s=time.process_time_ns() / 1e9, peak_bytes=self.env.peak_bytes())
            return 0
        except Hold as h:
            self.rec.stop(self.name, 'hold', str(h.args[0]) if h.args else 'hold')
            self.rec.log('held', reason=str(h.args[0]) if h.args else 'hold', **self.where, done=self.done,
                         elapsed_s=self.elapsed() / 1e9)
            return 3
        except BaseException as exc:
            fr, outside = frames(exc, self.env.root)
            self.rec.fault(dict(lane=self.name, pid=os.getpid(), kind=type(exc).__name__, **self.where,
                                serial=self.serial, done=self.done, frames=fr, outside_frames=outside,
                                at_ns=time.time_ns(), mono_ns=self.elapsed()))
            self.rec.stop(self.name, 'fault', type(exc).__name__)
            return 1

    def reduce(self, s, packet):
        e, B = self.env.engine, self.env.buckets
        need(not s.failed and s.evidence.finished and s.evidence.faults() and s.evidence.cv_both(), 'bucket 0 evidence')
        self.stage((0, 'P0', 0, 0), 'wait_peers', None)
        items = self.rec.wait_packets(self, range(1, 20))
        self.stage((0, 'P0', 0, 0), 'verify_peers', None)
        packets = collect(e, B, self.cfg['context'], items)
        packets.append(packet)
        self.stage((0, 'P0', 0, 0), 'reduce', None)
        rows, summary = B.reduce_buckets(e, packets, s)
        need(tuple(rows) == tuple(e.groups()) and not summary['release'] and not summary['zero_proven']
             and summary['scope'] == 'E9', 'reduction')
        need(all(rows[k] is r for k, r in s.results.items()), 'bucket 0 rows')
        need(summary['faults_by_seed'] is s.evidence.by_seed and summary['joint_faults'] is s.evidence.detected, 'fault record')
        self.stage((0, 'P0', 0, 0), 'sink', None)
        seal = self.env.stage_private(rows, summary, s.evidence)
        self.rec.log('reduced', groups=len(rows), seal=seal)


class _Gate:
    """Stands in for the engine module inside run_bucket: every attribute is the engine's, one() goes through the lane."""
    def __init__(self, lane, engine):
        self._lane, self._engine = lane, engine

    def __getattr__(self, k):
        return getattr(self._engine, k)

    def one(self, main, boundary, runtime, *args, **kw):
        return self._lane.one(self._engine, main, boundary, runtime, *args, **kw)
