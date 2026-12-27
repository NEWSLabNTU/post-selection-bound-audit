"""Build the seed-06 MTR evaluation model on 118 (RTX 4090) for mig_cert_118.py (--build-module formal_model_118).

Same steps as formal_model_tp.build (r4, 25c3b171): entry files checked against the config's entry_code_sha256 ->
entry_config.resolve -> check_required_env -> load_runtime (the 118 UniTraj tree and sm_89 ops, digests bound in the
config) -> resolve_model_config -> build_model -> strict load.  Differences, all needed because the 142 paths do not
exist on 118:
- the config is the 118 one (the CL823 smoke config with mtr.anchors replaced by the 06 anchor file, c1d3ca46);
- the weights are given directly (the NAS replica of the 06 epoch-40 checkpoint) with the expected file SHA-256,
  epoch and run id; its cl89_meta must name them (formal_model_tp reads the same facts from RUN_LINEAGE.jsonl);
- the resolved model config must equal a1's EVAL_CONFIG.json except for values that are file paths and the five
  training-data keys in DATA_KEYS (diagnosis records/diag_cfg_118_01_out.txt: what the model reads does not differ).
--lineage names a JSON file: {"weights": path, "weights_sha256": sha, "epoch": 40, "run_id": id, "a1_eval_config": path}.
"""
import hashlib
import json
import sys
import time
from pathlib import Path

from formal_model_tp import REQUIRED_STATE_KEYS, sha256_file


DATA_KEYS = ('/exp_name', '/load_num_workers', '/max_data_num', '/starting_frame', '/train_data_path')


def path_free_diff(a, b, where=''):
    """Differences between two resolved configs, skipping pairs where both values are strings that look like paths."""
    if isinstance(a, dict) and isinstance(b, dict):
        out = []
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                out.append((where + '/' + k, a.get(k, '<absent>'), b.get(k, '<absent>')))
            else:
                out += path_free_diff(a[k], b[k], where + '/' + k)
        return out
    if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        return [d for i, (x, y) in enumerate(zip(a, b)) for d in path_free_diff(x, y, where + '[%d]' % i)]
    if a == b:
        return []
    if isinstance(a, str) and isinstance(b, str) and '/' in a and '/' in b:
        return []
    return [(where, a, b)]


def build(entry_dir, config_path, config_sha, lineage_path, epoch, require_epochs, check_env=True, log=print):
    entry_dir = Path(entry_dir)
    raw = Path(config_path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != config_sha:
        raise ValueError('118 evaluation config SHA differs')
    doc = json.loads(raw)
    code = doc['fields']['entry_code_sha256']['value']
    for name, want in sorted(code.items()):
        got = sha256_file(entry_dir / name)
        if got != want:
            raise ValueError('entry file %s: %s != %s' % (name, got, want))
    if str(entry_dir) not in sys.path:
        sys.path.insert(0, str(entry_dir))
    import importlib
    entry = importlib.import_module('train_entry')
    options = doc.pop('mtr')
    values = entry.entry_config.resolve(doc, 'train')
    values['mtr'] = options
    entry.entry_determinism.check_required_env(dict(values['required_process_env']))  # GPU1's UUID is part of it here
    spec = json.loads(Path(lineage_path).read_bytes())
    if spec['epoch'] != epoch or require_epochs != 40:
        raise ValueError('weights spec names epoch %r, asked for %r' % (spec['epoch'], epoch))
    ckpt = Path(spec['weights'])
    t = time.perf_counter()
    got = sha256_file(ckpt)
    hash_s = time.perf_counter() - t
    if got != spec['weights_sha256']:
        raise ValueError('weights SHA %s differs from %s' % (got, spec['weights_sha256']))
    rt = entry.load_runtime(values)
    cfg = entry.resolve_model_config(rt, values)
    model = rt.build_model(cfg)
    state = rt.torch.load(str(ckpt), map_location='cpu', weights_only=False)
    missing = [k for k in REQUIRED_STATE_KEYS if k not in state]
    if missing:
        raise ValueError('checkpoint container lacks %s' % missing)
    meta = state['cl89_meta']
    if meta.get('epoch_completed') != epoch or meta.get('run_id') != spec['run_id']:
        raise ValueError('cl89_meta %r does not name epoch %r run %r' % (
            {k: meta.get(k) for k in ('epoch_completed', 'run_id')}, epoch, spec['run_id']))
    result = model.load_state_dict(state['state_dict'], strict=True)
    n_tensors = len(state['state_dict'])
    del state
    eval_cfg = rt.OmegaConf.to_container(cfg, resolve=True)
    cfg_bytes = (json.dumps(eval_cfg, sort_keys=True, separators=(',', ':'), ensure_ascii=False) + '\n').encode('utf-8')
    a1 = json.loads(Path(spec['a1_eval_config']).read_bytes())
    diff = path_free_diff(a1, eval_cfg)
    other = [d[0] for d in diff if d[0] not in DATA_KEYS]
    if other:
        raise ValueError('model config differs from a1 (142) at %r' % other)
    anchors = values['mtr']['anchors']
    identity = {'checkpoint': str(ckpt), 'checkpoint_sha256': spec['weights_sha256'], 'checkpoint_epoch': epoch,
                'checkpoint_global_step': meta.get('global_step'), 'run_id': spec['run_id'], 'lineage_completed_epochs': 40,
                'weights_spec': str(lineage_path), 'weights_spec_sha256': sha256_file(lineage_path), 'checkpoint_hash_seconds': hash_s,
                'container': {'state_dict_tensors': n_tensors, 'strict_load': {'missing': list(result.missing_keys), 'unexpected': list(result.unexpected_keys)}},
                'formal_config': str(config_path), 'formal_config_sha256': config_sha, 'run_identity': values['run_identity'],
                'config_sha256': hashlib.sha256(cfg_bytes).hexdigest(), 'eval_config_source': 'train_entry.resolve_model_config (118 config)',
                'model_config_equal_to_a1_except': ['paths'] + [d[0] for d in diff], 'a1_eval_config_sha256': sha256_file(spec['a1_eval_config']),
                'intention_points': anchors['path'], 'intention_points_sha256': anchors['sha256'],
                'float32_matmul_precision': values['float32_matmul_precision'], 'precision': values['precision'],
                'entry_dir': str(entry_dir), 'entry_code_sha256': code, 'route_loaded': rt.route_record['loaded'],
                'gpu_bus_id': values['gpu_bus_id'], 'required_process_env': values['required_process_env']}
    if sha256_file(anchors['path']) != anchors['sha256']:
        raise ValueError('anchor file SHA differs from the config')
    log('118 model built: epoch %s run %s tensors %d' % (epoch, spec['run_id'], n_tensors))
    return {'model': model, 'rt': rt, 'values': values, 'entry': entry, 'identity': identity,
            'eval_config_bytes': cfg_bytes, 'mtr_module': sys.modules['unitraj.models.mtr.MTR']}
