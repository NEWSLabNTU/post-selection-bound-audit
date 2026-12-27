"""supersedes test_stop_resume_cpu_r3.py (same test; the paths of the entry and the comparator are now arguments, so it also runs on 142 with its own
Lightning 2.6.6; r3 under Lightning 2.1.4 FAILED: that version makes one loader iterator too many when it resumes, see records/test_stop_resume_03.txt).
R3 and R6 of CL1103: stop at the end of epoch 1 on request, resume, compare with the uninterrupted run.  Local, CPU, small model, real Lightning.
Real code: the formal entry's publisher, recorder, loader, trainer arguments, stop watch, budget guard, lineage, parent-chain check, RNG capture and
restore, and end states (first attempt: entry_bound_142; resume: entry_resume, as it will be on 142); the comparator is today's compare_acceptance.py.
Stand-in: the model, its data, the lab-drive copy of a checkpoint (a plain copy), the configuration.  The model consumes python, numpy and torch
randomness in the step and worker randomness (drawn from the loader generator) in the data, so a state that is not restored changes the result.
11 batches with accumulation 4, so the epoch ends on an incomplete group, as 11,029 does.  Each arm is a process of its own.
usage: python -B test_stop_resume_cpu_r4.py NEW_WORK_DIR [--first-entry DIR --resume-entry DIR --compare FILE]     (all arms, then the table; --arm NAME is internal)"""
import argparse
import hashlib
import json
import os
import random
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
AR = HERE.parents[min(4, len(HERE.parents) - 1)] / 'mtr0708_autoresume_20261212'
COMPARE = HERE.parents[min(3, len(HERE.parents) - 1)] / 'package/acceptance/tools/compare_acceptance.py'
ENTRY = {False: AR / 'entry_bound_142', True: AR / 'entry_resume'}
SEED, TARGET, SAMPLES = 20261008, 3, 22
DROPS = ('python', 'numpy', 'torch', 'loader_generator')
ARMS = ['A', 'B', 'C'] + ['C_no_' + d for d in DROPS] + ['C_shift', 'C_wrong_epoch']
resumed = lambda arm: arm.startswith('C')


class Data:
    """Fixed order; every record takes worker randomness."""

    def __init__(self, torch):
        g = torch.Generator()
        g.manual_seed(7)
        self.x = torch.randn(SAMPLES, 6, generator=g)

    def __len__(self):
        return SAMPLES

    def __getitem__(self, i):
        import torch
        return self.x[i] + 0.1 * torch.rand(6)

    def collate_fn(self, items):
        import torch
        return {'input_dict': {'x': torch.stack(items)}}


def run_arm(work, arm):
    sys.path.insert(0, str(ENTRY[resumed(arm)]))
    import numpy as np
    import pytorch_lightning as pl
    import torch
    from pytorch_lightning.callbacks import Callback, Checkpoint
    from pytorch_lightning.plugins.io import CheckpointIO
    import train_entry as te
    from train_entry import entry_budget, entry_checkpoint, entry_determinism, entry_samples, entry_stop, entry_verification, lineage_check, mtr_runtime

    class rt:
        CallbackBase, CheckpointBase, DataLoader, Subset = Callback, Checkpoint, torch.utils.data.DataLoader, torch.utils.data.Subset
    rt.CheckpointIO, rt.torch, rt.np, rt.pl = CheckpointIO, torch, np, pl

    class Net(pl.LightningModule):
        def __init__(self):
            super().__init__()
            self.net = torch.nn.Sequential(torch.nn.Linear(6, 16), torch.nn.ReLU(), torch.nn.Dropout(0.3), torch.nn.Linear(16, 1))

        def training_step(self, batch, batch_idx):
            if arm == 'B' and self.current_epoch == 0 and batch_idx == 5:
                Path(control).write_text(json.dumps(dict(me, schema=entry_stop.SCHEMA, request_id='owner-stop-1')), encoding='utf-8')
            x = batch['input_dict']['x']
            return (self.net(x) ** 2).mean() * (1 + random.random()) + float(np.random.rand()) * self.net(x).abs().mean()

        def configure_optimizers(self):
            o = torch.optim.AdamW(self.parameters(), lr=1e-2, weight_decay=0.01)
            return [o], [torch.optim.lr_scheduler.LambdaLR(o, lambda e: 0.5 ** max(0, e - 1))]

    out, run_id, branch_id = work / arm, 'run' + arm, 'b' + arm
    control, root_id = str(work / ('control_%s.json' % arm)), 'standin-' + arm
    me = {'run_identity': root_id, 'run_id': run_id, 'branch_id': branch_id}
    entry_stop.check_at_start({'control_path': control}, str(out))
    values = dict(seed=SEED, devices=1, accelerator='cpu', strategy='auto', precision='32-true', deterministic=True, benchmark=False, num_sanity_val_steps=0, profiler='none',
                  accumulate_grad_batches=4, train_batch_size=2, load_num_workers=2, train_shuffle=False, drop_last=False, pin_memory=False, gpu_allocator_limit_mib=None)
    binding = {'binding_config_sha256': '1' * 64, 'manifest_sha256': '2' * 64, 'source_sha256': '3' * 64, 'seed': SEED}
    reasons = ['有证据的基础设施中断', 'checkpoint 完整性故障', '与评分无关的入口／运行错误']
    entry_determinism.apply_mode(torch, True, False)
    entry_determinism.seed_all(SEED, torch, np, pl)
    model = Net()
    generator = torch.Generator()
    generator.manual_seed(SEED)
    tracking = entry_samples.IdentityTrackingDataset(Data(torch))
    order = [(i + 2) % SAMPLES for i in range(SAMPLES)] if arm == 'C_shift' else None   # one batch off
    loader = te.build_loader(rt, values, tracking, order, generator)

    limits = entry_budget.BudgetLimits(1 << 28, 1 << 24, 1 << 26, 1 << 24, 1 << 24, 1 << 20)
    backend = entry_budget.LocalBudgetBackend(str(out), 1 << 28, 1 << 20, str(work))
    run_dir = str(out / 'runs' / run_id)
    guard = entry_budget.BudgetGuard(limits, backend, os.path.join(run_dir, 'budget_log.jsonl'))
    files = entry_budget.ControlledFiles(str(out), guard)
    guard.open(files)
    files.make_root()
    for d in (str(out / 'runs'), run_dir, str(out / 'checkpoints')):
        files.makedirs(d)
    events = lambda row, budget='log': files.append_row(os.path.join(run_dir, 'run_events.jsonl'), row, budget=budget)
    files.write_new(os.path.join(run_dir, 'sample_manifest.jsonl'), b'{"standin": true}\n')
    lineage = str(out / 'RUN_LINEAGE.jsonl')
    origin, parents = None, []
    if resumed(arm):
        parent = work / 'B'
        view = lineage_check.load_bound_roots([{'root_id': 'standin-B', 'path': str(parent), 'lineage_sha256': lineage_check.sha256_file(str(parent / 'RUN_LINEAGE.jsonl'))}])
        last = json.loads((parent / 'runs/runB/run_end_record.json').read_bytes())['last_complete_checkpoint']
        origin = entry_checkpoint.resolve_resume(view, 'standin-B', last['checkpoint_path'], last['checkpoint_sha256'], 'runB')
        store = entry_verification.VerificationStore(str(out / 'verification_records.jsonl'), files, [str(parent)])
        verified = entry_checkpoint.verify_parent_chain(view, origin, binding, [], entry_verification.CURRENT_RULE_VERSION, store,
                                                        entry_checkpoint.recovery_state_problems(lambda p: torch.load(p, map_location='cpu', weights_only=False)))
        events(dict(verified, kind='parent_chain_verified'))
        parents = [{k: v for k, v in r.items() if k not in ('_line', '_root_id')} for r in view['rows']]
        if arm == 'C_wrong_epoch':
            origin = dict(origin, epoch=origin['epoch'] + 1)

    def plain_copy(checkpoint, ctx):     # stand-in for the lab drive
        target = out / (Path(checkpoint).name + '.replica')
        shutil.copyfile(checkpoint, target)
        return {'checkpoint_replica': str(target)}

    mtr_runtime.publish_replica = plain_copy
    drop = arm[len('C_no_'):] if arm.startswith('C_no_') else None
    if drop == 'loader_generator':
        generator = type('Keep', (), {'get_state': generator.get_state, 'set_state': lambda self, s: None})()   # the loader keeps the real, unrestored one
    elif drop:
        real = entry_checkpoint.restore_global_rng

        def partial(state, t, n, cuda):
            fresh = entry_checkpoint.capture_rng_state(t, n, generator, cuda)
            return real(dict(state, **{drop: fresh[drop]}), t, n, cuda)

        entry_checkpoint.restore_global_rng = partial
    ctx = entry_checkpoint.PublishContext(torch, np, generator, lineage, str(out / 'checkpoints'), run_id, branch_id, guard, binding, origin, events, files, root_id)
    ctx.parent_rows = parents
    files.append_row(lineage, {'kind': 'run_start', 'schema': 'cl94-run-lineage-v2', 'run_id': run_id, 'root_id': root_id, 'branch_id': branch_id, 'mode': 'resume' if origin else 'train',
                               'resume_origin': entry_checkpoint._origin_ref(origin), 'recovery_reasons': reasons, 'binding_config_sha256': binding['binding_config_sha256'],
                               'manifest_sha256': binding['manifest_sha256']})
    ctx.stop_watch = entry_stop.StopWatch({'control_path': control}, me, events, TARGET)
    plugin = entry_checkpoint.build_checkpoint_io(CheckpointIO, torch, limits.save_hard_limit_bytes, entry_checkpoint.recheck_callback(guard))
    recorder, publisher = te.build_recorder(rt, ctx, values, run_dir, files), entry_checkpoint.build_publisher(Checkpoint, ctx)
    trainer = pl.Trainer(**dict(te.build_trainer_kwargs(rt, values, [recorder, publisher], plugin, TARGET, run_dir), gradient_clip_val=1000.0, enable_progress_bar=False,
                                enable_model_summary=False))
    events(dict(te.check_built_trainer(trainer, values, publisher)[0], kind='trainer_resolved'))
    te.run_fit(trainer, model, loader, origin['checkpoint_path'] if origin else None)
    r = te._formal_end(values, files, guard, {'settled': False}, events, ctx, lineage, run_id, branch_id, root_id, run_dir, TARGET)
    print('ARM_END ' + json.dumps({'arm': arm, 'status': r['status'], 'completed': r['completed_epochs'], 'lightning': pl.__version__, 'torch': torch.__version__}))


def judge(work):
    sys.path.insert(0, str(ENTRY[True]))
    import numpy as np
    import torch
    from mtr_runtime import component_digests
    rows = lambda p: [json.loads(x) for x in Path(p).read_text(encoding='utf-8').splitlines()]
    ck = lambda arm, e: torch.load(next((work / arm / 'checkpoints').glob('epoch=%03d-*.ckpt' % e)), map_location='cpu', weights_only=False)
    log = lambda arm, name: rows(next((work / arm / 'runs').glob('*/' + name)))
    table = {}
    a, b = ck('A', 1), ck('B', 1)
    other = sorted(k for k in a if k != 'cl89_meta' and component_digests(dict.fromkeys(('optimizer_states', 'lr_schedulers', 'cl89_rng', 'epoch', 'global_step'), 0, ) | {'state_dict': a[k]}, torch, np)
                   != component_digests(dict.fromkeys(('optimizer_states', 'lr_schedulers', 'cl89_rng', 'epoch', 'global_step'), 0) | {'state_dict': b[k]}, torch, np) if k in ('loops', 'callbacks', 'state_dict', 'epoch', 'global_step'))
    end = json.loads((work / 'B/runs/runB/run_end_record.json').read_bytes())
    table['B stopped by the request after epoch 1'] = (end['terminal_state'], end['completed_epochs'], end['controlled_stop']['effective']) == ('controlled_stopped', 1, True)
    table['epoch-1 checkpoint of B equals that of A'] = component_digests(a, torch, np) == component_digests(b, torch, np) and not other and sorted(a) == sorted(b)
    table['epoch-1 steps of B equal those of A'] = log('B', 'step_log_rank0.jsonl') == [r for r in log('A', 'step_log_rank0.jsonl') if r['epoch'] == 1]
    first = log('C', 'exposure_rank0.jsonl')[0]
    table['first batch after the resume is batch 0 of epoch 2, first samples of the order'] = (first['epoch'], first['batch_idx'], first['indices'], first['global_step']) == (2, 0, [0, 1], 3)
    reports = {}
    for arm in ARMS[2:]:
        if not (work / arm / 'DONE').is_file():
            reports[arm] = {'result': 'REFUSED', 'why': (work / (arm + '.err')).read_text(encoding='utf-8', errors='replace').strip().splitlines()[-1][:200]}
            continue
        got = []
        for e in (2, 3):
            p = subprocess.run([sys.executable, '-B', str(COMPARE), 'resume', str(work / 'A'), str(work / arm), '--epoch', str(e)], capture_output=True, text=True,
                               env=dict(os.environ, PYTHONPATH=str(ENTRY[True])))
            got.append(json.loads(p.stdout.splitlines()[-1]) if p.stdout.strip() else {'result': 'ERROR', 'why': p.stderr[-300:]})
        reports[arm] = {'result': 'PASS' if all(g['result'] == 'PASS' for g in got) else 'FAIL', 'fields_differ': len(got[-1].get('checkpoint_fields_differ', [])),
                        'first_different_step': got[-1].get('first_different_step_row'), 'first_different_samples': got[-1].get('first_different_exposure_row')}
    table['C (stop, then resume) equals A in epochs 2 and 3'] = reports['C']['result'] == 'PASS'
    for arm in ARMS[3:]:
        table['%s is told apart' % arm] = reports[arm]['result'] in ('FAIL', 'REFUSED')
    for arm, r in reports.items():
        print('COMPARE %-22s %s' % (arm, json.dumps(r, sort_keys=True)))
    for name, ok in table.items():
        print('%s  %s' % ('PASS' if ok else 'FAIL', name))
    print('RESULT: %s (%d rows)' % ('PASS' if all(table.values()) else 'FAIL', len(table)))
    return not all(table.values())


def main():
    global COMPARE
    ap = argparse.ArgumentParser()
    ap.add_argument('work', type=Path)
    ap.add_argument('--arm')
    ap.add_argument('--first-entry', type=Path, default=ENTRY[False])
    ap.add_argument('--resume-entry', type=Path, default=ENTRY[True])
    ap.add_argument('--compare', type=Path, default=COMPARE)
    a = ap.parse_args()
    ENTRY.update({False: a.first_entry, True: a.resume_entry})
    COMPARE = a.compare
    work = a.work.resolve()
    if a.arm:
        run_arm(work, a.arm)
        (work / a.arm / 'DONE').write_text('')
        return 0
    work.mkdir(parents=True)
    for arm in ARMS:
        env = dict(os.environ, PYTHONHASHSEED=str(SEED), CUBLAS_WORKSPACE_CONFIG=':4096:8', OMP_NUM_THREADS='1', CUDA_VISIBLE_DEVICES='', PYTHONIOENCODING='utf-8')
        with open(work / (arm + '.out'), 'w') as o, open(work / (arm + '.err'), 'w') as e:
            rc = subprocess.run([sys.executable, '-B', str(HERE), str(work), '--arm', arm, '--first-entry', str(a.first_entry), '--resume-entry', str(a.resume_entry)], stdout=o, stderr=e, env=env, timeout=900).returncode
        print('ARM %-20s rc %d %s' % (arm, rc, ' '.join(x for x in (work / (arm + '.out')).read_text().splitlines() if x.startswith('ARM_END'))), flush=True)
        if rc and arm in ('A', 'B', 'C'):
            print((work / (arm + '.err')).read_text(encoding='utf-8', errors='replace')[-2500:])
            print('RESULT: FAIL (arm %s did not finish)' % arm)
            return 1
    return judge(work)


if __name__ == '__main__':
    sys.exit(main())
