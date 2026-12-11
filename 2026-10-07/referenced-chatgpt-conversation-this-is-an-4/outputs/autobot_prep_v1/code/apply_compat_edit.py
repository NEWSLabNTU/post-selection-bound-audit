"""Text edits that introduce the version-compatibility adaptation (run once, in the autobot_prep_v1 directory). The files before the
edit are kept as *.before_compat.py; the diff is saved next to them."""
from pathlib import Path
def sub(p, pairs):
    s = Path(p).read_text(encoding='utf-8')
    for a, b in pairs:
        assert s.count(a) == 1, (p, a[:60], s.count(a)); s = s.replace(a, b)
    Path(p).write_bytes(s.encode('utf-8'))
sub('impl/train_wrapper.py', [
 ("import simple_models as sm, metrics as mt\n", "import simple_models as sm, metrics as mt, autobot_optim_compat as oc\n"),
 ("""        model = AutoBotEgo(cfg); opt = torch.optim.Adam(model.parameters(), lr=cfg['learning_rate'], eps=0.0001)       # autobot.py:387, rebuilt (configure_optimizers passes verbose=True, absent in torch 2.7.1)
    else:
        model = sm.GateSimple(with_agents=(a.model == 'gate')); assert sum(p.numel() for p in model.parameters()) == sm.expected_param_count(a.model == 'gate')
        opt = torch.optim.Adam(model.parameters(), lr=a.lr)
    sched = torch.optim.lr_scheduler.MultiStepLR(opt, milestones=list(cfg['learning_rate_sched']), gamma=0.5)
""", """        model = AutoBotEgo(cfg)
    else:
        model = sm.GateSimple(with_agents=(a.model == 'gate')); assert sum(p.numel() for p in model.parameters()) == sm.expected_param_count(a.model == 'gate')
"""),
 ("""    dev = torch.device('cuda:0'); model.to(dev); model.train()
""", """    dev = torch.device('cuda:0'); model.to(dev); model.train()
    # optimizer / scheduler: built after the model is on the device (Lightning: model_to_device, then setup_optimizers)
    if a.model == 'autobot':
        ret, compat = oc.configure_optimizers_compat(model)                                         # ORIGINAL AutoBotEgo.configure_optimizers; only `verbose` is dropped for that one call
        opts, sc = oc.lightning_schedule(ret); assert len(opts) == 1 and len(sc) == 1 and not sc[0].reduce_on_plateau
        opt = opts[0]; sched = sc[0].scheduler; interval = sc[0].interval; frequency = sc[0].frequency  # as pl.Trainer derives them from [optimizer], [scheduler]
        assert type(opt) is torch.optim.Adam and type(sched) is torch.optim.lr_scheduler.MultiStepLR and sched.optimizer is opt
        assert len(opt.param_groups) == 1 and all(x is y for x, y in zip(opt.param_groups[0]['params'], model.parameters())) and len(opt.param_groups[0]['params']) == len(list(model.parameters()))
    else:
        compat = None; opt = torch.optim.Adam(model.parameters(), lr=a.lr); sched = torch.optim.lr_scheduler.MultiStepLR(opt, milestones=list(cfg['learning_rate_sched']), gamma=0.5); interval = 'epoch'; frequency = 1
    assert interval == 'epoch'; optim_desc = oc.describe(opt, sched, interval, frequency)
"""),
 ("""        set_rng_state(ck['rng'])                                                                    # last: exact generator states of the epoch boundary
""", """        set_rng_state(ck['rng'])                                                                    # last: exact generator states of the epoch boundary
    resume_state = dict(optim=oc.describe(opt, sched, interval, frequency), lr=[g['lr'] for g in opt.param_groups], scheduler_last_epoch=int(sched.last_epoch), scheduler_step_count=int(sched._step_count), epoch=epoch, global_step=step) if a.resume else None
"""),
 ("""config_diff_vs_cert=diff, resumed_from_epoch=(epoch if a.resume else None),
""", """config_diff_vs_cert=diff, resumed_from_epoch=(epoch if a.resume else None),
                optim=(json.loads((run / 'run_meta.json').read_text())['optim'] if a.resume else optim_desc), optim_compat=compat, resume_state=resume_state,
"""),
 ("""        sched.step(); epoch += 1
        with (run / 'steps.jsonl').open('a') as f: [f.write(json.dumps(r) + '\\n') for r in recs]
""", """        # Lightning steps an interval="epoch" scheduler right after the last training batch of the epoch, before validation (training_epoch_loop.py:361-362), when (epoch index + 1) % frequency == 0
        if (epoch + 1) % frequency == 0: sched.step()
        epoch += 1
        with (run / 'steps.jsonl').open('a') as f: [f.write(json.dumps(r) + '\\n') for r in recs]
        with (run / 'epochs.jsonl').open('a') as f: f.write(json.dumps(dict(epoch=epoch, lr_during=lr_now, lr_after_scheduler_step=[g['lr'] for g in opt.param_groups], scheduler_last_epoch=int(sched.last_epoch), scheduler_step_count=int(sched._step_count),
                                                                         param_groups=len(opt.param_groups), group_hyper=[{k: (list(v) if isinstance(v, tuple) else v) for k, v in g.items() if k != 'params'} for g in opt.param_groups])) + '\\n')
"""),
])
sub('smoke/compare_runs.py', [
 ("""    return dict(steps=steps, eval=ev, ckpts=cks, npz=npz, meta=json.loads((r / 'run_meta.json').read_text()))
""", """    eps = [json.loads(l) for l in (r / 'epochs.jsonl').read_text().splitlines() if l.strip()]
    return dict(steps=steps, eval=ev, ckpts=cks, npz=npz, epochs=eps, meta=json.loads((r / 'run_meta.json').read_text()), resume=[json.loads(p.read_text()) for p in sorted(r.glob('run_meta_resume_e*.json'))])
"""),
 ("""    # ---- evaluation records (all fields are deterministic) and per-window predictions
""", """    cmp_obj(A['epochs'], B['epochs'], 'epochs.jsonl')                                # per-epoch lr before / after the scheduler step, scheduler counters, parameter-group hyper-parameters
    # ---- evaluation records (all fields are deterministic) and per-window predictions
"""),
 ("""    ma = {k: v for k, v in A['meta'].items() if k not in ('machine_fields', 'resumed_from_epoch')}; mb = {k: v for k, v in B['meta'].items() if k not in ('machine_fields', 'resumed_from_epoch')}; cmp_obj(ma, mb, 'run_meta.json')
    for p in sorted(Y.glob('run_meta_resume_e*.json')):
        mr = {k: v for k, v in json.loads(p.read_text()).items() if k not in ('machine_fields', 'resumed_from_epoch')}; cmp_obj(ma, mr, p.name)
""", """    NOCMP = ('machine_fields', 'resumed_from_epoch', 'resume_state')
    ma = {k: v for k, v in A['meta'].items() if k not in NOCMP}; mb = {k: v for k, v in B['meta'].items() if k not in NOCMP}; cmp_obj(ma, mb, 'run_meta.json')
    for p in sorted(Y.glob('run_meta_resume_e*.json')):
        mr = {k: v for k, v in json.loads(p.read_text()).items() if k not in NOCMP}; cmp_obj(ma, mr, p.name)
"""),
 ("""                  eval_windows=[e['windows'] for e in A['eval']])
""", """                  eval_windows=[e['windows'] for e in A['eval']])
    # ---- optimizer / scheduler checks (version-compatibility adaptation): parameter groups, the decay boundary at epoch 10, the state after resume
    ep = {e['epoch']: e for e in A['epochs']}; od = A['meta']['optim']; g0 = od['param_groups']
    checks['optim'] = dict(optimizer_type=od['optimizer_type'], scheduler_type=od['scheduler_type'], optimizer_defaults=od['optimizer_defaults'], milestones=od['milestones'], gamma=od['gamma'], interval=od['interval'], frequency=od['frequency'],
                           param_groups=len(g0), group_tensors=[g['tensors'] for g in g0], group_elements=[g['elements'] for g in g0], all_parameters_in_groups=sum(g['elements'] for g in g0) == A['meta']['parameters'], compat=A['meta'].get('optim_compat'),
                           param_groups_constant_over_epochs=all(e['param_groups'] == len(g0) for e in A['epochs']),
                           lr_epochs_1_to_10_equal_initial=all(ep[e]['lr_during'] == [lr0] for e in range(1, 11)), lr_after_step_of_epoch_9=ep[9]['lr_after_scheduler_step'], lr_after_step_of_epoch_10=ep[10]['lr_after_scheduler_step'],
                           lr_during_epoch_11=ep[11]['lr_during'], decay_boundary_ok=(ep[9]['lr_after_scheduler_step'] == [lr0] and ep[10]['lr_during'] == [lr0] and ep[10]['lr_after_scheduler_step'] == [lr0 * 0.5] and ep[11]['lr_during'] == [lr0 * 0.5]),
                           scheduler_last_epoch_equals_epoch=all(e['scheduler_last_epoch'] == e['epoch'] for e in A['epochs']))
    if B['resume']:
        rs = B['resume'][0]['resume_state']; e7 = ep[rs['epoch']]
        checks['resume'] = dict(resumed_from_epoch=rs['epoch'], global_step=rs['global_step'], lr_after_load=rs['lr'], scheduler_last_epoch_after_load=rs['scheduler_last_epoch'], scheduler_step_count_after_load=rs['scheduler_step_count'],
                                equals_uninterrupted_run_at_same_epoch=(rs['lr'] == e7['lr_after_scheduler_step'] and rs['scheduler_last_epoch'] == e7['scheduler_last_epoch'] and rs['scheduler_step_count'] == e7['scheduler_step_count']
                                                                        and [g['hyper'] for g in rs['optim']['param_groups']] == e7['group_hyper'] and len(rs['optim']['param_groups']) == e7['param_groups']),
                                types_and_settings_equal=all(rs['optim'][k] == od[k] for k in ['optimizer_type', 'scheduler_type', 'optimizer_defaults', 'milestones', 'gamma', 'interval', 'frequency', 'base_lrs']),
                                group_sizes_equal=[(g['tensors'], g['elements']) for g in rs['optim']['param_groups']] == [(g['tensors'], g['elements']) for g in g0])
"""),
])
sub('tests/test_all.py', [
 ("""def autobot_records():
""", """def _autobot_stubs():
    R = Path('/root/autodl-tmp/autobot_cert_v1/repos')
    for n in ['unitraj.models', 'unitraj.datasets']:
        if n not in sys.modules: mod = types.ModuleType(n); mod.__path__ = [str(R / 'UniTraj' / n.replace('.', '/'))]; sys.modules[n] = mod

@test
def t10_autobot_optimizer_version_compat():
    \"\"\"original configure_optimizers + scoped removal of `verbose`: types, all hyper-parameters, parameter groups, milestones, gamma, update interval equal the original code's settings\"\"\"
    import inspect, autobot_optim_compat as oc
    _autobot_stubs(); from omegaconf import OmegaConf; import unitraj.models.autobot.autobot as am; from torch.optim.lr_scheduler import MultiStepLR as TM
    cfg = OmegaConf.load(HERE.parent / 'item1/adapter/config_used.yaml'); torch.manual_seed(20261013); model = am.AutoBotEgo(cfg); sig = str(inspect.signature(TM.__init__)); src = inspect.getsource(am.AutoBotEgo.configure_optimizers)
    assert "optim.Adam(self.parameters(), lr=self.config['learning_rate'], eps=0.0001)" in src and "milestones=self.config['learning_rate_sched'], gamma=0.5" in src and 'verbose=True' in src and 'return [optimizer], [scheduler]' in src
    ret, rec = oc.configure_optimizers_compat(model)
    # (2) scoped: one construction, nothing replaced afterwards, torch class untouched
    assert rec['adaptation_needed'] == ('verbose' not in sig) and rec['calls'] == 1 and rec['verbose_passed'] is True and rec['other_keywords'] == ['gamma', 'milestones'] and rec['positional_arguments'] == 1
    assert am.MultiStepLR is TM and torch.optim.lr_scheduler.MultiStepLR is TM and str(inspect.signature(TM.__init__)) == sig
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
"""),
 ("""        R = Path('/root/autodl-tmp/autobot_cert_v1/repos')
        for n in ['unitraj.models', 'unitraj.datasets']:
            mod = types.ModuleType(n); mod.__path__ = [str(R / 'UniTraj' / n.replace('.', '/'))]; sys.modules[n] = mod
        from omegaconf""", """        _autobot_stubs()
        from omegaconf"""),
 ("""        try: model.configure_optimizers(); rec['configure_optimizers'] = 'ok'
        except Exception as e: rec['configure_optimizers'] = type(e).__name__ + ': ' + str(e)[:200]
""", """        try: model.configure_optimizers(); rec['configure_optimizers_without_adaptation'] = 'ok'
        except Exception as e: rec['configure_optimizers_without_adaptation'] = type(e).__name__ + ': ' + str(e)[:200]
"""),
])
print('ok')
