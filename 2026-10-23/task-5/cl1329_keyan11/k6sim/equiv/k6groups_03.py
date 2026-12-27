"""Research 11, CL1329. Equivalence evidence for a DenseTNT K6 code tree, synthetic only.

Supersedes k6groups_01.py. That driver built the comparator as Check(main, None); the directed
acceptance group (0, 'P2', 4, 0) of the registered plan needs a Coverage object there (the real
entry passes one, series19.consume241 -> Check(main, oracle)), so every tree stopped at group
index 103 with the comparator's own refusal. Here the comparator gets a fresh
orthogonal19.Coverage(main), as in the real entry, and after a full run the diagnosis is
series19.report() itself with the comparator's own coverage proof (no stub).

Per group it writes the digest of the canonical form of the result (the canon/digest arithmetic
of runtime24), in the same format as k6groups_01.py, so earlier group lines stay comparable.
Optional <first>: start at that plan index, which must be the zero-dose group of a stream (the
loop builds `base` there, as the full loop does). A partial run writes no diagnosis.

World, seeds and inputs are built exactly as in k6synth_01.py (imported from the same folder).
No study file, table, label, ledger or checkpoint is opened. One process, CPU only.

Usage: python3 -I -B k6groups_03.py <tree> <out.jsonl> <N> <NE> <SUML> <SUMN> [<first>]
"""
import hashlib, importlib.util, json, sys, time
from contextlib import ExitStack
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('k6synth_01', HERE / 'k6synth_01.py')
K = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K)          # sets the thread variables to 1 and CUDA_VISIBLE_DEVICES to empty
import numpy as np


def main():
    tree = Path(sys.argv[1]).resolve()
    out = Path(sys.argv[2])
    N, NE, SUML, SUMN = (int(v) for v in sys.argv[3:7])
    first_index = int(sys.argv[7]) if len(sys.argv) > 7 else 0
    stream = out.open('x')

    def log(**data):
        line = json.dumps(K.plain(data), sort_keys=True)
        print(line, file=stream, flush=True)
    sys.path[:0] = [str(tree), str(tree / 'cl436_womd_reader_implementation/k31_cl1027/cl1257_main')]
    import main_candidate_CL1318 as main
    from k6r3 import series19, targets19, orthogonal19
    r, common = main.r, main.common
    log(event='start', at=time.strftime('%Y-%m-%dT%H:%M:%S%z'), tree=str(tree), numpy=np.__version__,
        driver=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        world_driver=hashlib.sha256((HERE / 'k6synth_01.py').read_bytes()).hexdigest(),
        N=N, NE=NE, SUML=SUML, SUMN=SUMN, first=first_index, loadavg=open('/proc/loadavg').read().split()[:3])
    rng = np.random.default_rng(1329)
    ordered, params = K.build_world(N, NE, SUML, SUMN, common, rng)
    seeds = tuple(main.SEEDS)
    scope = {}
    exec((tree / 'runtime24.py').read_text().split('class Execution:')[0], scope)
    with ExitStack() as stack:
        checkpoints = {s: hashlib.sha256(('k11 synthetic %d' % s).encode()).hexdigest() for s in seeds}
        first = targets19.Cache(main, ordered, K.Raw(seeds[0], checkpoints[seeds[0]], params, r), stack)
        inputs = {}
        cuts = np.quantile([m['speed'] for m in ordered], [i / 10 for i in range(1, 10)])
        for s in seeds:
            if s == seeds[0]:
                db = first
            else:
                db = object.__new__(targets19.Cache)
                db.seed, db.checkpoint, db.raw, db.bins, db.desc = s, checkpoints[s], first.raw, first.bins, first.desc
            table = dict(model='DenseTNT', seed=s, checkpoint=checkpoints[s], support=np.full(10, 50),
                         cuts=cuts, values=np.random.default_rng(s).normal(0.0, 0.01, (10, 30, 2)))
            assert r.training(table, 'DenseTNT', s, checkpoints[s]) is not None
            inputs[s] = db, dict(calibration=table)
        plan = series19.groups()
        assert plan[0] == (1, 'P0', 0, 0) and len(plan) == 107
        assert plan[first_index][1] == 'P0'
        coverage = orthogonal19.Coverage(main)      # as the real entry: a fresh instance per run
        oracle = orthogonal19.Check(main, coverage)
        pin = hashlib.sha256(b'k11 synthetic binding').hexdigest()
        results = {}
        chain = hashlib.sha256()
        t_all = time.perf_counter()
        for index, key in enumerate(plan):
            if index < first_index:
                continue
            if key[1] == 'P0':
                base = {}
            t0 = time.perf_counter()
            # same call as the candidate loop; the stage stamp is passed for plan index 0 only
            z = series19.one(key, main, ordered, inputs, pin, base, oracle,
                             (lambda *a, **k: None) if index == 0 else None)
            results[key] = z
            value = scope['digest'](scope['canon'](z))
            chain.update(('%d %s %s\n' % (index, json.dumps(key), value)).encode())
            moves = {str(s): [v['windows'], v['moved'], v['effective']] for s, v in z['moves'].items()}
            extra = {}
            if key == orthogonal19.DIRECTED:
                extra['coverage'] = dict(finished=coverage.finished, detected=sorted(coverage.detected),
                                         missing=sorted(set(orthogonal19.FAULTS) - coverage.detected),
                                         branches=sorted(coverage.branches), faults=coverage.faults(),
                                         cv_both=coverage.cv_both())
            log(event='group', index=index, key=key, seconds=time.perf_counter() - t0, digest=value,
                passing=z['passing'], moves=moves,
                acted={'%d|%s' % k: v for k, v in z['choices'].items()}, **extra)
            if index == 0:
                log(event='result', passing=z['passing'], choices={'%d|%s' % k: v for k, v in z['choices'].items()},
                    cells={'%s|%s' % k: {m: [c.U, c.W0, c.g11, c.g10, c.g01, c.g00] for m, c in v.items()}
                           for k, v in z['cells'].items()},
                    windows={str(s): v['windows'] for s, v in z['moves'].items()},
                    note='synthetic values, no scientific meaning')
        log(event='groups_done', count=len(results), first=first_index, chain=chain.hexdigest(),
            seconds=time.perf_counter() - t_all,
            nonzero=sum(1 for k in results if k[1] != 'P0'), broken=sum(1 for k in results if k[3] == 1),
            moved_total=sum(v['moved'] for z in results.values() for v in z['moves'].values()),
            effective_total=sum(v['effective'] for z in results.values() for v in z['moves'].values()))
        if first_index == 0:
            # The diagnosis of the real loop: series19.report() with the comparator's own coverage proof.
            try:
                rep = series19.report(main, results, inputs, oracle)
                diag = rep['diagnostics']
                text = scope['digest'](scope['canon'](dict(diagnostics=diag, joint_support=rep['joint_support'],
                                                           amplitude=rep['amplitude'], coverage=rep['coverage'])))
                log(event='diagnosis', digest=text, joint_support=rep['joint_support'], coverage=rep['coverage'],
                    supports=len({k[0] for k in diag}),
                    issues={'%s|%s' % k: len(v['issues']) if hasattr(v['issues'], '__len__') else v['issues']
                            for k, v in diag.items()},
                    note='synthetic world; compares code paths, no scientific meaning')
            except BaseException as e:      # recorded as it is; the same exception text is compared across trees
                log(event='diagnosis_error', type=type(e).__name__, text=str(e)[:300])
    log(event='end', at=time.strftime('%Y-%m-%dT%H:%M:%S%z'), complete=True,
        loadavg=open('/proc/loadavg').read().split()[:3])


if __name__ == '__main__':
    main()
