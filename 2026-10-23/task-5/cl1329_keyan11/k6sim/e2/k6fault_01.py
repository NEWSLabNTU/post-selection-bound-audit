"""Research 11, CL1329. Synthetic only. Does the separate W4/W2 refit of a DenseTNT K6 code tree
notice a distance error that sits on one side only?

One zero-dose group (plan index 0) of the 300-window probe world goes through the candidate
entry series19.one(), exactly as in k6groups_03.py. Just before that call one fault is planted:

  none   nothing planted (reference; the digest must equal the earlier sweeps)
  main   cl240_core.ade_mm, the distance routine of the main scoring path (gains), returns the
         menu distance of the first 29 frames only whenever it answers a stacked menu
         (two-dimensional result). Single-truth calls are left alone.
  refit  k6r3.refit19._menu_cost, the distance of the separate refit, returns the same wrong
         29-frame value. The main path is left alone.

The fault is a function of the two input arrays only, so a caller that reuses the faulty
routine gets the same wrong number wherever the menu sits in the array.
The outcome line says whether the candidate's own checks raised (detected) or the group ended
with a result (not detected), and then the digest of that result.

No study file, table, label, ledger or checkpoint is opened. One process, CPU only.
Usage: python3 -I -B k6fault_01.py <tree> <out.jsonl> <N> <NE> <SUML> <SUMN> <none|main|refit>
"""
import hashlib, importlib.util, json, sys, time, traceback
from contextlib import ExitStack
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('k6synth_01', HERE / 'k6synth_01.py')
K = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K)          # sets the thread variables to 1 and CUDA_VISIBLE_DEVICES to empty
import numpy as np


def short29(a, b):
    """The planted wrong distance: frame 30 is left out of the sum (still divided by 30)."""
    return 1000.0 * np.linalg.norm(a - b, axis=-1)[..., :29].sum(axis=-1) / 30


def main():
    tree = Path(sys.argv[1]).resolve()
    out = Path(sys.argv[2])
    N, NE, SUML, SUMN = (int(v) for v in sys.argv[3:7])
    mode = sys.argv[7]
    assert mode in ('none', 'main', 'refit')
    stream = out.open('x')

    def log(**data):
        line = json.dumps(K.plain(data), sort_keys=True)
        print(line, flush=True)
        print(line, file=stream, flush=True)
    sys.path[:0] = [str(tree), str(tree / 'cl436_womd_reader_implementation/k31_cl1027/cl1257_main')]
    import main_candidate_CL1318 as main
    from k6r3 import series19, targets19, orthogonal19, refit19
    r, common = main.r, main.common
    log(event='start', at=time.strftime('%Y-%m-%dT%H:%M:%S%z'), tree=str(tree), mode=mode, numpy=np.__version__,
        python=sys.version.split()[0], driver=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        refit19=hashlib.sha256(Path(refit19.__file__).read_bytes()).hexdigest(),
        refit_reuses_core='sys.modules' in Path(refit19.__file__).read_text(),
        N=N, NE=NE, SUML=SUML, SUMN=SUMN, loadavg=open('/proc/loadavg').read().split()[:3])
    rng = np.random.default_rng(1329)
    ordered, params = K.build_world(N, NE, SUML, SUMN, common, rng)
    seeds = tuple(main.SEEDS)
    scope = {}
    exec((tree / 'runtime24.py').read_text().split('class Execution:')[0], scope)
    calls = dict(main=0, refit=0, cores=0)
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
        key = plan[0]
        assert key == (1, 'P0', 0, 0)
        oracle = orthogonal19.Check(main, orthogonal19.Coverage(main))
        pin = hashlib.sha256(b'k11 synthetic binding').hexdigest()

        # ---- the fault goes in here, after the inputs are built and before the group is run
        if mode == 'main':
            cores = [m for m in list(sys.modules.values())
                     if getattr(m, '__file__', None) and Path(m.__file__).name == 'cl240_core.py']
            assert cores
            calls['cores'] = len(cores)
            for mod in cores:
                def faulty(Y, y, _f=mod.ade_mm):
                    good = _f(Y, y)
                    if isinstance(good, np.ndarray) and good.ndim == 2:
                        calls['main'] += 1
                        bad = short29(Y, y)
                        assert bad.shape == good.shape
                        return bad
                    return good
                mod.ade_mm = faulty
        elif mode == 'refit':
            def faulty(take, target, cost, _f=refit19._menu_cost):
                good = _f(take, target, cost)
                calls['refit'] += 1
                bad = short29(take[None], target[:, None])
                assert bad.shape == good.shape
                return bad
            refit19._menu_cost = faulty

        t0 = time.perf_counter()
        try:
            z = series19.one(key, main, ordered, inputs, pin, {}, oracle, lambda *a, **k: None)
        except Exception as e:
            frames = [(Path(f.filename).name, f.lineno, f.name) for f in traceback.extract_tb(e.__traceback__)]
            log(event='outcome', mode=mode, detected=True, type=type(e).__name__, text=str(e)[:300],
                frames=frames[-6:], calls=calls, seconds=time.perf_counter() - t0)
        else:
            value = scope['digest'](scope['canon'](z))
            log(event='outcome', mode=mode, detected=False, digest=value, passing=z['passing'],
                acted={'%d|%s' % k: v for k, v in z['choices'].items()}, calls=calls,
                seconds=time.perf_counter() - t0)
    log(event='end', at=time.strftime('%Y-%m-%dT%H:%M:%S%z'), complete=True,
        loadavg=open('/proc/loadavg').read().split()[:3])


if __name__ == '__main__':
    main()
