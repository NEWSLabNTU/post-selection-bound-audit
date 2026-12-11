"""TP CPU dry check on 142 before 06 ends (no GPU visible): the deployed input loads and validates through C04's
load_input; the action menu and one batch of each noise construction build; the formal route builds MTR and the
latest completed seed-06 checkpoint loads with strict=True through formal_model_tp.build (same code the run uses,
with the epoch fixed to 40 there).  Writes DRY.json and EVAL_CONFIG_DRY.json into the given new directory."""
import json
import sys
import time
from pathlib import Path

import numpy as np

import entry_tp as E
import formal_model_tp
import noise_tp


def main(out, plan_path, entry_dir, config, config_sha, lineage):
    t0 = time.perf_counter()
    out = Path(out)
    out.mkdir(parents=False, exist_ok=False)
    res = {'utc_start': E.utc()}
    inp = Path(__file__).resolve().parents[2] / 'input' / 'INPUT.json'
    manifest, windows = E.load_input(str(inp), E.sha256_file(str(inp)))
    meta, arrays, digest = windows[0]
    acts = E.editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
    nv, nc = E.editor.n_valid(meta['slot_ids']), len(meta['cand_ids'])
    s0 = {f: arrays['s0_' + f] for f in E.AGENT_FIELDS}
    slots, draws, ang1 = noise_tp.n1_tries(nv, nc, 20261006, meta['window_id'])
    b1 = noise_tp.build_n1(s0, slots, ang1, 0.1, 0, 128)
    noise_tp.check_noise_batch(s0, b1, 'N1', slots, 0)
    tries, angb = noise_tp.n1b_tries(nv, nc, 20261006, meta['window_id'])
    bb = noise_tp.build_n1b(s0, angb, 0.1, 0, 128, nv)
    noise_tp.check_noise_batch(s0, bb, 'N1b')
    pert, _ = noise_tp.perturb_window(arrays, nv, 0.1, 20261006, meta['window_id'])
    E.validate_window(meta, pert)
    moved = float(np.max(np.abs(b1['obj_trajs'][0, int(slots[0]), :, :2] - s0['obj_trajs'][int(slots[0]), :, :2])))
    res['input'] = {'manifest_sha256': E.sha256_file(str(inp)), 'shard_sha256': digest, 'window_id': meta['window_id'],
                    'n_valid': nv, 'candidates': nc, 'actions': len(acts),
                    'formal_batches': -(-len(acts) // 128), 'formal_tail': len(acts) % 128,
                    'n1_tries': int(len(slots)), 'n1b_tries': int(len(tries)), 'n1_first_try_max_xy_shift_m': moved,
                    'n2_perturbed_window_validates': True}
    plan_raw = Path(plan_path).read_bytes()
    res['plan'] = {'path': str(plan_path), 'sha256': E.sha256_file(str(plan_path)), 'segments': json.loads(plan_raw)['segments']}
    t1 = time.perf_counter()
    built = formal_model_tp.build(entry_dir, config, config_sha, lineage, 'latest', None, check_env=False,
                                  log=lambda s: print(s, flush=True))
    t2 = time.perf_counter()
    import torch
    res['cuda_available'] = bool(torch.cuda.is_available())
    res['torch'] = torch.__version__
    res['model'] = built['identity']
    res['model_class'] = type(built['model']).__mro__[1].__module__ + '.' + type(built['model']).__mro__[1].__name__
    (out / 'EVAL_CONFIG_DRY.json').write_bytes(built['eval_config_bytes'])
    res['seconds'] = {'input_and_noise_build': t1 - t0, 'formal_build_and_load': t2 - t1, 'total': time.perf_counter() - t0}
    res['utc_end'] = E.utc()
    E.atomic_write_json(str(out / 'DRY.json'), res)
    print('DRY ' + json.dumps({k: res[k] for k in ('input', 'cuda_available', 'torch', 'seconds')}), flush=True)
    print('DRY_MODEL ' + json.dumps({k: res['model'][k] for k in ('checkpoint', 'checkpoint_sha256', 'checkpoint_epoch',
                                                                     'run_id', 'lineage_completed_epochs', 'container',
                                                                     'config_sha256', 'float32_matmul_precision',
                                                                     'intention_points_sha256')}), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:7]))
