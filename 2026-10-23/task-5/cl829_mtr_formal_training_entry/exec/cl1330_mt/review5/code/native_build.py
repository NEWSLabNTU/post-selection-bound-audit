"""Unmodified import and model routines extracted from the original 241 source."""
import importlib,sys,hashlib
from pathlib import Path
import numpy as np
import torch
class Refused(ValueError): pass
def sha256_file(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def import_entry_package(entry_dir, values):
    entry_dir = Path(entry_dir)
    observed = {}
    for name, digest in sorted(values['entry_code_sha256'].items()):
        got = sha256_file(str(entry_dir / name))
        if got != digest:
            raise Refused('training entry module %s differs from the run config binding' % name)
        observed[name] = got
    sys.path.insert(0, str(entry_dir))
    modules = {name: importlib.import_module(name) for name in ('train_entry', 'mtr_runtime', 'lineage_check', 'entry_determinism')}
    for name, module in modules.items():
        if Path(module.__file__).resolve() != (entry_dir / (name + '.py')).resolve():
            raise Refused('%s was imported from %s, not the bound entry directory' % (name, module.__file__))
    return modules, observed


def build_route_model(mods, values, checkpoint_path, receipt):
    te, mr, det = mods['train_entry'], mods['mtr_runtime'], mods['entry_determinism']
    rt = te.Runtime()
    rt.np, rt.torch = np, torch
    rt.OmegaConf = importlib.import_module('omegaconf').OmegaConf
    det.apply_mode(torch, values['deterministic'], values['benchmark'])
    torch.set_float32_matmul_precision(values['float32_matmul_precision'])
    if values['precision'] != '32-true':
        raise Refused('training precision is not 32-true')
    route_record, _dataset, build_model = mr.bind_route(values, te.install_route_packages, te.check_route_modules)
    cfg = te.resolve_model_config(rt, values)
    model = build_model(cfg)
    state = torch.load(checkpoint_path, map_location='cpu', weights_only=False)
    components = mr.component_digests(state, torch, np)
    if mr.canonical(components) != mr.canonical(receipt['components']):
        raise Refused('recomputed per-tensor digests differ from the publication receipt')
    model.load_state_dict(state['state_dict'], strict=True)
    dtypes = sorted({str(p.dtype) for p in model.parameters()})
    if dtypes != ['torch.float32']:
        raise Refused('model parameters are not all float32: %r' % dtypes)
    det.assert_mode(torch, values['deterministic'], values['benchmark'])
    module = importlib.import_module('unitraj.models.mtr.MTR')
    root = Path(values['unitraj_root'])
    info = {'route_loaded_modules': len(route_record['loaded']), 'bound_sources': len(route_record['chain']),
            'mtr_source_sha256': sha256_file(module.__file__), 'nms_source_sha256': sha256_file(module.motion_utils.__file__),
            'mtr_source_rel': str(Path(module.__file__).resolve().relative_to(root.resolve())),
            'anchors': dict(values['mtr']['anchors']), 'intention_points_file': str(cfg.MOTION_DECODER.INTENTION_POINTS_FILE),
            'state_epoch_field': state.get('epoch'), 'state_global_step': state.get('global_step'),
            'parameters': int(sum(p.numel() for p in model.parameters())),
            'parameter_dtypes': dtypes, 'tensor_digests_equal_receipt': True, 'strict_load': True,
            'deterministic': values['deterministic'], 'benchmark': values['benchmark'],
            'float32_matmul_precision': torch.get_float32_matmul_precision(),
            'num_future_frames': int(model.motion_decoder.num_future_frames)}
    del state
    return model, module.motion_utils, info

