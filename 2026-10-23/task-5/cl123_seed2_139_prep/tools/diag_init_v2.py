"""CL117 diagnostic only (241 sandbox): rebuild the initial model the way the rev11 entry does, save it the way the entry does, and print
SHA-256s.  Changes no setting of any run; it is not a training run.  argv: DEPLOY_DIR PAYLOAD PAYLOAD_SHA OUT_DIR VARIANT
VARIANT: entry (CUDA initialized between seeding and the model, as check_gpu_bus does) | nocuda (no CUDA at all)."""
import hashlib
import json
import os
import sys

deploy, payload_path, payload_sha, out_dir, variant = sys.argv[1:6]
sys.path.insert(0, deploy)
with open(payload_path, 'rb') as handle:
    data = handle.read()
assert hashlib.sha256(data).hexdigest() == payload_sha
values = json.loads(data)['fields']
import entry_budget  # noqa: E402
import entry_determinism  # noqa: E402
import train_entry  # noqa: E402

rt = train_entry.load_runtime(values)
torch = rt.torch
out = {'variant': variant, 'cpu_capability': torch.backends.cpu.get_cpu_capability(), 'torch': torch.__version__,
       'ATEN_CPU_CAPABILITY': os.environ.get('ATEN_CPU_CAPABILITY'), 'mkl': torch.backends.mkl.is_available(), 'num_threads': torch.get_num_threads()}
out['MKL_CBWR'] = os.environ.get('MKL_CBWR')  # CL123 addition 1 of 2
out['torch_config_show'] = torch.__config__.show()  # CL123 addition 2 of 2
entry_determinism.enable_strict_determinism(torch)
torch.set_float32_matmul_precision(values['float32_matmul_precision'])
out['seeded'] = entry_determinism.seed_all(values['seed'], torch, rt.np, rt.pl)
if variant == 'entry':
    props = torch.cuda.get_device_properties(0)
    out['cuda'] = {'name': props.name, 'bus': '%08X:%02X:%02X.0' % (props.pci_domain_id, props.pci_bus_id, props.pci_device_id)}
cfg = train_entry.resolve_model_config(rt, values)
model = rt.build_model(cfg)
out['torch_state_after_model'] = entry_determinism.torch_state_sha(torch)
os.makedirs(os.path.join(out_dir, variant), exist_ok=False)
path = os.path.join(out_dir, variant, 'initial_model_state.pt')
entry_budget.save_state_bounded(torch, model.state_dict(), path, values['budget_save_hard_limit_bytes'], None)
with open(path, 'rb') as handle:
    out['initial_model_state_sha256'] = hashlib.sha256(handle.read()).hexdigest()
params = {}
for name, tensor in model.state_dict().items():
    params[name] = hashlib.sha256(tensor.detach().cpu().contiguous().numpy().tobytes()).hexdigest()
out['param_bytes_sha256'] = hashlib.sha256(json.dumps(params, sort_keys=True).encode()).hexdigest()
with open(os.path.join(out_dir, variant, 'param_sha.json'), 'x', encoding='utf-8') as handle:
    json.dump(params, handle, sort_keys=True, indent=0)
print('DIAG ' + json.dumps(out, sort_keys=True), flush=True)
