"""Digest-bound production model resolution for CL788. No model loads at import."""
import importlib
import importlib.metadata
import json
from pathlib import Path
import sys
from types import SimpleNamespace

from wfledger.adapter import load_wayformer_checkpoint
from wfledger.storage import canonical, digest, file_sha, json_verified


def bind_files(root, bindings):
    root = Path(root).resolve()
    for name, wanted in bindings.items():
        target = (root / name).resolve()
        if root not in target.parents or file_sha(target) != wanted:
            raise ValueError(f'bound dependency differs: {name}')


def extract_launch(raw, expected):
    if raw.get('schema') != 'cl94-run-config-v2':
        raise ValueError('unknown training configuration schema')
    values = {k: v['value'] for k, v in raw['fields'].items()}
    if any(values[k] != expected[k] for k in expected if k not in ('path', 'sha256')):
        raise ValueError('actual generation settings differ from the recorded launch')
    return values


def production_adapter(bindings, seed, device, final_record=None):
    seed = str(seed)
    observed = bindings['launch'][seed]
    values = extract_launch(json_verified(observed['path'], observed['sha256']), observed)
    if Path(sys.executable).resolve() != Path(values['interpreter_path']).resolve():
        raise ValueError('interpreter differs from the already bound evaluation environment')
    if seed in bindings['checkpoints']:
        checkpoint = bindings['checkpoints'][seed]
    else:
        if final_record is None:
            raise ValueError('final seed needs a separately pinned terminal and lineage readback')
        checkpoint = json_verified(final_record['path'], final_record['sha256'])
        simple = Path(checkpoint['path'])
        if (checkpoint.get('seed') != int(seed) or checkpoint.get('terminal_state') != 'finished'
                or checkpoint.get('completed_epochs') != 150
                or simple.parent != Path(f'/tmp3/thsxw_wf/train/formal-s{seed}-v1/checkpoints')
                or not simple.name.startswith('epoch=150-') or simple.suffix != '.ckpt'):
            raise ValueError('final checkpoint record is outside the bound run')
    if checkpoint.get('epoch') != 150:
        raise ValueError('fixed final epoch is required')
    bind_files(values['unitraj_root'], values['bound_source_sha256'])
    site = values['site_pth_bindings']['purelib']
    bind_files(site, values['bound_import_sha256'])
    bind_files(site, values['site_pth_bindings']['files'])
    observed_dists = {d.metadata['Name'].lower().replace('_', '-'): d
                      for d in importlib.metadata.distributions(path=[site])}
    for name, expected in bindings['distributions'].items():
        actual = observed_dists[name]
        if (actual.version != expected['version']
                or digest((actual.read_text('RECORD') or '').encode()) != expected['record_sha256']):
            raise ValueError(f'distribution metadata differs: {name}')
    entry_root = Path('/home/thsxw/wf_train/entry')
    bind_files(entry_root, values['entry_code_sha256'])
    if 'train_entry' in sys.modules or 'unitraj' in sys.modules:
        raise ValueError('model construction requires a fresh process')
    sys.path.insert(0, str(entry_root))
    train_entry = importlib.import_module('train_entry')
    from omegaconf import OmegaConf
    config = train_entry.resolve_model_config(SimpleNamespace(OmegaConf=OmegaConf), values)
    if (config.past_len, config.future_len, config.max_num_agents, config.num_modes) != (21, 60, 32, 6):
        raise ValueError('production Wayformer constructor shape disagrees')
    route, _, factory = train_entry.load_wayformer_route(values)
    config_sha = digest(canonical((observed['sha256'], OmegaConf.to_container(config, resolve=True))))
    sources = dict(route=route['loaded'], sources=values['bound_source_sha256'],
                   imports=values['bound_import_sha256'], packages=bindings['distributions'])
    adapter = load_wayformer_checkpoint(lambda: factory(config), checkpoint['path'], checkpoint['sha256'],
                                      config_sha256=config_sha, source_sha256=digest(canonical(sources)),
                                      device=device)
    return adapter, dict(seed=int(seed), launch_sha256=observed['sha256'],
                         checkpoint=checkpoint, source=sources)
