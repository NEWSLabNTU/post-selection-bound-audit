"""Item 9: unit tests on synthetic data (CPU). Run: CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled python -B test_all.py
AutoBot is exercised for RECORD ONLY (never a pass/fail criterion; the native model is not modified)."""
import os, sys
sys.dont_write_bytecode = True
assert os.environ.get('CUDA_VISIBLE_DEVICES') == '' and os.environ.get('PYTHONDONTWRITEBYTECODE') == '1'
import json, math, types, traceback
from pathlib import Path
import numpy as np, torch
torch.set_num_threads(2)
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / 'impl'))
import simple_models as sm, metrics as mt
RES = dict(tests=[], records={})
def test(fn):
    try: fn(); RES['tests'].append(dict(name=fn.__name__, passed=True))
    except Exception as e: RES['tests'].append(dict(name=fn.__name__, passed=False, error=type(e).__name__ + ': ' + str(e)[:300], tb=traceback.format_exc()[-600:]))
    return fn
def batch(B=4, seed=0, agents='mixed', polys='mixed'):
    g = torch.Generator().manual_seed(seed)
    obj = torch.randn(B, 15, 21, 39, generator=g); om = torch.rand(B, 15, 21, generator=g) > 0.4; om[:, 0] = True
    if agents == 'none': om[:, 1:] = False
    if agents == 'mixed': om[:, 5:8] = False                                   # some fully invalid agents
    mp = torch.randn(B, 256, 20, 29, generator=g); mm = torch.rand(B, 256, 20, generator=g) > 0.3
    if polys == 'none': mm[:] = False
    if polys == 'mixed': mm[:, 100:] = False; mm[:, 10:20, 5:] = False          # fully invalid polylines + valid polylines with invalid points
    if polys == 'allpoints_invalid_some': mm[:, ::2] = False
    return dict(obj_trajs=obj, obj_trajs_mask=om, track_index_to_predict=torch.zeros(B, dtype=torch.long), map_polylines=mp, map_polylines_mask=mm,
                center_gt_trajs=torch.randn(B, 30, 4, generator=g), center_gt_trajs_mask=torch.ones(B, 30, dtype=torch.bool), center_gt_final_valid_idx=torch.full((B,), 29.))
def scramble(d, seed=7):
    """change x, y wherever mask == 0 (whole invalid agents, whole invalid polylines, invalid points inside valid polylines)"""
    g = torch.Generator().manual_seed(seed); e = {k: v.clone() for k, v in d.items()}
    n1 = torch.randn(e['obj_trajs'][..., :2].shape, generator=g) * 50; e['obj_trajs'][..., :2] = torch.where(e['obj_trajs_mask'].unsqueeze(-1), e['obj_trajs'][..., :2], n1)
    n2 = torch.randn(e['map_polylines'][..., :2].shape, generator=g) * 50; e['map_polylines'][..., :2] = torch.where(e['map_polylines_mask'].unsqueeze(-1), e['map_polylines'][..., :2], n2)
    return e

@test
def t01_shapes_and_param_counts():
    for wa in (True, False):
        torch.manual_seed(1); m = sm.GateSimple(wa); o = m(batch())
        assert o['predicted_trajectory'].shape == (4, 6, 30, 2) and o['predicted_probability'].shape == (4, 6) and o['logits'].shape == (4, 6)
        assert torch.allclose(o['predicted_probability'].sum(-1), torch.ones(4), atol=1e-6)
        n = sum(p.numel() for p in m.parameters()); assert n == sm.expected_param_count(wa), (n, sm.expected_param_count(wa))
    # hand count from the registered structure
    lin = lambda i, o: i * o + o
    gate = 2 * (lin(63, 128) + lin(128, 128)) + (lin(3, 64) + lin(64, 128) + lin(128, 128)) + lin(384, 256) + lin(256, 256) + lin(256, 360) + lin(256, 6)
    noag = (lin(63, 128) + lin(128, 128)) + (lin(3, 64) + lin(64, 128) + lin(128, 128)) + lin(256, 256) + lin(256, 256) + lin(256, 360) + lin(256, 6)
    assert (gate, noag) == (332910, 275438) == (sm.expected_param_count(True), sm.expected_param_count(False))
    RES['records']['param_counts'] = dict(gate_simple=gate, no_agent=noag)

@test
def t02_empty_branches_are_zero():
    torch.manual_seed(2); m = sm.GateSimple(True)
    ego, ag, mp = sm.extract_inputs(batch(agents='none', polys='mixed')); parts = m.encode(ego, ag, mp); assert torch.equal(parts[1], torch.zeros_like(parts[1])) and parts[2].abs().sum() > 0
    ego, ag, mp = sm.extract_inputs(batch(agents='mixed', polys='none')); parts = m.encode(ego, ag, mp); assert torch.equal(parts[2], torch.zeros_like(parts[2])) and parts[1].abs().sum() > 0
    m2 = sm.GateSimple(False); ego, ag, mp = sm.extract_inputs(batch(polys='none')); parts = m2.encode(ego, ag, mp); assert len(parts) == 2 and torch.equal(parts[1], torch.zeros_like(parts[1]))

@test
def t03_loss_best_mode_by_ADE_and_combination():
    d = batch(B=3); gt = d['center_gt_trajs'][..., :2]; traj = gt.unsqueeze(1).repeat(1, 6, 1, 1) + torch.arange(6).view(1, 6, 1, 1) * 1.0 + 5.0
    traj[0, 4] = gt[0] + 0.1; traj[1, 2] = gt[1] + 0.2; traj[2, 5] = gt[2] + 0.3                 # known best modes 4, 2, 5
    traj[0, 1, -1] = gt[0, -1]                                                                 # a mode with a perfect final point but worse ADE must NOT win
    logits = torch.randn(3, 6, generator=torch.Generator().manual_seed(3)); loss, aux = sm.simple_loss(dict(predicted_trajectory=traj, logits=logits), d)
    assert aux['best'].tolist() == [4, 2, 5]
    reg = np.mean([math.sqrt(2) * 0.1, math.sqrt(2) * 0.2, math.sqrt(2) * 0.3]); ce = float(torch.nn.functional.cross_entropy(logits, torch.tensor([4, 2, 5])))
    assert abs(float(aux['l_reg']) - reg) < 1e-6 and abs(float(aux['l_cls']) - ce) < 1e-6 and abs(float(loss) - (reg + 1.0 * ce)) < 1e-6
    t2 = traj.clone(); t2[0, 0] = t2[0, 4]; _, aux2 = sm.simple_loss(dict(predicted_trajectory=t2, logits=logits), d); assert aux2['best'][0].item() == 0      # exact tie -> smallest index

@test
def t04_constant_velocity():
    d = batch(B=2); d['obj_trajs'][:, 0, :, 0] = torch.arange(21).float() * 0.5; d['obj_trajs'][:, 0, :, 1] = torch.arange(21).float() * -0.2 + 3.0     # uniform straight motion
    cv = sm.constant_velocity(d); k = torch.arange(1, 31).float()
    assert cv.shape == (2, 30, 2) and torch.allclose(cv[0, :, 0], 10.0 + 0.5 * k, atol=1e-5) and torch.allclose(cv[0, :, 1], -1.0 - 0.2 * k, atol=1e-5)
    d['obj_trajs'][:, 0, :, 0] = 1.25; d['obj_trajs'][:, 0, :, 1] = -4.0; cv = sm.constant_velocity(d); assert torch.equal(cv[..., 0], torch.full((2, 30), 1.25)) and torch.equal(cv[..., 1], torch.full((2, 30), -4.0))    # stationary
    e = {k_: v.clone() for k_, v in d.items()}; e['obj_trajs'][..., 2:] = 123.0; assert torch.equal(sm.constant_velocity(e), cv)                                   # velocity / other fields are never read

@test
def t05_metrics_top1_tie_minade():
    gt = np.zeros((30, 2)); traj = np.zeros((6, 30, 2))
    for i in range(6): traj[i, :, 0] = i + 1.0                                                  # ADE of mode i = i+1
    assert mt.window_metrics(traj, np.array([.1, .3, .3, .1, .1, .1]), gt) == (2.0, 1.0)         # tie between modes 1 and 2 -> index 1
    assert mt.window_metrics(traj, np.array([.1, .1, .1, .1, .1, .5]), gt) == (6.0, 1.0)
    assert mt.single_traj_ade(traj[2], gt) == 3.0

@test
def t06_hierarchical_aggregation():
    rows = [dict(city='A', vehicle_day='d1', recording='r1', m=1.), dict(city='A', vehicle_day='d1', recording='r1', m=3.), dict(city='A', vehicle_day='d1', recording='r2', m=10.),
            dict(city='A', vehicle_day='d2', recording='r3', m=4.), dict(city='B', vehicle_day='d3', recording='r4', m=8.), dict(city='C', vehicle_day='d4', recording='r5', m=0.), dict(city='D', vehicle_day='d5', recording='r6', m=2.)]
    # by hand: r1=2, r2=10 -> d1=6; d2=4 -> A=5; B=8; C=0; D=2 -> (5+8+0+2)/4 = 3.75 ; plain window mean would be 4.0
    v, per = mt.aggregate(rows, 'm'); assert v == 3.75 and per == dict(A=5.0, B=8.0, C=0.0, D=2.0)

@test
def t07_checkpoint_selection():
    h = lambda vals: [dict(epoch=5 * (i + 1), minADE6=v) for i, v in enumerate(vals)]
    assert mt.select_checkpoint(h([9, 9]) ) is None                                               # no comparison before epoch 15
    r = mt.select_checkpoint(h([1, 1, 1, 9, 9, 9])); assert r['selected_epoch'] == 15 and r['members'] == [5, 10, 15] and [c['epoch'] for c in r['candidates']] == [15, 20, 25, 30]
    r = mt.select_checkpoint(h([9, 9, 9, 3, 3, 3, 9])); assert r['selected_epoch'] == 30 and r['members'] == [20, 25, 30] and r['smoothed'] == 3.0     # last of the best triple
    r = mt.select_checkpoint(h([2, 2, 2, 2, 2, 2])); assert r['selected_epoch'] == 15                                                                # ties -> earlier
    r = mt.select_checkpoint(h([0, 0, 6, 0, 0, 6])); assert r['selected_epoch'] == 15 and abs(r['smoothed'] - 2.0) < 1e-12                             # epochs 5, 10 only enter as members
    r = mt.select_checkpoint(h([5, 5, 5, 1])); assert r['selected_epoch'] == 20

@test
def t08_invalid_positions_do_not_affect_simple_models():
    for wa in (True, False):
        torch.manual_seed(5); m = sm.GateSimple(wa).eval(); d = batch(seed=11); e = scramble(d)
        assert not torch.equal(d['obj_trajs'], e['obj_trajs']) and not torch.equal(d['map_polylines'], e['map_polylines'])
        with torch.no_grad(): a = m(d); b = m(e)
        assert torch.equal(a['predicted_trajectory'], b['predicted_trajectory']) and torch.equal(a['logits'], b['logits']) and torch.equal(a['predicted_probability'], b['predicted_probability'])
    ego, ag, mp = sm.extract_inputs(batch(seed=11)); RES['records']['synthetic_masked_nonzero_elements'] = dict(ego=sm.count_nonzero_invalid(ego), agents=sm.count_nonzero_invalid(ag), map=sm.count_nonzero_invalid(mp))

@test
def t09_finite_forward_backward_on_empty_and_partial_inputs():
    cases = [(a, p) for a in ['none', 'mixed'] for p in ['none', 'mixed', 'allpoints_invalid_some']]
    for wa in (True, False):
        for a, p in cases:
            torch.manual_seed(6); m = sm.GateSimple(wa); d = batch(seed=3, agents=a, polys=p); out = m(d); loss, _ = sm.simple_loss(out, d); loss.backward()
            assert torch.isfinite(out['predicted_trajectory']).all() and torch.isfinite(out['predicted_probability']).all() and torch.isfinite(loss), (wa, a, p)
            assert all(q.grad is not None and torch.isfinite(q.grad).all() for q in m.parameters()), (wa, a, p)

def autobot_records():
    """RECORD ONLY."""
    rec = {}
    try:
        R = Path('/root/autodl-tmp/autobot_cert_v1/repos')
        for n in ['unitraj.models', 'unitraj.datasets']:
            mod = types.ModuleType(n); mod.__path__ = [str(R / 'UniTraj' / n.replace('.', '/'))]; sys.modules[n] = mod
        from omegaconf import OmegaConf
        from unitraj.models.autobot.autobot import AutoBotEgo
        cfg = OmegaConf.load(HERE.parent / 'item1/adapter/config_used.yaml'); torch.manual_seed(20261013); model = AutoBotEgo(cfg)
        try: model.configure_optimizers(); rec['configure_optimizers'] = 'ok'
        except Exception as e: rec['configure_optimizers'] = type(e).__name__ + ': ' + str(e)[:200]
        model.eval(); d = batch(seed=11); e = scramble(d)
        with torch.no_grad(): a, _ = model(dict(input_dict=d)); b, _ = model(dict(input_dict=e))
        rec['invalid_xy_changes_output'] = dict(trajectory_changed=not torch.equal(a['predicted_trajectory'], b['predicted_trajectory']), probability_changed=not torch.equal(a['predicted_probability'], b['predicted_probability']),
                                                max_abs_traj_diff=float((a['predicted_trajectory'][..., :2] - b['predicted_trajectory'][..., :2]).abs().max()))
        fin = {}
        for ag in ['none', 'mixed']:
            for p in ['none', 'mixed', 'allpoints_invalid_some']:
                model.train(); model.zero_grad(); d = batch(seed=3, agents=ag, polys=p)
                try:
                    out, loss = model(dict(input_dict=d)); loss.backward()
                    fin[f'agents={ag},polylines={p}'] = dict(output_finite=bool(torch.isfinite(out['predicted_trajectory']).all() and torch.isfinite(out['predicted_probability']).all()), loss_finite=bool(torch.isfinite(loss)),
                                                             grads_finite=bool(all(torch.isfinite(q.grad).all() for q in model.parameters() if q.grad is not None)))
                except Exception as ex: fin[f'agents={ag},polylines={p}'] = dict(error=type(ex).__name__ + ': ' + str(ex)[:160])
        rec['finiteness'] = fin
    except Exception as e: rec['error'] = type(e).__name__ + ': ' + str(e)[:300]
    RES['records']['autobot_record_only'] = rec
autobot_records()
RES['passed'] = sum(t['passed'] for t in RES['tests']); RES['failed'] = sum(not t['passed'] for t in RES['tests']); RES['torch'] = torch.__version__
(HERE / 'test_results.json').write_text(json.dumps(RES, indent=1)); print(json.dumps(RES)[:4000])
