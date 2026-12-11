"""CL1001: synthetic rehearsal of placebo_real.py / fde_explore.py on 241 before any real read. EXPLORATORY tooling.
The harness repoints dev_access_cl1001 at a rehearsal synthetic.h5 (REAL_H5 / REAL_SHA patched in memory), then runs the
script unchanged with runpy. The log goes to the test copy the config names. It refuses the real development H5.
Optionally compares the placebo SUMMARY with the P8 rehearsal SUMMARY of the same targets.
usage: python -Bu test_dev_scripts_synth.py SYNTH_H5 SYNTH_SHA SCRIPT CONFIG CONFIG_SHA [REFERENCE_SUMMARY]"""
import json
import runpy
import sys
from pathlib import Path

synth, synth_sha, script, cfg, cfg_sha = sys.argv[1:6]
reference = sys.argv[6] if len(sys.argv) > 6 else None
REAL_ROOT = '/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5'
if synth.startswith(REAL_ROOT) or Path(synth).resolve().as_posix().startswith(REAL_ROOT) or Path(synth).name != 'synthetic.h5':
    print('STOP harness refuses anything but a rehearsal synthetic.h5')
    raise SystemExit(2)
sys.path.insert(0, str(Path(script).resolve().parent))
import dev_access_cl1001 as DA  # noqa: E402
if synth_sha == DA.REAL_SHA:
    print('STOP harness refuses the real H5 digest')
    raise SystemExit(2)
DA.REAL_H5, DA.REAL_SHA = Path(synth), synth_sha
print('HARNESS synthetic H5', DA.REAL_H5, DA.REAL_SHA, flush=True)
sys.argv = [script, cfg, cfg_sha]
runpy.run_path(script, run_name='__main__')
if reference:
    C = json.loads(Path(cfg).read_bytes())
    mine = json.loads((Path(C['out_dir']) / 'SUMMARY.json').read_bytes())
    ref = json.loads(Path(reference).read_bytes())
    keys = ['swap', 'deletion', 'windows_total', 'windows_scorable', 'windows_na', 'empty_pool', 'ratio_windows',
            'pool_size_quantiles', 'tiers', 'speed_nan', 'top1_stored_differs_from_argmax', 'donor_scale_max_rel_dev',
            'identity_max_abs_D', 'anchor_largest_relative']
    diff = [k for k in keys if mine.get(k) != ref.get(k)]
    print('COMPARE_WITH_P8', 'EQUAL' if not diff else 'DIFF ' + ','.join(diff), flush=True)
print('HARNESS_DONE', flush=True)
