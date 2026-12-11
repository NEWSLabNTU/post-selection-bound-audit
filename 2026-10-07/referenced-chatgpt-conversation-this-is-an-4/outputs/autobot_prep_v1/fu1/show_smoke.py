"""print a summary of the smoke_v2 comparisons and timing (no validation metric values are printed)"""
import json
from pathlib import Path
S = Path(__file__).resolve().parent.parent / 'smoke_v2'
allok = True
for m in ('autobot', 'gate', 'noagent'):
    for y in ('C', 'B'):
        d = json.loads((S / f'compare/{m}_A_vs_{y}.json').read_text()); f = d['functional_checks_run_X']; o = d['order_checks']
        ok = d['all_finite'] and d['bitwise_identical'] and d['differences'] == 0 and d['order_checks_ok'] and f['code_identical_in_all_processes_of_both_runs']
        allok = allok and ok
        print(m, 'A vs', y, 'finite', d['all_finite'], 'bitwise', d['bitwise_identical'], 'diffs', d['differences'], 'first', d['first_difference'], 'order_ok', d['order_checks_ok'], 'code_same', f['code_identical_in_all_processes_of_both_runs'], f['processes_checked'])
        print('   finiteness', {k: all(v.values()) for k, v in d['finiteness'].items()})
        print('   order X', {k: v for k, v in o['X'].items() if k != 'sampler'}); print('   order Y ok', o['Y']['ok'], 'Y==X', o['Y_order_equals_X_every_epoch'], 'after resume', o.get('Y_order_after_resume_equals_X'), o.get('resumed_from_epoch'), o.get('checkpoint_sampler_state_at_resume'))
        if y == 'C':
            print('   functional', {k: f[k] for k in ('steps', 'epochs', 'params_updated_every_step', 'steps_clipped', 'post_clip_norm_le_5_every_step', 'clipped_steps_post_norm_equals_5', 'unclipped_steps_norm_unchanged', 'one_lr_per_epoch', 'lr_schedule_ok', 'eval_epochs', 'eval_mode_and_batch1', 'train_mode_restored', 'eval_does_not_change_params', 'eval_windows', 'selected_epoch')})
            print('   lr', f['lr_by_epoch']); op = f['optim']; print('   optim', {k: op[k] for k in op if k not in ('optimizer_defaults',)})
            print('   code', f['code_sha256_at_start'])
        else:
            r = f.get('resume'); print('   resume', {k: v for k, v in r.items() if k != 'restore_checks_in_resumed_process'}); print('   restore', r['restore_checks_in_resumed_process'])
    for r in ('A', 'C'):
        t = json.loads((S / f'runs/{m}_{r}/timing.json').read_text()); ne = sorted(e['seconds'] for e in t['epochs'] if not e['evaluated']); ev = sorted(e['seconds'] for e in t['epochs'] if e['evaluated'])
        print('   timing', m, r, 'peak MiB', round(t['peak_gpu_MiB']), 'epoch median s', round(ne[len(ne) // 2], 3), 'eval epoch median s', round(ev[len(ev) // 2], 3), 'total s', round(t['total_seconds'], 1))
    meta = json.loads((S / f'runs/{m}_A/run_meta.json').read_text()); print('   meta', meta['loader'], meta['numeric_state_at_train_start'], meta['read_chain']['train_keys'], meta['read_chain']['val_keys'], meta['train_samples'], meta['val_windows'], meta['batch_size'], meta['steps_per_epoch'], meta['lr'])
print('ALL_OK', allok)
