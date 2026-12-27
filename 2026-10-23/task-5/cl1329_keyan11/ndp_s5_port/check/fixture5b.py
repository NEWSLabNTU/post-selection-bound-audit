"""PC only, research 11, 2026-12-22. Version b of fixture5.py (adds DB.window, copied from mini.py).
Invented-data fixture for the NDPNet S5 engine, with the code root as a parameter.
Twenty-five invented windows, three invented seed ledgers, no file read outside the given code root.
The window and ledger construction is copied from cl436.../cl1330_ndp_s5/retained107/mini.py (the fixture used by the
original executor); the only changes are: the code root is an argument (old staged package or the new port package),
fold() comes from that root's retained107/independent5.py, and each runtime carries a 'bound.host' so the stage
wrappers of bridge.py can be exercised.  load(code_root) must be called once per process before anything else."""
import functools, hashlib, sys
from io import BytesIO
from pathlib import Path
from types import SimpleNamespace as NS

ENTRY = 'tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
X = NS()   # filled by load()


def load(code_root, stage_hook=None):
    code = Path(code_root).resolve()
    sys.path[:0] = [str(code), str(code / ENTRY)]
    import numpy as np
    import main as M, adapter_r3 as B, source5 as S, policies
    from retained107 import engine, independent5 as O
    assert Path(M.__file__).resolve() == code / ENTRY / 'main.py' and Path(engine.__file__).resolve().parent == code / 'retained107'
    policies.core.Config = functools.partial(policies.core.Config, threads=1)
    policies.core.setup_torch(policies.core.Config())
    cfg = dict(model='NDPNet', scope='E9', code=M.code(), review_only=False,
               training_status={str(s): 'pending_control' for s in S.SEEDS}, source='synthetic', ledgers='fixture',
               order_sha='fixture', folds='fixture', clearance='fixture')
    rng = np.random.default_rng(771)
    ordered = []
    for n in range(25):
        key = 'fixture' + str(n)
        fold = O.fold(key)
        m = dict(id=key, slots=list(range(32)), outside=[32], index_number=n, fold=fold, actions=94,
                 heading=.2, origin=[4., 7.], context=rng.normal(size=18),
                 speed=(.1, 1., 6.)[sum(r['fold'] == fold for r in ordered) % 3] + n / 100,
                 history=dict(s0_obj_trajs=np.zeros((32, 21, 39)), s0_obj_trajs_mask=np.ones((32, 21), bool)))
        m['cv'] = np.tile(m['origin'], (30, 1))
        ordered.append(m)
    lex = sorted(m['id'] for m in ordered)
    for m in ordered:
        m['lexical'] = lex.index(m['id'])
    assert set(m['fold'] for m in ordered) == set(range(5))

    class DB:
        name = 'NDPNet'
        checkpoint = 'synthetic'

        def __init__(self, seed):
            self.seed = seed
            self.index = {}
            blob = bytearray()
            for m in ordered:
                a = np.zeros(m['actions'], dtype=S.ROW)
                start = len(blob) // 2933
                a['ordinal'] = start + np.arange(len(a))
                a['scores'] = rng.random((len(a), 6))
                a['top'] = a['scores'].argmax(1)
                a['xy'] = m['origin'] + (rng.normal(0, .012, (len(a), 6, 1, 2)) + np.array([2., .1])) * S.U[:, None]
                raw = a.tobytes()
                self.index[m['id']] = start, len(a), None, hashlib.sha256(raw).hexdigest()
                blob.extend(raw)
            self.blob = bytes(blob)
            self.path = NS(open=lambda mode: BytesIO(self.blob))

        def window(self, m):
            # Copied from mini.py (version 01 of this fixture left it out).
            start, n, _, _ = self.index[m['id']]
            with self.path.open('rb') as f:
                f.seek(start * 2933)
                a = np.frombuffer(f.read(n * 2933), M.adapter.ROW)
            return list(zip(M.r.menu(m['slots'], m['outside'], M.r.MODELS['NDPNet']), a['xy'], a['scores'], a['top']))

    dbs = {s: (DB(s), {}) for s in S.SEEDS}
    for j, w in enumerate(ordered):
        hist = w['history']
        hist.update(cand_ids=w['outside'], slot_ids=w['slots'],
                    cand_obj_trajs=np.zeros((1, 21, 39)), cand_obj_trajs_mask=np.ones((1, 21), bool))
        hist['s0_obj_trajs'][1:, :, 0] = np.arange(1, 32)[:, None]
        hist['cand_obj_trajs'][0, :, 0] = j / 2
    X.__dict__.update(np=np, M=M, B=B, S=S, O=O, engine=engine, cfg=cfg, ordered=ordered, dbs=dbs, code=code,
                      host=NS(stage=stage_hook or (lambda g, name, seed: None)))
    return X


class Fixture:
    """One runtime per group, same interface as mini.Fixture, plus bound.host for bridge.staged_inputs."""
    scope = 'E9'

    def __init__(self, group):
        M, cfg = X.M, X.cfg
        self.group = group
        self.targets = {}
        self.cfg = dict(cfg, plant=dict(X.engine.SPEC, group=list(group)))
        self.cfg['positive_control'] = self.cfg['scientific_approval'] = M.identity(self.cfg['plant'])
        self.pin = M.identity(self.cfg)
        self.bound = NS(host=X.host)

    def verify(self, p, c): return self.pin == p == X.M.identity(c)

    def verified_evidence(self, p, c, stage): return stage == 'plan' and self.verify(p, c)

    def audited_inputs(self, p):
        assert self.pin == p
        return dict(scope='E9', source='synthetic', reader=X.M.code(), ledger_refs='fixture', shared_support='fixture',
                    bound_folds='fixture', training_status=X.cfg['training_status'], plan=self.cfg['positive_control'],
                    readback_verified=True, isolation_verified=True, source_kind='synthetic_only',
                    independent_domain=True, no_truth_handle=True)

    def independent_records(self, p, seed):
        assert p == self.pin
        db = X.dbs[seed][0]
        with db.path.open('rb') as f:
            for m in X.ordered:
                start, n, _, sha = db.index[m['id']]
                f.seek(2933 * start)
                yield m, X.S.records(f.read(n * 2933), m, start, sha)

    def bind_synthetic(self, p, s, y):
        assert p == self.pin and s not in self.targets and y.synthetic
        self.targets[s] = y
        return True

    def source_matches(self, p, s, y, t):
        return p == self.pin and t == 'synthetic_only' and y is self.targets[s]

    def mark(self, stage, seed):
        X.host.stage(self.group, stage, seed)


def new_series():
    return X.engine.Series(X.M, X.B, X.ordered, X.dbs, eps=1e-6)
