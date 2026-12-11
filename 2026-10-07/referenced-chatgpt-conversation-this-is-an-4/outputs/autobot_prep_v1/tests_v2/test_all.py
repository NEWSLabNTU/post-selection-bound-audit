"""Item 9: unit tests on synthetic data (CPU). Run: CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled python -B test_all.py
AutoBot is exercised for RECORD ONLY (never a pass/fail criterion; the native model is not modified)."""
import os, sys
sys.dont_write_bytecode = True
assert os.environ.get('CUDA_VISIBLE_DEVICES') == '' and os.environ.get('PYTHONDONTWRITEBYTECODE') == '1'
import json, math, types, traceback
from pathlib import Path
import numpy as np, torch
torch.set_num_threads(2)
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / 'impl_v2'))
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
CATS = ('agent_whole', 'agent_frame', 'poly_whole', 'poly_point')
def invalid_regions(d):
    """the four kinds of mask == 0 positions: whole invalid agents, invalid frames of otherwise valid agents, whole invalid polylines, invalid points inside valid polylines"""
    om, mm = d['obj_trajs_mask'], d['map_polylines_mask']; aw = (~om.any(-1, keepdim=True)).expand_as(om); pw = (~mm.any(-1, keepdim=True)).expand_as(mm)
    return dict(agent_whole=aw, agent_frame=~om & ~aw, poly_whole=pw, poly_point=~mm & ~pw)
def scramble(d, seed=7, cats=CATS):
    """change x, y at mask == 0 positions of the chosen kinds; returns the changed copy and the number of positions changed per kind"""
    g = torch.Generator().manual_seed(seed); e = {k: v.clone() for k, v in d.items()}; reg = invalid_regions(d)
    sa = torch.zeros_like(d['obj_trajs_mask']); sm_ = torch.zeros_like(d['map_polylines_mask'])
    for c in cats:
        if c.startswith('agent'): sa |= reg[c]
        else: sm_ |= reg[c]
    assert not (sa & d['obj_trajs_mask']).any() and not (sm_ & d['map_polylines_mask']).any()                                  # only mask == 0 positions are touched
    n1 = torch.randn(e['obj_trajs'][..., :2].shape, generator=g) * 50 + 100; e['obj_trajs'][..., :2] = torch.where(sa.unsqueeze(-1), n1, e['obj_trajs'][..., :2])
    n2 = torch.randn(e['map_polylines'][..., :2].shape, generator=g) * 50 + 100; e['map_polylines'][..., :2] = torch.where(sm_.unsqueeze(-1), n2, e['map_polylines'][..., :2])
    return e, {c: int(reg[c].sum()) for c in cats}
def bits_equal(a, b): return a.dtype == b.dtype and a.shape == b.shape and a.detach().numpy().tobytes() == b.detach().numpy().tobytes()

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
    """item 9(5): x, y changed at mask == 0 positions -- each kind alone and all together -- outputs of both simple models bit-for-bit unchanged (bytes compared, not ==)"""
    log = []
    for wa in (True, False):
        for seed in (11, 12, 13):
            torch.manual_seed(5); m = sm.GateSimple(wa).eval(); d = batch(seed=seed)
            with torch.no_grad(): a = m(d)
            for cats in [(c,) for c in CATS] + [CATS]:
                e, n = scramble(d, seed=7 + seed, cats=cats); assert all(v > 0 for v in n.values()), (cats, n)                    # the kind really occurs in the synthetic input
                assert all(torch.equal(d[k], e[k]) for k in d if k not in ('obj_trajs', 'map_polylines')) and torch.equal(d['obj_trajs'][..., 2:], e['obj_trajs'][..., 2:]) and torch.equal(d['map_polylines'][..., 2:], e['map_polylines'][..., 2:])
                reg = invalid_regions(d)
                for c in cats:                                                                                                    # every chosen position really received a different x and y
                    src, dst = (d['obj_trajs'], e['obj_trajs']) if c.startswith('agent') else (d['map_polylines'], e['map_polylines']); assert bool((src[..., :2][reg[c]] != dst[..., :2][reg[c]]).all()), c
                with torch.no_grad(): b = m(e)
                assert bits_equal(a['predicted_trajectory'], b['predicted_trajectory']) and bits_equal(a['logits'], b['logits']) and bits_equal(a['predicted_probability'], b['predicted_probability']), (wa, seed, cats)
                log.append(dict(model='gate' if wa else 'noagent', seed=seed, changed_kinds=list(cats), positions_changed=n, outputs_bitwise_unchanged=True))
    RES['records']['invalid_position_cases'] = log
    ego, ag, mp = sm.extract_inputs(batch(seed=11)); RES['records']['synthetic_masked_nonzero_elements'] = dict(ego=sm.count_nonzero_invalid(ego), agents=sm.count_nonzero_invalid(ag), map=sm.count_nonzero_invalid(mp))

@test
def t09_finite_forward_backward_on_empty_and_partial_inputs():
    """item 9(6): no valid agent / no valid polyline / valid polylines with invalid points / polylines with every point invalid, and their combinations: one forward + backward, everything finite"""
    cases = [(a, p) for a in ['none', 'mixed'] for p in ['none', 'mixed', 'allpoints_invalid_some']]; log = []
    for wa in (True, False):
        for a, p in cases:
            torch.manual_seed(6); m = sm.GateSimple(wa); d = batch(seed=3, agents=a, polys=p); om = d['obj_trajs_mask'][:, 1:]; mm = d['map_polylines_mask']; pv = mm.any(-1)
            prop = dict(no_valid_agent=not bool(om.any()), some_agent_slots_fully_invalid=bool((~om.any(-1)).any()), no_valid_polyline=not bool(mm.any()), polylines_with_every_point_invalid=int((~pv).sum()),
                        valid_polylines_containing_invalid_points=int((pv & ~mm.all(-1)).sum()), valid_polylines=int(pv.sum()))
            assert prop['no_valid_agent'] == (a == 'none') and prop['no_valid_polyline'] == (p == 'none')                               # the case is what its name says
            if p != 'none': assert prop['polylines_with_every_point_invalid'] > 0 and prop['valid_polylines_containing_invalid_points'] > 0 and prop['valid_polylines'] > 0
            out = m(d); loss, _ = sm.simple_loss(out, d); loss.backward()
            assert torch.isfinite(out['predicted_trajectory']).all() and torch.isfinite(out['predicted_probability']).all() and torch.isfinite(out['logits']).all() and torch.isfinite(loss), (wa, a, p)
            assert all(q.grad is not None and torch.isfinite(q.grad).all() for q in m.parameters()), (wa, a, p)
            log.append(dict(model='gate' if wa else 'noagent', agents=a, polylines=p, **prop, parameters_with_gradient=sum(q.grad is not None for q in m.parameters()), parameter_tensors=len(list(m.parameters())), all_finite=True))
    RES['records']['finiteness_cases'] = log

def _autobot_stubs():
    R = Path('/root/autodl-tmp/autobot_cert_v1/repos')
    for n in ['unitraj.models', 'unitraj.datasets']:
        if n not in sys.modules: mod = types.ModuleType(n); mod.__path__ = [str(R / 'UniTraj' / n.replace('.', '/'))]; sys.modules[n] = mod

@test
def t10_autobot_optimizer_version_compat():
    """original configure_optimizers + scoped removal of `verbose`: types, all hyper-parameters, parameter groups, milestones, gamma, update interval equal the original code's settings"""
    import inspect, autobot_optim_compat as oc
    _autobot_stubs(); from omegaconf import OmegaConf; import unitraj.models.autobot.autobot as am; from torch.optim.lr_scheduler import MultiStepLR as TM
    cfg = OmegaConf.load(HERE.parent / 'item1/adapter/config_used.yaml'); torch.manual_seed(20261013); model = am.AutoBotEgo(cfg); sig = str(inspect.signature(TM.__init__)); src = inspect.getsource(am.AutoBotEgo.configure_optimizers)
    assert "optim.Adam(self.parameters(), lr=self.config['learning_rate'], eps=0.0001)" in src and "milestones=self.config['learning_rate_sched'], gamma=0.5" in src and 'verbose=True' in src and 'return [optimizer], [scheduler]' in src
    ret, rec = oc.configure_optimizers_compat(model)
    # (2) scoped: one construction, nothing replaced afterwards, torch class untouched
    assert rec['adaptation_needed'] == ('verbose' not in sig) and rec['calls'] == 1 and rec['verbose_passed'] is True and rec['other_keywords'] == ['gamma', 'milestones'] and rec['positional_arguments'] == 1
    assert am.MultiStepLR is TM and torch.optim.lr_scheduler.MultiStepLR is TM and str(inspect.signature(TM.__init__)) == sig
    still = {}                                                                                                                       # nothing stays replaced: both the torch class and the original function behave as before the adaptation
    for name, call in [('torch_MultiStepLR_with_verbose', lambda: TM(torch.optim.Adam(model.parameters(), lr=1e-3), milestones=[1], gamma=0.5, verbose=True)), ('original_configure_optimizers', lambda: model.configure_optimizers())]:
        try: call(); still[name] = 'ok'
        except TypeError as ex: still[name] = 'TypeError: ' + str(ex)
    assert all(('verbose' in v) == rec['adaptation_needed'] for v in still.values()), still; RES['records']['after_adaptation_unadapted_calls'] = still
    # (3) return structure of the original function
    assert type(ret) is tuple and len(ret) == 2 and type(ret[0]) is list and type(ret[1]) is list and len(ret[0]) == 1 and len(ret[1]) == 1
    opt, sch = ret[0][0], ret[1][0]; assert type(opt) is torch.optim.Adam and type(sch) is TM and sch.optimizer is opt
    # reference built literally as the original lines are written, minus `verbose`
    ref = torch.optim.Adam(model.parameters(), lr=cfg['learning_rate'], eps=0.0001); rsch = TM(ref, milestones=cfg['learning_rate_sched'], gamma=0.5)
    assert opt.defaults == ref.defaults and opt.defaults['lr'] == 0.00075 and opt.defaults['eps'] == 0.0001 and tuple(opt.defaults['betas']) == (0.9, 0.999) and opt.defaults['weight_decay'] == 0 and opt.defaults['amsgrad'] is False
    mp = list(model.parameters()); assert len(opt.param_groups) == 1 == len(ref.param_groups); g = opt.param_groups[0]; assert len(g['params']) == len(mp) and all(x is y for x, y in zip(g['params'], mp))
    hyper = lambda grp: {k: v for k, v in grp.items() if k != 'params'}; assert hyper(g) == hyper(ref.param_groups[0]) and g['initial_lr'] == 0.00075
    assert sorted(sch.milestones.elements()) == [10, 20, 30, 40, 50] and sch.gamma == 0.5 and sch.base_lrs == [0.00075] and sch.last_epoch == 0 and sch.state_dict() == rsch.state_dict()
    # update interval as pl.Trainer derives it from this return value
    opts, sc = oc.lightning_schedule(ret); assert len(opts) == 1 and opts[0] is opt and len(sc) == 1 and sc[0].scheduler is sch and sc[0].interval == 'epoch' and sc[0].frequency == 1 and sc[0].reduce_on_plateau is False and sc[0].monitor is None
    desc = oc.describe(opt, sch, sc[0].interval, sc[0].frequency); lrs = []
    for _ in range(22): lrs.append(g['lr']); opt.step(); sch.step()
    assert lrs[:10] == [0.00075] * 10 and lrs[10:20] == [0.000375] * 10 and lrs[20:] == [0.0001875] * 2
    RES['records']['autobot_optimizer_compat'] = dict(record=rec, description_at_construction=desc, torch_MultiStepLR_signature=sig, lr_by_epoch_1_to_22=lrs, original_source=src)

def autobot_records():
    """RECORD ONLY."""
    rec = {}
    try:
        _autobot_stubs()
        from omegaconf import OmegaConf
        from unitraj.models.autobot.autobot import AutoBotEgo
        cfg = OmegaConf.load(HERE.parent / 'item1/adapter/config_used.yaml'); torch.manual_seed(20261013); model = AutoBotEgo(cfg)
        try: model.configure_optimizers(); rec['configure_optimizers_without_adaptation'] = 'ok'
        except Exception as e: rec['configure_optimizers_without_adaptation'] = type(e).__name__ + ': ' + str(e)[:200]
        model.eval(); d = batch(seed=11); per = {}
        with torch.no_grad(): a, _ = model(dict(input_dict=d))
        for cats in [(c,) for c in CATS] + [CATS]:
            e, n = scramble(d, cats=cats)
            with torch.no_grad(): b, _ = model(dict(input_dict=e))
            per['+'.join(cats)] = dict(positions_changed=n, trajectory_changed=not bits_equal(a['predicted_trajectory'], b['predicted_trajectory']), probability_changed=not bits_equal(a['predicted_probability'], b['predicted_probability']))
        rec['invalid_xy_changes_output_by_kind'] = per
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
