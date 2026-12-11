"""Local debugging harness (not evidence): synthetic data -> frozen port path (workers=1) vs CL307 reference (workers=1).

  python local_check.py WORKDIR
"""
import __future__
import importlib.abc
import importlib.util
import json
import os
import sys
from types import SimpleNamespace

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.realpath(os.path.join(HERE, '..', 'code'))
T5 = os.path.realpath(os.path.join(HERE, '..', '..', '..'))
PORT = os.environ.get('CL307_PORT', os.path.join(os.environ.get('TEMP', '/tmp'), 'cl307_port_v3'))
EXTRA = [os.path.join(T5, 'cl131_post_seed2_tools', 'tools'), os.path.join(T5, 'cl224_policy_label_variants', 'v1_2', 'code')]


class _Loader(importlib.abc.SourceLoader):
    def __init__(self, path):
        self.path = path

    def get_filename(self, fullname):
        return self.path

    def get_data(self, path):
        with open(path, 'rb') as f:
            return f.read()

    def source_to_code(self, data, path, *, _optimize=-1):
        return compile(data, path, 'exec', flags=__future__.annotations.compiler_flag, dont_inherit=True)


class _Finder(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path, target=None):
        if '.' in name:
            return None
        p = os.path.join(PORT, name + '.py')
        if os.path.isfile(p):
            return importlib.util.spec_from_file_location(name, p, loader=_Loader(p))
        return None


def setup():
    sys.meta_path.insert(0, _Finder())
    for p in EXTRA + [CODE]:
        sys.path.insert(0, p)


def ref_cfg(root, man, workers=1):
    return {'cache_root': os.path.join(root, 'cache'), 'cache_index_sha256': man['cache_index_sha256'],
            'tools_sha256': man['tools_sha256'], 'workers': workers, 'chunk': 64, 'seed_order': [20261006, 20261007],
            'seeds': {s: dict(v, ledger_root=os.path.join(root, 'phase_b_r3', 'ledger_%s' % s)) for s, v in man['seeds'].items()}}


def port_run(root, man, seed):
    from pathlib import Path
    import adapters as AD
    import stand_in as SI
    import cl298_c as D
    import cl298_core as X8
    import cl243_core as P
    import cl259_core as K9
    AD.WOMD_ROOT = Path(root)
    AD.WOMD_CACHE_SHA = man['cache_index_sha256']
    AD.WOMD_INDEX = {int(s): v['index_sha256'] for s, v in man['seeds'].items()}
    AD.WOMD_N = man['n']
    cfg = {'womd_feature_dir': os.path.join(root, 'cl279_port'), 'workers': 1, 'chunk': 64, 'womd_seeds': [20261006, 20261007]}
    cache = AD.WomdCache()
    truth = SI.stand_in_truth(cache, set(cache.ids))
    dev, common, ctx, pos, offsets = AD.select_womd_history(AD.Path(cfg['womd_feature_dir']), cache, set(truth))
    donor = K9.first_donor(P.stratum_p3(dev.v0), dev.day, dev.v0, list(dev.window_id), dev.repl)
    X, Y0, E, s0_ade, acts, n_act = D.load_seed(SI, AD, cfg, cache, dev, pos, offsets, common, ctx, seed, truth)
    external = SI.synthetic_table(dev.v0, E)
    from cl162 import core as PC
    dbg = {}
    res = X8.score_ext(dev, X, Y0, E, acts, donor, PC, SI.scenario_agg, lambda a: ~np.isin(dev.fold, [a]), strict_tables=True,
                       external=external, n6_1se_units=X8.scenario_units, workers=1, chunk=64, log=lambda m: None, _debug=dbg)
    return SimpleNamespace(cache=cache, truth=truth, dev=dev, pos=pos, offsets=offsets, donor=donor, X=X, Y0=Y0, E=E,
                           s0_ade=s0_ade, acts=acts, res=res, dbg=dbg)


def bits(a, b):
    a, b = np.asarray(a), np.asarray(b)
    if a.shape != b.shape or a.dtype != b.dtype:
        return 'shape/dtype %s %s vs %s %s' % (a.shape, a.dtype, b.shape, b.dtype)
    if a.dtype.kind == 'f':
        same = (a.view(np.uint64 if a.dtype.itemsize == 8 else np.uint32) == b.view(np.uint64 if b.dtype.itemsize == 8 else np.uint32))
    else:
        same = a == b
    bad = np.flatnonzero(~same.reshape(-1))
    return 'OK' if len(bad) == 0 else 'DIFF %d first flat %d' % (len(bad), int(bad[0]))


def main(work):
    setup()
    import cl307_synth as SY
    import cl307_ref as REF
    root = os.path.join(work, 'synth')
    if not os.path.exists(root):
        man = SY.generate(root, int(os.environ.get('CL307_N', '150')))
        man = SY.make_csvs(root, man, PORT, EXTRA)
        with open(os.path.join(root, 'SYNTH_MANIFEST.json'), 'w', encoding='utf-8') as f:
            json.dump(man, f, indent=1, sort_keys=True)
    with open(os.path.join(root, 'SYNTH_MANIFEST.json'), encoding='utf-8') as f:
        man = json.load(f)
    R = REF.Ref(ref_cfg(root, man)).census().donors_and_sample()
    report = {}
    for seed in (20261006, 20261007):
        p = port_run(root, man, seed)
        r = R.seed(seed)
        dev = p.dev
        out = {}
        out['ids'] = list(dev.window_id) == R.dev['ids']
        out['fold'] = bits(dev.fold.astype(np.int64), R.dev['fold'])
        out['v0'] = bits(dev.v0, R.dev['v0'])
        out['donor'] = bits(p.donor, R.donor)
        out['offsets'] = bits(p.offsets.astype(np.int64), R.pop['offsets'])
        out['truth'] = bits(np.stack([p.truth[w] for w in dev.window_id]), r['y'])
        out['Y0'] = bits(p.Y0, r['Y0'])
        out['E'] = bits(p.E, r['E'])
        out['S0_ADE'] = bits(p.s0_ade, r['S0_ADE'])
        out['X'] = bits(np.nan_to_num(p.X, nan=-9e9), np.nan_to_num(r['X'], nan=-9e9))
        out['Gc'] = bits(p.res.baseline, r['Gc'])
        out['ext'] = bits(p.res.external, r['ext_gain'])
        out['Rout'] = bits(p.dbg['Rout'], r['Rout'])
        out['BASEB'] = {('%g|%d' % (al, a)): bits(p.dbg['BASEB'][al][a], r['BASEB'][al][a]) for al in REF.ALPHAS for a in range(5)}
        for arm, key in (('N6|F0', 'N6'), ('N6-1se', 'N6-1se'), ('M1', 'M1'), ('M2', 'M2'), ('S|F0', 'S'), ('Sdonor|F0', 'donor')):
            src = r['S'][key] if key in ('S', 'donor') else r[key]
            out[arm] = {'inc': bits(p.res.increments[arm], src['inc']), 'act': bits(p.res.acted[arm], src['act']),
                        'tot': bits(p.res.totals[arm], src['tot'])}
        out['S_choice'] = [(x['chosen'] == {k: v for k, v in y['chosen'].items()}) for x, y in
                           zip([{'chosen': {k: v for k, v in c['chosen'].items() if k != 'T'}} for c in p.res.per_fold['S|F0']],
                               [{'chosen': {k: (('dir' if v == float('inf') else v) if k == 'lam' else v) for k, v in c['chosen'].items()}}
                                for c in r['S']['S']['per_fold']])]
        out['N6_choice'] = [{k: v for k, v in a['chosen'].items() if k != 'T'} == b['chosen'] for a, b in
                            zip(p.res.per_fold['N6|F0'], r['N6']['per_fold'])]
        F = p.dbg['fields']('N4', 0, 10.0)['u']
        out['N4_probe'] = bits(F, r['N4_probe'])
        report[seed] = out
    print(json.dumps(report, indent=1, default=str))


if __name__ == '__main__':
    main(sys.argv[1])
