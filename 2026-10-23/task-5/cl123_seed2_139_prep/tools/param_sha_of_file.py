"""CL123 W5: per-parameter SHA-256 of a saved initial_model_state.pt, by the method of CL117 diag_init.py (sha256 of each state_dict tensor's
detached, CPU, contiguous numpy bytes; param_bytes_sha256 = sha256 of the sorted-keys JSON of that map).  Writes nothing but OUT_DIR/param_sha.json.
  python -B param_sha_of_file.py FILE WANT_SHA OUT_DIR LABEL"""
import hashlib
import json
import os
import sys

path, want, out_dir, label = sys.argv[1:5]
with open(path, 'rb') as handle:
    data = handle.read()
got = hashlib.sha256(data).hexdigest()
if got != want:
    raise SystemExit('STOP: %s is %s, not %s' % (path, got, want))
import torch  # noqa: E402

state = torch.load(path, map_location='cpu', weights_only=True)
params = {}
for name, tensor in state.items():
    params[name] = hashlib.sha256(tensor.detach().cpu().contiguous().numpy().tobytes()).hexdigest()
os.makedirs(out_dir, exist_ok=False)
with open(os.path.join(out_dir, 'param_sha.json'), 'x', encoding='utf-8') as handle:
    json.dump(params, handle, sort_keys=True, indent=0)
print('PARAMSHA ' + json.dumps({'label': label, 'file': path, 'initial_model_state_sha256': got, 'tensors': len(params), 'torch': torch.__version__,
                                'param_bytes_sha256': hashlib.sha256(json.dumps(params, sort_keys=True).encode()).hexdigest()}, sort_keys=True), flush=True)
