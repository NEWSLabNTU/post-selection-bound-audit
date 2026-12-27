# CL1014 phase A diagnostic, 241: native preprocess -> process on training scene d4bb633f88acba2e, once with the
# future cleared (as the builder) and once uncleared (as the training writer), with the traceback. Writes nothing
# outside the r2 runtime folders; prints only.
set -u
export LC_ALL=C
RH=/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal
CODE=$RH/code_r2
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
export TMPDIR=$RH/runtime/tmp MPLCONFIGDIR=$RH/runtime/mpl XDG_CACHE_HOME=$RH/runtime/cache
cd $RH/runtime/tmp && nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -s - <<'PY' 2>&1 | grep -v "UserWarning\|warn(\|font_manager"
import copy, json, sys, traceback
from pathlib import Path
CODE = Path('/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal/code_r2')
sys.path.insert(0, str(CODE))
import build_eval_wf_r2 as b
base, WD, read_scenario = b.import_dataset(CODE / 'unitraj_copy')
from omegaconf import OmegaConf
cfg = json.loads((CODE / 'builder_config.json').read_text())
key = 'd4bb633f88acba2e'
p = Path('/mnt/evo/thsxw/womd_train/converted_v2/00008/sd_waymo_v1.1_%s.pkl' % key)
for label, ego, clear in (('cleared_ego', True, True), ('uncleared_ego', True, False), ('uncleared_train_branch', False, False)):
    c = dict(cfg); c['only_train_on_ego'] = ego
    ds = WD.__new__(WD); ds.config = OmegaConf.create(c); ds.is_validation = True; ds.starting_frame = 0
    scene = read_scenario(str(p.parent), {p.name: ''}, p.name)
    if clear:
        b.clear_future(scene); b.assert_cleared(scene, key)
    md = scene['metadata']
    print('==', label, 'sdc_id', md.get('sdc_id'), 'tracks', len(scene['tracks']), 'map_features', len(scene['map_features']),
          'dynamic_map_states', len(scene['dynamic_map_states']), 'tracks_to_predict', len(md.get('tracks_to_predict', {})))
    try:
        out = ds.process(ds.preprocess(scene))
        print(label, 'OK outputs', None if out is None else len(out))
    except Exception:
        print(label, 'RAISED'); traceback.print_exc(file=sys.stdout, limit=-4)
PY
