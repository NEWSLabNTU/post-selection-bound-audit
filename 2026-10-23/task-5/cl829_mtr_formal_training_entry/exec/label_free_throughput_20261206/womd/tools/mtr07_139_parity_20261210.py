"""Seed-07 cross-host, two-window comparison; no production or scoring."""
import hashlib, json, os, sys, time
from pathlib import Path

shared, cfg, ck, tensors, input_dir, samples = map(lambda p: Path(p).resolve(), sys.argv[1:])
sys.path.insert(0, str(shared / 'code/derived'))
for name in ('MetaDrive', 'ScenarioNet'):
    p = shared / 'repos' / name
    if p.is_dir():
        sys.path.append(str(p))
import womd_throughput_gpu0 as b

b.SEED = 20261007
b.RUN_IDENTITY = 'cl829-mtr-womd-s20261007-a0008'
b.REGISTERED_IDENTITY = 'cl829-mtr-womd-s20261007'
_, v, _ = b.load_run_config(str(cfg), 'd9edd545fd9221aefc9dddcf1c26357ffecdb98706e9e92a9f910c15d998a56a')
assert b.sha256_file(str(ck)) == '3886714c215205d82df8a4b611b4bb0212388291361c0106c95ad605ecb0513f'
old = Path(v['unitraj_root'])
v['unitraj_root'] = str(shared / 'src')
for name in ('upstream_config_yaml','method_yaml'):
    x = v[name]
    x['path'] = str(shared / 'src' / Path(x['path']).relative_to(old))
v['mtr']['anchors']['path'] = str(shared / 'intention_A.pkl')
assert b.sha256_file(v['mtr']['anchors']['path']) == v['mtr']['anchors']['sha256']
assert (b.torch.__version__, b.torch.version.cuda) == ('2.11.0+cu128','12.8')
for key, val in v['required_process_env'].items():
    if key != 'CUDA_VISIBLE_DEVICES':
        assert os.environ.get(key) == val, key
mods, _ = b.import_entry_package(str(shared / 'entry_evo'), v)
receipt = json.loads(tensors.read_bytes())
assert receipt['identity'] == b.REGISTERED_IDENTITY
model, nms, info = b.build_route_model(mods, v, str(ck), receipt)
b.torch.cuda.set_device('cuda:0')
adapter = b.mtr_adapter.Adapter(model, nms, b.mtr_predictions, {'seed':b.SEED,'mode':'real'}, 'cuda:0')
rows = [r for r in json.loads(samples.read_bytes()) if r['ordinal'] in (615,616)]
assert [(r['ordinal'],r['actions']) for r in rows] == [(615,559),(616,30)]
print('S07_PARITY_START', b.utc(), b.torch.cuda.get_device_name(), flush=True)
for size in (128, 1):
    t = time.monotonic()
    for r in rows:
        meta, arrays, digest, _ = b.load_window(input_dir,r['item'])
        out, side = b.entry.run_window(adapter,meta,arrays,size)
        n = r['actions']
        expected = [size] * (n // size) + ([n % size] if n % size else [])
        assert len(out['a_type']) == n and side['batches'] == expected
        b.entry.prediction_view(out,side)
        values = {k:[str(a.dtype),list(a.shape),hashlib.sha256(b.np.ascontiguousarray(a).tobytes()).hexdigest()] for k,a in out.items()}
        print('S07_PARITY_ROW',json.dumps({'batch':size,'ordinal':r['ordinal'],'input_sha256':digest,'actions':n,'arrays':values},sort_keys=True),flush=True)
    print('S07_PARITY_PACKING',size,589,time.monotonic()-t,flush=True)
print('S07_PARITY_DONE',flush=True)

