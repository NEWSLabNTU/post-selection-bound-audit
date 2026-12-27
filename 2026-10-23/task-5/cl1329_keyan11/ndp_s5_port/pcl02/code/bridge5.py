"""NDPNet S5 E9, research 11 candidate 2026-12-22 (241 side; not executed on the PC).
Lane-level real-data domain for lanes5: one process binds the real inputs once (bridge.Domain.bound, same file list,
same checks) and runs several whole buckets, each on a fresh Series built by the same constructor that
retained107.binding5.Bound uses.  Differences from bridge.Domain, and nothing else:
  configs cover every group of the lane's buckets (not one bucket);
  mark() checks that the group belongs to the lane's buckets (not to one bucket);
  stage_private() only in the lane that holds bucket 0;
  new_series()/make() for lanes5 (make = lane.make_group of the old lane.py, unchanged in substance)."""
from contextlib import contextmanager, ExitStack
from pathlib import Path
from hashlib import sha256
import json
from first_bucket import need
import s5_buckets_pc as buckets
import bridge


class Domain5(bridge.Domain):
    def __init__(self, t, lane_buckets, cpu, bundle):
        from retained107 import engine as e
        from retained107.binding5 import SOURCE
        self.engine, self.bundle, self.context, self.cpu = e, bundle, t.context, cpu
        self.ticket = t
        self.buckets_of_lane = tuple(lane_buckets)
        self.j = None
        self.main, self.boundary = bundle.main, bundle.boundary
        need(bundle.source_sha == SOURCE and sha256(bundle.source_bytes).hexdigest() == SOURCE)
        pins = self.pins = json.loads(bundle.source_bytes)
        need(pins['scope'] == 'E9' and pins['model'] == 'NDPNet')
        need(tuple(pins['ledgers']) == tuple(map(str, e.SEEDS)))
        need(self.main.code() == bundle.reader_code)
        need(self.main.r.cl298_core.rss_check.__globals__['RSS_LIMIT_GB'] * 2 ** 30 == t.worker_bytes)
        need(self.main.r.fit.__globals__['cl298_core'] is self.main.r.cl298_core)
        self.fixed = dict(pins['support'], model='NDPNet', scope='E9', review_only=False,
                          source=SOURCE, clearance=t.context, ledgers=pins['ledgers'],
                          code=bundle.reader_code, training_status=pins['training_status'])
        self.configs = {}
        part = buckets.partition(e)
        for j in self.buckets_of_lane:
            for g in part[j]:
                plan = dict(e.SPEC, group=list(g))
                h = self.main.identity(plan)
                cfg = dict(self.fixed, plant=plan, scientific_approval=h, positive_control=h)
                self.configs[self.main.identity(cfg)] = cfg
        self.active = False
        self.stage = None
        self.bound_obj = None

    def mark(self, g, stage, seed):
        need(g[0] in self.buckets_of_lane)
        self.stage(g, stage, seed)
        self.bundle.mark(g[0], g, stage, seed)

    def stage_private(self, rows, summary, proof):
        need(self.active and 0 in self.buckets_of_lane and proof.faults() and proof.cv_both())
        return self.bundle.stage_private(rows, summary, proof)

    # ----- the env interface of lanes5
    @property
    def root(self):
        return self.bundle.code

    def peak_bytes(self):
        return self.bundle.peak_bytes()

    def open(self, lane):
        self.stage = lane.stage
        self._cm = self.bound()
        self.bound_obj = self._cm.__enter__()
        need(self.bound_obj.host is self and self.bound_obj.series.eps == self.ticket.eps)
        return True

    def new_series(self):
        from retained107.engine import Series
        b = self.bound_obj
        s = b.series if not b.series.results and not b.series.base else None
        if s is None:
            s = Series(self.main, self.boundary, b.series.ordered, b.series.dbs, eps=self.ticket.eps)
        b.series = s
        return s

    def make(self, s, g):
        from retained107.binding5 import Group
        need(s is self.bound_obj.series)
        main = s.main
        plant = dict(self.engine.SPEC, group=list(g))
        pin = main.identity(plant)
        cfg = dict(self.bound_obj.fixed, plant=plant, scientific_approval=pin, positive_control=pin)
        return Group(self.bound_obj, g, main.identity(cfg)), cfg

    @property
    def buckets(self):
        return buckets
