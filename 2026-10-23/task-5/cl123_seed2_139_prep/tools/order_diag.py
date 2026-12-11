"""CL123 diagnostic only (139 sandbox), NOT an entry run and NOT training: the sample manifest and the segment's batch index lists exactly as
the unchanged rev11 entry would build them for a payload, by calling the entry's own functions in run_inner's order (seed_all, model build,
build_data, build_loader).  Used because rev11 entry_config.check_seed refuses seed 20261007 in server_test, so S4/S5 cannot run through
the entry (DECISIONS D04).  No CUDA, no optimizer step, no forward pass.  build_data reads file_list.pkl and hashes 0.h5 as the entry does.

  python -B order_diag.py DEPLOY_DIR PAYLOAD PAYLOAD_SHA OUT_DIR LABEL STEPS
writes OUT_DIR/LABEL/{sample_manifest.jsonl, batch_indices.jsonl, events.jsonl}, exclusively; prints one ORDER line."""
import hashlib
import json
import os
import sys

deploy, payload_path, payload_sha, out_dir, label, steps = sys.argv[1:7]
steps = int(steps)
sys.path.insert(0, deploy)
with open(payload_path, 'rb') as handle:
    data = handle.read()
assert hashlib.sha256(data).hexdigest() == payload_sha
p = json.loads(data)
values = dict(p['fields'])
frozen = p['deploy_dir'] + '/frozen/'


def sha_file(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            digest.update(block)
    return digest.hexdigest()


values.update(frozen_h_manifest={'path': frozen + 'frozen_h_manifest.jsonl', 'sha256': sha_file(frozen + 'frozen_h_manifest.jsonl')},
              frozen_root_record={'path': frozen + 'frozen_roots.json', 'sha256': sha_file(frozen + 'frozen_roots.json')})
import entry_determinism  # noqa: E402
import entry_samples  # noqa: E402
import train_entry  # noqa: E402

rt = train_entry.load_runtime(values)
torch = rt.torch
events = []
out = {'label': label, 'seed': values['seed'], 'data_order_seed': values['data_order_seed'], 'cpu_capability': torch.backends.cpu.get_cpu_capability(),
       'ATEN_CPU_CAPABILITY': os.environ.get('ATEN_CPU_CAPABILITY'), 'MKL_CBWR': os.environ.get('MKL_CBWR')}
entry_determinism.enable_strict_determinism(torch)
torch.set_float32_matmul_precision(values['float32_matmul_precision'])
out['seeded'] = entry_determinism.seed_all(values['seed'], torch, rt.np, rt.pl)
cfg = train_entry.resolve_model_config(rt, values)
model = rt.build_model(cfg)  # run_inner builds the model before build_data; kept so the RNG use matches
out['numpy_state_after_model'] = entry_determinism.numpy_state_sha(rt.np)
dataset, rows = train_entry.build_data(rt, values, cfg, events.append)
manifest = entry_samples.manifest_bytes(rows)
out['manifest_sha256'] = hashlib.sha256(manifest).hexdigest()
out['manifest_lines'] = len(rows)
head = b''.join(x + b'\n' for x in manifest.split(b'\n')[:steps * values['train_batch_size']])
out['manifest_head_lines'] = steps * values['train_batch_size']
out['manifest_head_sha256'] = hashlib.sha256(head).hexdigest()
indices = train_entry.load_segment_indices(values)
generator = torch.Generator()
generator.manual_seed(values['seed'])
loader = train_entry.build_loader(rt, values, entry_samples.IdentityTrackingDataset(dataset), indices, generator)
batches = []
for k, batch in enumerate(loader.batch_sampler):  # index lists only: no sample is read
    if k >= steps:
        break
    batches.append(list(batch))
out['batches'] = len(batches)
out['shuffle_trace'] = [{k: e.get(k) for k in ('kind', 'numpy_state_before_build', 'problems', 'data_order_seed', 'numpy_state_sha256')} for e in events]
out['shuffle_calls'] = [{k: c.get(k) for k in ('file', 'line', 'function', 'length', 'state_before', 'state_after')} for e in events if e.get('kind') == 'shuffle_trace' for c in e['calls']]
# the fallback named in PROMPT W8: numpy.random.RandomState(data_order_seed).permutation over the file_list.pkl item order
import pickle  # noqa: E402


class _Anything:
    def __init__(self, *a, **k):
        pass

    def __setstate__(self, state):
        pass


class _KeysOnly(pickle.Unpickler):
    def find_class(self, module, name):
        return _Anything


with open(values['train_roots'][0]['h5_dir'] + '/file_list.pkl', 'rb') as handle:
    keys = list(_KeysOnly(handle).load())
perm = rt.np.random.RandomState(values['data_order_seed']).permutation(len(keys))
manifest_keys = [r['record_key'] for r in rows]
out['fallback_permutation_equals_manifest_order'] = [keys[i] for i in perm] == manifest_keys
os.makedirs(os.path.join(out_dir, label), exist_ok=False)
with open(os.path.join(out_dir, label, 'sample_manifest.jsonl'), 'xb') as handle:
    handle.write(manifest)
with open(os.path.join(out_dir, label, 'batch_indices.jsonl'), 'x', encoding='utf-8') as handle:
    for k, b in enumerate(batches):
        handle.write(json.dumps({'batch_idx': k, 'indices': b}, separators=(',', ':')) + '\n')
with open(os.path.join(out_dir, label, 'events.jsonl'), 'x', encoding='utf-8') as handle:
    for e in events:
        handle.write(json.dumps(e, sort_keys=True, default=repr) + '\n')
out['batch_indices_sha256'] = sha_file(os.path.join(out_dir, label, 'batch_indices.jsonl'))
print('ORDER ' + json.dumps(out, sort_keys=True, default=repr), flush=True)
