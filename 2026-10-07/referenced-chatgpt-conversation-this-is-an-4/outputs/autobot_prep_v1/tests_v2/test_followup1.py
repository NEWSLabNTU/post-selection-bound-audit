"""Follow-up 1 unit tests (CPU, synthetic data) for impl_v2:
  t12-t13  item 1 (3)b : the wrapper's sampler reproduces the natively measured index sequences; after a resume at an epoch boundary the later sequences are unchanged
  t14-t17  item 2 (3)a-d: simple-model loss on the valid future steps
  t18      item 2 (4)  : evaluation stops on an invalid future step
  t19      item 3 (1)  : the wrapper refuses to start without PYTHONHASHSEED=20261013
Run: PYTHONHASHSEED=20261013 CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled python -B test_followup1.py
The original loss is taken from the frozen smoke-3 file impl/simple_models.py (SHA256 asserted)."""
import os, sys
sys.dont_write_bytecode = True
assert os.environ.get('CUDA_VISIBLE_DEVICES') == '' and os.environ.get('PYTHONDONTWRITEBYTECODE') == '1' and os.environ.get('WANDB_MODE') == 'disabled' and os.environ.get('PYTHONHASHSEED') == '20261013' and os.environ.get('CUBLAS_WORKSPACE_CONFIG') == ':4096:8'
import copy, hashlib, importlib.util, inspect, json, random, subprocess, traceback
from pathlib import Path
import numpy as np, torch
torch.set_num_threads(2)
HERE = Path(__file__).resolve().parent; P = HERE.parent; sys.path.insert(0, str(P / 'impl_v2'))
os.environ['PL_GLOBAL_SEED'] = '20261013'                      # set by pl.seed_everything in a real run (train_wrapper.set_numeric_state); the sampler reads it
import train_wrapper as tw, simple_models as sm
ORIG = P / 'impl/simple_models.py'; assert hashlib.sha256(ORIG.read_bytes()).hexdigest() == 'f3c83b69d1e4435b48e75f3e7ab3ae9592ec18615e29e6a040f15b0dcfa3a0b3'
_spec = importlib.util.spec_from_file_location('simple_models_smoke3', ORIG); so = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(so)
PROBE = P / 'fu1/probe/native_sampler_probe.json'; NATIVE12 = P / 'fu1/cmp12/native/order.jsonl'
RES = dict(tests=[], records={})
def test(fn):
    try: fn(); RES['tests'].append(dict(name=fn.__name__, passed=True))
    except Exception as e: RES['tests'].append(dict(name=fn.__name__, passed=False, error=type(e).__name__ + ': ' + str(e)[:400], tb=traceback.format_exc()[-900:]))
    return fn
def bits(t): return (str(t.dtype), tuple(t.shape), t.detach().numpy().tobytes())
def beq(a, b): return bits(a) == bits(b)
def maxabs(a, b): return float((a.double() - b.double()).abs().max()) if a.numel() else 0.0

class ListDS(torch.utils.data.Dataset):
    def __init__(self, n): self.n = n
    def __len__(self): return self.n
    def __getitem__(self, i): return dict(i=torch.tensor(i))
    def collate_fn(self, items): return dict(batch_size=len(items), input_dict=dict(i=torch.stack([it['i'] for it in items])))

def batch(B=4, seed=0):
    g = torch.Generator().manual_seed(seed)
    obj = torch.randn(B, 15, 21, 39, generator=g); om = torch.rand(B, 15, 21, generator=g) > 0.4; om[:, 0] = True
    mp = torch.randn(B, 256, 20, 29, generator=g); mm = torch.rand(B, 256, 20, generator=g) > 0.3
    return dict(obj_trajs=obj, obj_trajs_mask=om, track_index_to_predict=torch.zeros(B, dtype=torch.long), map_polylines=mp, map_polylines_mask=mm,
                center_gt_trajs=torch.randn(B, 30, 4, generator=g), center_gt_trajs_mask=torch.ones(B, 30, dtype=torch.bool), center_gt_final_valid_idx=torch.full((B,), 29.))
def grads_of(model, loss_fn, d):
    model.zero_grad(set_to_none=True); out = model(d); out['predicted_trajectory'].retain_grad(); out['logits'].retain_grad(); loss, aux = loss_fn(out, d); loss.backward()
    return loss.detach(), aux, dict(d_pred=out['predicted_trajectory'].grad.clone(), d_logits=out['logits'].grad.clone()), {n: p.grad.clone() for n, p in model.named_parameters()}

# ------------------------------------------------------------------ item 1 (3)b
@test
def t12_sampler_reproduces_native_sequences():
    """the wrapper's sampler settings and its index sequences for epoch 0, 1, 2 equal, element by element, what was read off the native pl.Trainer (fu1/probe); additionally all 12 epochs of the native 12-epoch run"""
    pr = json.loads(PROBE.read_text()); n = pr['loader']['dataset_len']; assert n == 256
    assert pr['loader']['sampler'] == tw.SAMPLER_SPEC, (pr['loader']['sampler'], tw.SAMPLER_SPEC)
    loader = tw.make_loader(ListDS(400), list(range(100, 100 + n)), pr['loader']['batch_size'], 0)
    sp = loader.sampler; assert type(sp) is torch.utils.data.distributed.DistributedSampler and tw.sampler_desc(sp) == pr['loader']['sampler'] and sp.total_size == pr['loader']['sampler_total_size'] == n
    assert loader.drop_last == pr['loader']['loader_drop_last'] is False and loader.batch_sampler.drop_last is False and loader.batch_size == pr['loader']['batch_size'] and len(loader) == pr['loader']['steps_per_epoch'] and loader.generator is None
    assert not torch.distributed.is_initialized()                                       # no process group is needed or created
    rec = {}
    for e in (0, 1, 2):
        idx = tw.epoch_order(loader, e); nat = pr['epochs'][str(e)]; assert nat['set_epoch'] == e
        assert idx == nat['indices'] and tw.ints_sha(idx) == nat['indices_sha256'], f'epoch {e}'
        # what the DataLoader really yields in that epoch (batches of 128 in sampler order, last batch kept)
        got = [int(x) - 100 for b in loader for x in b['input_dict']['i']]; assert got == nat['indices']
        rec[str(e)] = dict(equal_to_native=True, first10=idx[:10], sha256=tw.ints_sha(idx))
    assert len({rec[k]['sha256'] for k in rec}) == 3 and tw.epoch_order(loader, 0) != list(range(n))        # reshuffled every epoch
    n12 = [json.loads(l) for l in NATIVE12.read_text().splitlines() if l.strip()]; assert len(n12) == 12
    for r in n12: assert tw.epoch_order(loader, r['sampler_set_epoch']) == r['indices'] and r['sampler_set_epoch'] == r['epoch'] - 1
    assert not torch.distributed.is_initialized()
    RES['records']['sampler'] = dict(native_probe_sha256=hashlib.sha256(PROBE.read_bytes()).hexdigest(), sampler=tw.sampler_desc(sp), epochs=rec, native_12_epoch_run_orders_equal=True, torch_distributed_initialized=False)

@test
def t13_sampler_resume_and_no_global_rng():
    """(i) the sampler draws nothing from the global generators; (ii) after a resume at an epoch boundary -- a new loader in a NEW python process, told only the checkpoint's epoch -- every later epoch has the same sequence as without interruption"""
    n = 256; loader = tw.make_loader(ListDS(n), list(range(n)), 128, 0)
    random.seed(5); np.random.seed(6); torch.manual_seed(7); before = tw.rng_state(); full = [tw.epoch_order(loader, e) for e in range(16)]
    assert all(tw.rng_equal(before, tw.rng_state()).values())                                               # (i)
    for k in (1, 7, 12):                                                                                    # resume after k completed epochs
        model = torch.nn.Linear(2, 2); opt = torch.optim.Adam(model.parameters(), lr=1e-3); sched = torch.optim.lr_scheduler.MultiStepLR(opt, [10], 0.5)
        ck = tw.build_checkpoint(model, opt, sched, k, 2 * k, [], 'o', 'gate'); assert ck['sampler'] == dict(tw.SAMPLER_SPEC, next_set_epoch=k)
        path = HERE / f'tmp_sampler_ck_{k}.pt'; tw.save_checkpoint(ck, path)
        code = ("import os,sys,json;sys.dont_write_bytecode=True;os.environ['PL_GLOBAL_SEED']='20261013';sys.path.insert(0,%r);import torch,random,numpy as np;import train_wrapper as tw\n"
                "class D(torch.utils.data.Dataset):\n def __len__(s): return %d\n def __getitem__(s,i): return i\n collate_fn=staticmethod(lambda x: x)\n"
                "random.seed(123);np.random.seed(456);torch.manual_seed(789)\n"
                "ck=tw.load_checkpoint(%r); assert ck['sampler']==dict(tw.SAMPLER_SPEC,next_set_epoch=ck['epoch'])\n"
                "ld=tw.make_loader(D(),list(range(%d)),128,0); print(json.dumps([tw.epoch_order(ld,e) for e in range(ck['epoch'],16)]))") % (str(P / 'impl_v2'), n, str(path), n)
        out = subprocess.run([sys.executable, '-B', '-c', code], capture_output=True, text=True, env=dict(os.environ)); assert out.returncode == 0, out.stderr[-600:]
        later = json.loads(out.stdout.strip().splitlines()[-1]); path.unlink()
        assert later == full[k:], f'resume after {k}'                                                        # (ii)
    RES['records']['sampler_resume'] = dict(resume_points=[1, 7, 12], later_sequences_equal_uninterrupted=True, new_process=True, global_generators_untouched_by_sampler=True)

# ------------------------------------------------------------------ item 2 (3)
@test
def t14_loss_all_valid_equals_original_bitwise():
    """(a) all 30 future steps valid: loss and gradients of the new loss against the original (smoke-3) loss -- bit for bit, else the largest difference is recorded"""
    rows = []; ok = True
    for wa in (True, False):
        for B, seed in ((1, 1), (4, 2), (16, 3), (128, 4)):
            torch.manual_seed(100 + seed); m = sm.GateSimple(wa); d = batch(B, seed); assert bool(d['center_gt_trajs_mask'].all())
            l0, a0, o0, p0 = grads_of(m, so.simple_loss, d); l1, a1, o1, p1 = grads_of(m, sm.simple_loss, d)
            r = dict(model='gate' if wa else 'noagent', B=B, loss_bitwise=beq(l0, l1), best_equal=bool(torch.equal(a0['best'], a1['best'])), l_reg_bitwise=beq(a0['l_reg'], a1['l_reg']), l_cls_bitwise=beq(a0['l_cls'], a1['l_cls']),
                     output_grads_bitwise=all(beq(o0[k], o1[k]) for k in o0), param_grads_bitwise=all(beq(p0[k], p1[k]) for k in p0), param_tensors=len(p0), n_excluded=a1['n_excluded'],
                     max_abs_diff=dict(loss=maxabs(l0, l1), output_grads=max(maxabs(o0[k], o1[k]) for k in o0), param_grads=max(maxabs(p0[k], p1[k]) for k in p0)))
            rows.append(r); ok = ok and r['loss_bitwise'] and r['output_grads_bitwise'] and r['param_grads_bitwise'] and r['best_equal'] and r['n_excluded'] == 0
    RES['records']['loss_all_valid_vs_original'] = dict(device='cpu', all_bitwise=ok, cases=rows)
    assert all(r['best_equal'] and r['n_excluded'] == 0 for r in rows)
    assert ok, 'not bit-for-bit; see records.loss_all_valid_vs_original for the largest differences'

def partial_mask(B, seed, with_empty=True):
    g = torch.Generator().manual_seed(seed); m = torch.rand(B, 30, generator=g) > 0.45
    m[0] = True; m[1, 5:] = False; m[2, :] = False; m[2, 17] = True                                         # all valid / first 5 / a single step
    if with_empty and B > 3: m[3] = False                                                                    # no valid step at all
    return m

@test
def t15_invalid_truth_does_not_matter():
    """(b) arbitrary changes of the truth at invalid future steps (all 4 channels; large values, +-inf, NaN): loss and every gradient bit-for-bit unchanged"""
    rows = []
    for wa in (True, False):
        for B, seed in ((4, 11), (32, 12)):
            torch.manual_seed(200 + seed); m = sm.GateSimple(wa); d = batch(B, seed); mk = partial_mask(B, seed); d['center_gt_trajs_mask'] = mk; inv = ~mk; assert int(inv.sum()) > 0 and int((mk.sum(-1) == 0).sum()) >= 1
            l0, a0, o0, p0 = grads_of(m, sm.simple_loss, d)
            for kind in ('randn_x1e6', 'plus_inf', 'minus_inf', 'nan', 'mixed'):
                d2 = dict(d); gt = d['center_gt_trajs'].clone(); g = torch.Generator().manual_seed(seed * 7 + len(kind))
                fill = dict(randn_x1e6=torch.randn(gt.shape, generator=g) * 1e6, plus_inf=torch.full(gt.shape, float('inf')), minus_inf=torch.full(gt.shape, float('-inf')), nan=torch.full(gt.shape, float('nan')))
                fill['mixed'] = torch.where(torch.rand(gt.shape, generator=g) > 0.5, fill['randn_x1e6'], torch.where(torch.rand(gt.shape, generator=g) > 0.5, fill['nan'], fill['plus_inf']))
                gt[inv] = fill[kind][inv]; d2['center_gt_trajs'] = gt
                assert beq(gt[mk], d['center_gt_trajs'][mk]) and not beq(gt, d['center_gt_trajs'])                       # only invalid steps were touched, and they were touched
                l1, a1, o1, p1 = grads_of(m, sm.simple_loss, d2)
                r = dict(model='gate' if wa else 'noagent', B=B, change=kind, invalid_steps=int(inv.sum()), loss_bitwise=beq(l0, l1), best_equal=bool(torch.equal(a0['best'], a1['best'])), output_grads_bitwise=all(beq(o0[k], o1[k]) for k in o0),
                         param_grads_bitwise=all(beq(p0[k], p1[k]) for k in p0), finite=bool(torch.isfinite(l1)) and all(bool(torch.isfinite(v).all()) for v in list(o1.values()) + list(p1.values())), n_excluded=a1['n_excluded'])
                rows.append(r); assert r['loss_bitwise'] and r['best_equal'] and r['output_grads_bitwise'] and r['param_grads_bitwise'] and r['finite'], r
    RES['records']['invalid_truth_cases'] = rows

@test
def t16_samples_without_valid_steps_are_excluded():
    """(c) with some samples having no valid future step, the result equals the result after removing those samples; their number is reported; a batch without any valid step raises"""
    rows = []
    for wa in (True, False):
        for B, empty in ((8, [3]), (8, [0, 7]), (32, [1, 2, 3, 30, 31]), (5, [0, 1, 2, 4])):
            torch.manual_seed(300 + B + len(empty)); m = sm.GateSimple(wa); d = batch(B, 20 + B + len(empty)); mk = partial_mask(B, B, with_empty=False); mk[empty] = False
            for i in range(B):
                if i not in empty and not bool(mk[i].any()): mk[i, 3] = True
            d['center_gt_trajs_mask'] = mk; keep = torch.tensor([i not in empty for i in range(B)])
            # loss function alone: same model outputs, excluded rows removed from outputs and truth
            m.zero_grad(set_to_none=True); out = m(d); pt, lg = out['predicted_trajectory'], out['logits']; pt.retain_grad(); lg.retain_grad(); loss, aux = sm.simple_loss(out, d); loss.backward()
            lead = lambda t: t.detach().clone().requires_grad_(True); pt2, lg2 = lead(pt[keep]), lead(lg[keep])
            loss2, aux2 = sm.simple_loss(dict(predicted_trajectory=pt2, logits=lg2), dict(center_gt_trajs=d['center_gt_trajs'][keep], center_gt_trajs_mask=mk[keep])); loss2.backward()
            gp, gl = pt.grad, lg.grad
            # whole model on the reduced batch (batched layers see a different batch size, so parameter gradients need not be bit-identical; the largest difference is recorded)
            pg = {n: p.grad.clone() for n, p in m.named_parameters()}; dk = {k: v[keep] for k, v in d.items()}; l3, a3, _, pg3 = grads_of(m, sm.simple_loss, dk)
            r = dict(model='gate' if wa else 'noagent', B=B, without_valid_step=len(empty), n_excluded_reported=aux['n_excluded'], n_used=aux['n_used'], loss_bitwise_vs_removed=beq(loss, loss2), best_equal=bool(torch.equal(aux['best'], aux2['best'])),
                     excluded_rows_get_exactly_zero_gradient=bool((gp[~keep] == 0).all() and (gl[~keep] == 0).all()), kept_rows_output_grads_equal=bool(torch.equal(gp[keep], pt2.grad) and torch.equal(gl[keep], lg2.grad)),
                     kept_rows_output_grads_bitwise=beq(gp[keep], pt2.grad) and beq(gl[keep], lg2.grad), reduced_batch_model=dict(loss_bitwise=beq(loss, l3), loss_abs_diff=maxabs(loss, l3), param_grads_bitwise=all(beq(pg[k], pg3[k]) for k in pg),
                     param_grads_max_abs_diff=max(maxabs(pg[k], pg3[k]) for k in pg), param_grads_max_abs=max(float(v.abs().max()) for v in pg.values())))
            rows.append(r)
            assert r['n_excluded_reported'] == len(empty) and r['n_used'] == B - len(empty) and r['loss_bitwise_vs_removed'] and r['best_equal'] and r['excluded_rows_get_exactly_zero_gradient'] and r['kept_rows_output_grads_equal'], r
            assert r['reduced_batch_model']['loss_abs_diff'] <= 1e-5 * max(1.0, abs(float(loss))) and r['reduced_batch_model']['param_grads_max_abs_diff'] <= 1e-5 * max(1.0, r['reduced_batch_model']['param_grads_max_abs']), r
    torch.manual_seed(1); m = sm.GateSimple(True); d = batch(4, 1); d['center_gt_trajs_mask'] = torch.zeros(4, 30, dtype=torch.bool); raised = False
    try: sm.simple_loss(m(d), d)
    except RuntimeError as e: raised = 'no sample of the batch has a valid future step' in str(e)
    assert raised
    RES['records']['excluded_samples_cases'] = rows; RES['records']['batch_without_any_valid_step_raises'] = True

@test
def t17_truncated_validity_matches_hand_calculation():
    """(d) valid steps end after 5, 10, 15, 29 steps: ADE, best mode, L_reg, L_cls and the total equal hand-calculated values exactly"""
    cuts = [5, 10, 15, 29]; B = len(cuts); gt = torch.zeros(B, 30, 4); gt[..., 2:] = 99.0; mk = torch.zeros(B, 30, dtype=torch.bool); traj = torch.zeros(B, 6, 30, 2); hand = []
    # distances are 5 * a (points (3a, 4a) against truth 0). mode 0: a = 1 on the valid steps and 100 after them; mode k >= 1: a = k + 1 on every step.
    for b, n in enumerate(cuts):
        mk[b, :n] = True; a = torch.zeros(6, 30); a[0, :n] = 1.0; a[0, n:] = 100.0
        for k in range(1, 6): a[k] = k + 1.0
        traj[b, :, :, 0] = 3 * a; traj[b, :, :, 1] = 4 * a
        ade_valid = [5.0 * 1.0] + [5.0 * (k + 1) for k in range(1, 6)]                                       # by hand: mean over the n valid steps
        ade_all30 = [5.0 * (n * 1.0 + (30 - n) * 100.0) / 30] + [5.0 * (k + 1) for k in range(1, 6)]        # what an unmasked mean would give
        hand.append(dict(valid_steps=n, ade_valid=ade_valid, best_valid=0, ade_all30=ade_all30, best_all30=int(np.argmin(ade_all30))))
    assert all(h['best_all30'] == 1 for h in hand)                                                          # the unmasked choice would be a different mode in every row
    gt[~mk] = torch.tensor([7e5, -3e5, 0.0, 0.0])                                                            # truth at the invalid steps is far away and must not matter
    logits = torch.tensor([[0.5, -1.0, 2.0, 0.0, 1.5, -0.5], [1.0, 1.0, 1.0, 1.0, 1.0, 1.0], [-2.0, 3.0, 0.0, 0.5, 0.25, 1.0], [0.0, 0.1, 0.2, 0.3, 0.4, 0.5]])
    loss, aux = sm.simple_loss(dict(predicted_trajectory=traj, logits=logits), dict(center_gt_trajs=gt, center_gt_trajs_mask=mk))
    hand_ade = torch.tensor([h['ade_valid'] for h in hand], dtype=torch.float32); hand_lreg = torch.tensor(sum(h['ade_valid'][0] for h in hand) / B, dtype=torch.float32)       # = 5.0
    lg64 = logits.double().numpy(); hand_ce = float(np.mean([np.log(np.exp(r).sum()) - r[0] for r in lg64]))                                                                   # label = mode 0 in every row
    assert aux['best'].tolist() == [0, 0, 0, 0] and beq(aux['ade'], hand_ade) and beq(aux['l_reg'], hand_lreg) and float(hand_lreg) == 5.0
    assert abs(float(aux['l_cls']) - hand_ce) <= 2e-7 * max(1.0, abs(hand_ce)) and beq(aux['l_cls'], torch.nn.functional.cross_entropy(logits, torch.zeros(B, dtype=torch.long)))
    assert beq(loss, aux['l_reg'] + 1.0 * aux['l_cls']) and aux['n_excluded'] == 0
    # each row alone (batch of one) gives its own hand value; the original (unmasked) loss picks mode 1 on the same input
    single = []
    for b, n in enumerate(cuts):
        l1, a1 = sm.simple_loss(dict(predicted_trajectory=traj[b:b + 1], logits=logits[b:b + 1]), dict(center_gt_trajs=gt[b:b + 1], center_gt_trajs_mask=mk[b:b + 1]))
        assert a1['best'].tolist() == [0] and float(a1['l_reg']) == 5.0 and beq(a1['ade'][0], hand_ade[b]); single.append(dict(valid_steps=n, best=0, l_reg=float(a1['l_reg'])))
    _, ao = so.simple_loss(dict(predicted_trajectory=traj, logits=logits), dict(center_gt_trajs=torch.zeros(B, 30, 4)))
    RES['records']['truncation'] = dict(cuts=cuts, hand=hand, ade_equals_hand_bitwise=True, best=aux['best'].tolist(), l_reg=float(aux['l_reg']), l_reg_hand=5.0, l_cls=float(aux['l_cls']), l_cls_hand_float64=hand_ce,
                                        total=float(loss), single_rows=single, original_unmasked_loss_best_on_same_predictions=ao['best'].tolist())

# ------------------------------------------------------------------ item 2 (4), item 3 (1)
@test
def t18_evaluation_stops_on_invalid_future_step():
    ok = torch.ones(1, 30, dtype=torch.bool); tw.check_eval_future_valid(ok, 'w', 5); bad = ok.clone(); bad[0, 29] = False; raised = []
    for m in (bad, torch.zeros(1, 30, dtype=torch.bool), torch.ones(1, 29, dtype=torch.bool), bad.float()):
        try: tw.check_eval_future_valid(m, 'window-x', 5); raised.append(False)
        except RuntimeError as e: raised.append('invalid future step' in str(e) and 'window-x' in str(e))
    assert raised == [True, True, True, True]
    src = inspect.getsource(tw.evaluate); i = src.index('check_eval_future_valid('); j = src.index('forward(model, kind, b)'); assert i < j                    # checked for every window, before the forward pass
    assert 'window_metrics' in src and src.index('window_metrics') > j
    RES['records']['eval_guard'] = dict(raises_on_invalid=True, called_before_forward_for_every_window=True)

@test
def t19_wrapper_requires_pythonhashseed():
    """the wrapper stops at import unless PYTHONHASHSEED=20261013 was set before the process started; with it, the value is in the run metadata fields"""
    code = "import sys;sys.dont_write_bytecode=True;sys.path.insert(0,%r);import train_wrapper as tw;import json;print(json.dumps({k:v for k,v in tw.numeric_state.__globals__['os'].environ.items() if k=='PYTHONHASHSEED'}), sys.flags.hash_randomization, hash('autobot-prep-v1-hashseed-probe'))" % str(P / 'impl_v2')
    res = {}
    for label, val in (('unset', None), ('wrong', '0'), ('wrong2', '42'), ('right', '20261013'), ('right_again', '20261013')):
        env = {k: v for k, v in os.environ.items() if k != 'PYTHONHASHSEED'}
        if val is not None: env['PYTHONHASHSEED'] = val
        r = subprocess.run([sys.executable, '-B', '-c', code], capture_output=True, text=True, env=env); res[label] = dict(returncode=r.returncode, assertion='PYTHONHASHSEED=20261013 must be set' in r.stderr, stdout=r.stdout.strip()[-120:])
    assert all(res[k]['returncode'] != 0 and res[k]['assertion'] for k in ('unset', 'wrong', 'wrong2')) and res['right']['returncode'] == 0 and res['right']['stdout'] == res['right_again']['stdout'] and '20261013' in res['right']['stdout']
    src = inspect.getsource(tw.numeric_state); assert "s['PYTHONHASHSEED'] == '20261013'" in src and 'hash_probe' in src
    RES['records']['hashseed_guard'] = res

RES['passed'] = sum(t['passed'] for t in RES['tests']); RES['failed'] = sum(not t['passed'] for t in RES['tests']); RES['torch'] = torch.__version__
RES['code_sha256'] = {n: hashlib.sha256((P / 'impl_v2' / n).read_bytes()).hexdigest() for n in ('train_wrapper.py', 'simple_models.py', 'metrics.py', 'autobot_optim_compat.py')}
(HERE / 'test_followup1_results.json').write_text(json.dumps(RES, indent=1, default=str))
print(json.dumps(dict(passed=RES['passed'], failed=RES['failed'], tests=RES['tests']), default=str)[:6000])
