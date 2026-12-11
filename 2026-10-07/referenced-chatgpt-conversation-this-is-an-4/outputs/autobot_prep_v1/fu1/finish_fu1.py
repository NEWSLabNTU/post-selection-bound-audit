"""Follow-up 1 closing step (CPU): (1) dependency-manifest addendum for human decision 9; (2) a direct check of the +0 / -0 statement made for unit test t16.
Run on 48329: PYTHONHASHSEED=20261013 CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled python -B finish_fu1.py"""
import os, sys, json, hashlib
sys.dont_write_bytecode = True
from pathlib import Path
import torch
HERE = Path(__file__).resolve().parent; P = HERE.parent; sys.path.insert(0, str(P / 'impl_v2'))
import simple_models as sm
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()

# ---- (1) addendum (a NEW file; dependency_manifest.csv of the main round is not modified)
exp = json.loads((P / 'item1/env52950/ENV_EXPECTED.json').read_text())
add = dict(
    purpose='human decision 9 (PROMPT_FOLLOWUP1.txt): path and SHA256 of the packed copy of the certified environment that the production server (52950) was built from',
    packed_environment=dict(host='52950 (autodl-container-3qpgehnrj1-d02e8493)', path='/root/autodl-tmp/autobot_prepare_v1/archive/certified_environment_direct.tar.gz', sha256=exp['sha256'], bytes=exp['bytes'],
                            contents='root/miniconda3/envs/autobot_v1 and root/autodl-tmp/autobot_cert_v1 (server_bootstrap.py:23-26 allows no other member prefix)'),
    evidence=[dict(what='expected SHA256 and size given to the production bootstrap', file='P:item1/env52950/ENV_EXPECTED.json (read-only export of G:source/ENV_EXPECTED.json)', sha256_of_file=sha(P / 'item1/env52950/ENV_EXPECTED.json')),
              dict(what='the bootstrap asserts size and SHA256 of the archive before unpacking it, then writes the same record as G:ENVIRONMENT_RECEIPT.json', file='P:item1/env52950/server_bootstrap.py:14-29', sha256_of_file=sha(P / 'item1/env52950/server_bootstrap.py'), kind='read code'),
              dict(what='G:ENVIRONMENT_RECEIPT.json on 52950 read on 2026-10-13T07:33:43Z (read-only, nice -n 19): same sha256 and bytes; SHA256 of the receipt file e883ddcfacf6db6bc7426c51f9995de5656446ad25b613ee87f169220ce061ce', kind='measured'),
              dict(what='size of the archive on 52950 at the same moment: 3956779664 bytes (stat), equal to the record', kind='measured')],
    not_done='the SHA256 of the 3.96 GB archive was NOT recomputed in this follow-up; the value is the one the production bootstrap verified when it unpacked the archive',
    relation_to_manifest='dependency_manifest.csv / dependency_manifest_summary.json (main round) are unchanged; this file is to be read next to them', manifest_sha256={n: sha(P / 'item1' / n) for n in ('dependency_manifest.csv', 'dependency_manifest_summary.json')})
assert add['packed_environment']['sha256'] == '7840fd421c83436f1067689f5ba164e00a7fc083152d54b111b224efeed48a02' and add['packed_environment']['bytes'] == 3956779664
out = P / 'item1/dependency_manifest_addendum_fu1.json'; assert not out.exists(); out.write_text(json.dumps(add, indent=1, ensure_ascii=False))

# ---- (2) kept rows: gradients w.r.t. the model outputs, batch with excluded samples against the reduced batch
torch.manual_seed(3); m = sm.GateSimple(True); g = torch.Generator().manual_seed(9); B = 8
d = dict(obj_trajs=torch.randn(B, 15, 21, 39, generator=g), obj_trajs_mask=torch.rand(B, 15, 21, generator=g) > 0.4, track_index_to_predict=torch.zeros(B, dtype=torch.long), map_polylines=torch.randn(B, 256, 20, 29, generator=g),
         map_polylines_mask=torch.rand(B, 256, 20, generator=g) > 0.3, center_gt_trajs=torch.randn(B, 30, 4, generator=g), center_gt_trajs_mask=torch.rand(B, 30, generator=g) > 0.4)
d['center_gt_trajs_mask'][3] = False; keep = torch.tensor([i != 3 for i in range(B)])
out_ = m(d); pt = out_['predicted_trajectory']; pt.retain_grad(); loss, aux = sm.simple_loss(out_, d); loss.backward()
pt2 = pt[keep].detach().clone().requires_grad_(True); l2, _ = sm.simple_loss(dict(predicted_trajectory=pt2, logits=out_['logits'][keep].detach()), dict(center_gt_trajs=d['center_gt_trajs'][keep], center_gt_trajs_mask=d['center_gt_trajs_mask'][keep])); l2.backward()
a, b = pt.grad[keep], pt2.grad; neq = a.numpy().tobytes() != b.numpy().tobytes(); differing = (a.view(-1).numpy().view('uint32') != b.view(-1).numpy().view('uint32'))
rec = dict(loss_bitwise=loss.detach().numpy().tobytes() == l2.detach().numpy().tobytes(), grads_equal_as_numbers=bool(torch.equal(a, b)), grads_bytes_differ=bool(neq), elements_with_different_bits=int(differing.sum()),
           all_differing_elements_are_zero_in_both=bool(((a.view(-1)[torch.from_numpy(differing)] == 0) & (b.view(-1)[torch.from_numpy(differing)] == 0)).all()),
           signbit_with_excluded_rows=sorted(set(torch.signbit(a.view(-1)[torch.from_numpy(differing)]).tolist())), signbit_reduced_batch=sorted(set(torch.signbit(b.view(-1)[torch.from_numpy(differing)]).tolist())), n_excluded=aux['n_excluded'])
(HERE / 'zero_sign_check.json').write_text(json.dumps(rec, indent=1)); print(json.dumps(rec)); print('ADDENDUM', sha(out))
