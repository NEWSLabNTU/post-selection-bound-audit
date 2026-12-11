"""Development driver: build the base cohort and run the production entry per seed (separate processes)."""
import argparse
import json
import os
import subprocess
import sys

import numpy as np


def bound_cfg(code):
    from womdr.common import sha256_file
    paths = {'cl131_scoring.py': os.path.join(code, 'cl131', 'scoring.py'),
             'statistics_core.py': os.path.join(code, 'frozen', 'statistics_core.py'),
             'cl172_analysis.py': os.path.join(code, 'frozen', 'cl172_analysis.py'),
             'cl172_sampler.py': os.path.join(code, 'frozen', 'cl172_sampler.py'),
             'cl155_posthoc.py': os.path.join(code, 'frozen', 'cl155_posthoc.py'),
             'ego_scorer.py': os.path.join(code, 'scorer', 'ego_scorer.py'),
             'reference_predictors.py': os.path.join(code, 'scorer', 'reference_predictors.py')}
    add = os.path.join(code, 'governing', 'WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md')
    return {'addendum': [add, sha256_file(add)], 'bound_code': {k: [p, sha256_file(p)] for k, p in paths.items()},
            'scorer_dir': os.path.join(code, 'scorer'), 'frozen_dir': os.path.join(code, 'frozen')}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', required=True)
    ap.add_argument('--code', required=True)
    ap.add_argument('--stages', default='')
    a = ap.parse_args()
    from standin.cohort import make_cohort, default_layout
    rng = np.random.Generator(np.random.PCG64(11))
    cfg = make_cohort(os.path.join(a.root, 'cohort'), default_layout(rng))
    cfg.update(bound_cfg(a.code))
    cfg['stages'] = [s for s in a.stages.split(',') if s]
    cpath = os.path.join(a.root, 'config_base.json')
    with open(cpath, 'x', encoding='utf-8') as f:
        json.dump(cfg, f, indent=1, ensure_ascii=False)
    run = os.path.join(a.root, 'run_base')
    out = {}
    for seed in (20261006, 20261007, 20261008):
        p = subprocess.run([sys.executable, '-B', '-m', 'womdr.entry', '--config', cpath, '--mode', 'standin',
                            '--root', run, 'seed', str(seed)], capture_output=True, text=True)
        out[seed] = {'rc': p.returncode, 'stdout': p.stdout[-400:], 'stderr': p.stderr[-1500:]}
        st = os.path.join(run, 'seed', str(seed), 'INPUT_STATUS.json')
        if os.path.exists(st):
            out[seed]['status'] = json.load(open(st, encoding='utf-8'))
        agg = os.path.join(run, 'seed', str(seed), 'SEED_AGGREGATES.json')
        if os.path.exists(agg):
            g = json.load(open(agg, encoding='utf-8'))
            out[seed]['census'] = g['census']
            out[seed]['counts'] = g['counts']
            out[seed]['gate_pass'] = g['gate']['pass']
    p = subprocess.run([sys.executable, '-B', '-m', 'womdr.entry', '--config', cpath, '--mode', 'standin',
                        '--root', run, 'joint'], capture_output=True, text=True)
    out['joint'] = {'rc': p.returncode, 'stdout': p.stdout[-400:], 'stderr': p.stderr[-3000:]}
    stop = os.path.join(run, 'run', 'STOP.json')
    if os.path.exists(stop):
        out['stop'] = json.load(open(stop, encoding='utf-8'))
    from womdr.provider import Boundary, select_provider
    from womdr.common import ReleaseRefused
    try:
        select_provider('real', cfg, os.path.join(a.root, 'refusal_run'))
        out['real_refusal'] = 'NOT REFUSED'
    except ReleaseRefused as e:
        out['real_refusal'] = {'refused': True, 'category': e.category, 'boundary': Boundary.snapshot()}
    print(json.dumps(out, indent=1, default=str))


if __name__ == '__main__':
    main()
