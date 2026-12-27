"""Research 11, CL1329. Equivalence evidence for a DenseTNT K6 code tree, synthetic only.

Runs ALL groups of the registered plan (zero dose, nonzero plants P1 and P2, break groups b=1,
the j=0 rows) through the candidate entry k6r3.series19.one() on a small synthetic world and
writes, per group, the digest of the canonical form of its result (the same canon/digest
arithmetic that runtime24 uses for the restricted group receipt). Two trees are equivalent on
this world when every group digest is equal. Then the diagnosis of series19.report() is
computed with a STUB coverage proof (three True flags, not evidence) and its digest is logged,
so the anchor and audit code runs on the nonzero results as well.

World, seeds and inputs are built exactly as in k6synth_01.py (imported from the same folder).
No study file, table, label, ledger or checkpoint is opened. One process, CPU only.

Usage: python3 -I -B k6groups_02.py <tree> <out.jsonl> <N> <NE> <SUML> <SUMN> [number of groups]

02 adds to 01, per group: the number of entries and bytes of the bootstrap count cache of
timing trees D and E (womdr.draws._COUNTS, absent in trees A and B) and the process peak RSS,
and an optional limit on the number of groups (the diagnosis is skipped when the limit is used).
Group digests are computed exactly as in 01.
"""
import hashlib, importlib.util, json, resource, sys, time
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
    LIMIT = int(sys.argv[7]) if len(sys.argv) > 7 else 107
    stream = out.open('x')

    def log(**data):
        line = json.dumps(K.plain(data), sort_keys=True)
        print(line, file=stream, flush=True)
    sys.path[:0] = [str(tree), str(tree / 'cl436_womd_reader_implementation/k31_cl1027/cl1257_main')]
    import main_candidate_CL1318 as main
    from k6r3 import series19, targets19, orthogonal19
    from k6r3.k6_method18 import DOSE, SCALE
    r, common = main.r, main.common
    log(event='start', at=time.strftime('%Y-%m-%dT%H:%M:%S%z'), tree=str(tree), numpy=np.__version__,
        driver=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        world_driver=hashlib.sha256((HERE / 'k6synth_01.py').read_bytes()).hexdigest(),
        N=N, NE=NE, SUML=SUML, SUMN=SUMN, loadavg=open('/proc/loadavg').read().split()[:3])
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
        oracle = orthogonal19.Check(main, None)
        pin = hashlib.sha256(b'k11 synthetic binding').hexdigest()
        results = {}
        chain = hashlib.sha256()
        t_all = time.perf_counter()
        counts = getattr(main.draws, '_COUNTS', None)
        for index, key in enumerate(plan[:LIMIT]):
            if key[1] == 'P0':
                base = {}
            t0 = time.perf_counter()
            # same call as the candidate loop; the stage stamp is passed for the first group only
            z = series19.one(key, main, ordered, inputs, pin, base, oracle,
                             (lambda *a, **k: None) if index == 0 else None)
            results[key] = z
            value = scope['digest'](scope['canon'](z))
            chain.update(('%d %s %s\n' % (index, json.dumps(key), value)).encode())
            moves = {str(s): [v['windows'], v['moved'], v['effective']] for s, v in z['moves'].items()}
            log(event='group', index=index, key=key, seconds=time.perf_counter() - t0, digest=value,
                passing=z['passing'], moves=moves,
                count_cache=None if counts is None else dict(
                    entries=len(counts), keys_n=sorted({k[0] for k in counts}),
                    bytes=sum(a.nbytes + b.nbytes for a, b in counts.values())),
                ru_maxrss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024,
                acted={'%d|%s' % k: v for k, v in z['choices'].items()})
            if index == 0:
                log(event='result', passing=z['passing'], choices={'%d|%s' % k: v for k, v in z['choices'].items()},
                    cells={'%s|%s' % k: {m: [c.U, c.W0, c.g11, c.g10, c.g01, c.g00] for m, c in v.items()}
                           for k, v in z['cells'].items()},
                    windows={str(s): v['windows'] for s, v in z['moves'].items()},
                    note='synthetic values, no scientific meaning')
        log(event='groups_done', count=len(results), chain=chain.hexdigest(), seconds=time.perf_counter() - t_all,
            nonzero=sum(1 for k in results if k[1] != 'P0'), broken=sum(1 for k in results if k[3] == 1),
            moved_total=sum(v['moved'] for z in results.values() for v in z['moves'].values()),
            effective_total=sum(v['effective'] for z in results.values() for v in z['moves'].values()))
        # Diagnosis as in series19.report(), with a stub proof in place of oracle.coverage().
        try:
            if LIMIT < 107:
                raise RuntimeError('diagnosis skipped, group limit %d' % LIMIT)
            assert list(results) == series19.groups()
            cohorts = {z['passing'] for z in results.values()}
            joint = len(cohorts) == 1 and len(next(iter(cohorts))) >= 2
            supports = [(s,) for s in seeds] + (list(cohorts) if joint else [])
            desc = {s: db.desc for s, (db, _) in inputs.items()}
            proof = dict(oracle_agrees=True, cv_both=True, faults_covered=True)
            diag = {}
            for subset in supports:
                length = sum(desc[s]['mean'] for s in subset) / len(subset)
                amps = {'P1': [x * 31 / 60 for x in DOSE], 'P2': [x * length for x in SCALE]}
                for v in main.VIEWS:
                    diag[subset, v] = series19.diagnose(results, subset, v, amps, proof)
            text = scope['digest'](scope['canon'](dict(diagnostics=diag, joint_support=joint, amplitude=desc)))
            log(event='diagnosis', digest=text, joint_support=joint, cohorts=sorted(cohorts), supports=len(supports),
                issues={'%s|%s' % k: len(v['issues']) if hasattr(v['issues'], '__len__') else v['issues']
                        for k, v in diag.items()},
                note='stub coverage proof (three True flags); compares code paths only, no scientific meaning')
        except BaseException as e:      # recorded as it is; the same exception text is compared across trees
            log(event='diagnosis_error', type=type(e).__name__, text=str(e)[:300])
    log(event='end', at=time.strftime('%Y-%m-%dT%H:%M:%S%z'), complete=True,
        loadavg=open('/proc/loadavg').read().split()[:3])


if __name__ == '__main__':
    main()
