"""Run the registered native S2 attribution on the bound first WOMD microbatch."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'archive_entry_r2'))
import train_entry as entry
from attribute_native_backward import repeat_backward


def main():
    path = ROOT / 's2_bound.json'
    expected, = sys.argv[1:]
    if entry.sha256_file(path) != expected:
        raise ValueError('S2 config differs')
    document = json.loads(path.read_bytes())
    assert document['mtr']['reference_backward'] is False
    options = document.pop('mtr')
    values = entry.entry_config.resolve(document, 'segment')
    entry.entry_config.check_flow(values, 'segment', 'segment')
    values['mtr'] = entry.mtr_runtime.check_options(values, options, 'segment', entry.STARTUP)
    entry.entry_determinism.check_required_env(values['required_process_env'])
    rt = entry.load_runtime(values)
    imports = entry.entry_env.import_report(sys.modules, values['bound_import_sha256'],
        values['site_pth_bindings']['purelib'], values['unitraj_root'], rt.torch, True,
        entry.STARTUP['heavy_modules_at_first_line'], options['extra_purelib'])
    unmatched = entry.entry_env.evaluate_environment(imports['issues'], values['approved_environment_exceptions'])['unmatched']
    if imports['sha_problems'] or unmatched:
        raise ValueError({'sha': imports['sha_problems'], 'unmatched': unmatched})
    events = entry.EventBuffer()
    entry.entry_determinism.apply_mode(rt.torch, values['deterministic'], values['benchmark'])
    rt.torch.set_float32_matmul_precision(values['float32_matmul_precision'])
    entry.entry_determinism.seed_all(values['seed'], rt.torch, rt.np, rt.pl)
    entry.check_gpu_bus(rt, values, events)
    cfg = entry.resolve_model_config(rt, values)
    model = rt.build_model(cfg)
    print('CL829_S2_MODEL_AND_ENVIRONMENT', flush=True)
    dataset, _ = entry.build_data(rt, values, cfg, events)
    generator = rt.torch.Generator().manual_seed(values['seed'])
    tracking = entry.entry_samples.IdentityTrackingDataset(dataset)
    loader = entry.build_loader(rt, values, tracking, list(range(64)), generator)
    batch, = loader
    if batch.pop('cl89_sample_indices') != list(range(64)):
        raise ValueError('S2 input differs from fixed ordered prefix')
    device = rt.torch.device('cuda:0')
    model = model.train().to(device)
    batch = model.transfer_batch_to_device(batch, device, 0)
    print('CL829_S2_NATIVE_BEGIN', flush=True)
    repeat_backward(model, batch, repetitions=5)
    print('CL829_S2_PEAK', rt.torch.cuda.max_memory_allocated(), rt.torch.cuda.max_memory_reserved(), flush=True)


if __name__ == '__main__':
    main()
