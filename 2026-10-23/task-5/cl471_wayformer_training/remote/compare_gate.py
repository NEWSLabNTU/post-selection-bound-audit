"""CL471 gate comparison: the entry's step-300 checkpoint without the entry's own two keys (cl89_rng, cl89_meta, added by its publisher's
on_save_checkpoint), written by Lightning's TorchCheckpointIO (the writer the CL465 pilot's trainer.save_checkpoint used) as pilot_last.ckpt;
its SHA-256 against 54fa0987....  Also a key-by-key, tensor-by-tensor byte comparison with the pilot file.
usage: python compare_gate.py ENTRY_CKPT OUT_DIR PILOT_CKPT"""
import hashlib, json, os, sys
import torch
from lightning_fabric.plugins.io.torch_io import TorchCheckpointIO
src, out_dir, pilot = sys.argv[1:4]
def sha(p):
    h = hashlib.sha256(); h.update(open(p, 'rb').read()); return h.hexdigest()
ck = torch.load(src, map_location='cpu', weights_only=False)
keys_entry = list(ck.keys())
removed = [k for k in ('cl89_rng', 'cl89_meta') if k in ck]
meta = ck.get('cl89_meta')
for k in removed:
    del ck[k]
os.makedirs(out_dir, exist_ok=True)
dst = os.path.join(out_dir, 'pilot_last.ckpt')
TorchCheckpointIO().save_checkpoint(ck, dst)
p = torch.load(pilot, map_location='cpu', weights_only=False)
def same(a, b):
    if isinstance(a, torch.Tensor):
        return isinstance(b, torch.Tensor) and a.dtype == b.dtype and a.shape == b.shape and bool(torch.equal(a, b)) and a.numpy().tobytes() == b.numpy().tobytes() if a.dtype != torch.bfloat16 else bool(torch.equal(a, b))
    if isinstance(a, dict):
        return isinstance(b, dict) and list(a.keys()) == list(b.keys()) and all(same(a[k], b[k]) for k in a)
    if isinstance(a, (list, tuple)):
        return type(a) == type(b) and len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    return a == b
per_key = {k: same(ck.get(k), p.get(k)) for k in sorted(set(ck) | set(p))}
res = {'entry_checkpoint': src, 'entry_checkpoint_sha256': sha(src), 'entry_keys': keys_entry, 'removed_entry_keys': removed,
       'resaved': dst, 'resaved_sha256': sha(dst), 'pilot': pilot, 'pilot_sha256': sha(pilot),
       'byte_identical': sha(dst) == sha(pilot), 'per_key_equal': per_key, 'all_keys_equal': all(per_key.values()),
       'global_step': ck.get('global_step'), 'epoch': ck.get('epoch'), 'entry_meta_global_step': (meta or {}).get('global_step')}
print('GATE ' + json.dumps(res))
