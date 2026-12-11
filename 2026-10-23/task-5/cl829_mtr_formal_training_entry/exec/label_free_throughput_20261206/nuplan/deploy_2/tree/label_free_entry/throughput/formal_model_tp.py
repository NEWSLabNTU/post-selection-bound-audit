"""TP: build MTR exactly as the formal seed-06 training did and strictly load a designated checkpoint.

Route, configuration and model come from the a0002 run's own entry (train_entry.py and helpers, digests checked
against the formal config's entry_code_sha256): entry_config.resolve -> load_runtime (bound UniTraj route and
compiled ops, source digests checked by mtr_runtime.bind_route / check_route_modules) -> resolve_model_config
(upstream YAML + method YAML + overlay + fixed read settings + bound intention points) -> build_model (attention v2).
The checkpoint is taken from the run's RUN_LINEAGE.jsonl checkpoint_complete row for the requested epoch; its file
SHA-256 must equal the row, its cl89_meta must name that epoch and run, and state_dict loads with strict=True.
No CUDA call is made here; the caller initialises the GPU afterwards.
"""
import hashlib
import importlib
import json
import sys
import time
from pathlib import Path

REQUIRED_STATE_KEYS = ('state_dict', 'optimizer_states', 'lr_schedulers', 'epoch', 'global_step', 'cl89_rng', 'cl89_meta')


def sha256_file(path, chunk=1 << 22):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(chunk), b''):
            h.update(block)
    return h.hexdigest()


def lineage_rows(lineage_path):
    rows = []
    for line in Path(lineage_path).read_bytes().splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if row.get('kind') == 'checkpoint_complete':
            rows.append(row)
    return rows


def pick_checkpoint(lineage_path, epoch, require_epochs):
    rows = lineage_rows(lineage_path)
    epochs = [r['epoch'] for r in rows]
    if epochs != list(range(1, len(epochs) + 1)):
        raise ValueError('checkpoint_complete epochs are not 1..n in order: %r' % epochs)
    if require_epochs is not None and len(epochs) != require_epochs:
        raise ValueError('expected %d completed epochs, lineage has %d' % (require_epochs, len(epochs)))
    if epoch == 'latest':
        epoch = epochs[-1]
    if epoch not in epochs:
        raise ValueError('epoch %r has no checkpoint_complete row' % epoch)
    return rows[epoch - 1], len(epochs)


def build(entry_dir, config_path, config_sha, lineage_path, epoch, require_epochs, check_env=True, log=print):
    entry_dir = Path(entry_dir)
    raw = Path(config_path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != config_sha:
        raise ValueError('formal config SHA differs')
    doc = json.loads(raw)
    code = doc['fields']['entry_code_sha256']['value']
    for name, want in sorted(code.items()):
        got = sha256_file(entry_dir / name)
        if got != want:
            raise ValueError('entry file %s: %s != %s' % (name, got, want))
    if str(entry_dir) not in sys.path:
        sys.path.insert(0, str(entry_dir))
    entry = importlib.import_module('train_entry')
    options = doc.pop('mtr')  # train_entry.py:832 separates the mtr block before entry_config.resolve
    values = entry.entry_config.resolve(doc, 'train')
    values['mtr'] = options  # verify_model_config reads only options['anchors'] (bound path + SHA-256)
    required = dict(values['required_process_env'])
    if check_env:
        entry.entry_determinism.check_required_env(required)
    else:  # CPU dry check: everything except the GPU binding must equal the formal run's environment
        required.pop('CUDA_VISIBLE_DEVICES')
        entry.entry_determinism.check_required_env(required)
    row, n_complete = pick_checkpoint(lineage_path, epoch, require_epochs)
    ckpt = Path(row['checkpoint_path'])
    t_hash = time.perf_counter()
    got = sha256_file(ckpt)
    hash_s = time.perf_counter() - t_hash
    if got != row['checkpoint_sha256']:
        raise ValueError('checkpoint SHA %s differs from lineage %s' % (got, row['checkpoint_sha256']))
    rt = entry.load_runtime(values)
    cfg = entry.resolve_model_config(rt, values)
    model = rt.build_model(cfg)
    state = rt.torch.load(str(ckpt), map_location='cpu', weights_only=False)
    missing = [k for k in REQUIRED_STATE_KEYS if k not in state]
    if missing:
        raise ValueError('checkpoint container lacks %s' % missing)
    meta = state['cl89_meta']
    if meta.get('epoch_completed') != row['epoch'] or meta.get('run_id') != row.get('run_id'):
        raise ValueError('cl89_meta %r does not name lineage epoch %r run %r' % (
            {k: meta.get(k) for k in ('epoch_completed', 'run_id')}, row['epoch'], row.get('run_id')))
    result = model.load_state_dict(state['state_dict'], strict=True)
    n_tensors = len(state['state_dict'])
    n_params = int(sum(v.numel() for v in state['state_dict'].values()))
    container = {'keys': sorted(state.keys()), 'epoch_field': state.get('epoch'), 'global_step_field': state.get('global_step'),
                 'cl89_meta': {k: meta.get(k) for k in sorted(meta) if isinstance(meta.get(k), (str, int, float, bool, type(None)))},
                 'state_dict_tensors': n_tensors, 'state_dict_elements': n_params,
                 'strict_load': {'missing': list(result.missing_keys), 'unexpected': list(result.unexpected_keys)}}
    del state
    eval_cfg = rt.OmegaConf.to_container(cfg, resolve=True)
    cfg_bytes = (json.dumps(eval_cfg, sort_keys=True, separators=(',', ':'), ensure_ascii=False) + '\n').encode('utf-8')
    mtr_module = sys.modules['unitraj.models.mtr.MTR']
    anchors = values['mtr']['anchors']
    identity = {'checkpoint': str(ckpt), 'checkpoint_sha256': row['checkpoint_sha256'], 'checkpoint_epoch': row['epoch'],
                'checkpoint_global_step': row.get('global_step'), 'run_id': row.get('run_id'), 'lineage_completed_epochs': n_complete,
                'lineage_path': str(lineage_path), 'lineage_sha256': sha256_file(lineage_path),
                'checkpoint_hash_seconds': hash_s, 'container': container,
                'formal_config': str(config_path), 'formal_config_sha256': config_sha, 'run_identity': values['run_identity'],
                'config_sha256': hashlib.sha256(cfg_bytes).hexdigest(), 'eval_config_source': 'train_entry.resolve_model_config',
                'intention_points': anchors['path'], 'intention_points_sha256': anchors['sha256'],
                'float32_matmul_precision': values['float32_matmul_precision'], 'precision': values['precision'],
                'entry_dir': str(entry_dir), 'entry_code_sha256': code, 'route_loaded': rt.route_record['loaded'],
                'gpu_bus_id': values['gpu_bus_id'], 'required_process_env': values['required_process_env']}
    log('formal model built: epoch %s run %s tensors %d' % (row['epoch'], row.get('run_id'), n_tensors))
    return {'model': model, 'rt': rt, 'values': values, 'entry': entry, 'identity': identity,
            'eval_config_bytes': cfg_bytes, 'mtr_module': mtr_module}
