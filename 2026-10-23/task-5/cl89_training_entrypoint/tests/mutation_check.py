#!/usr/bin/env python3
"""Do the tests bite?  Apply one deliberate fault at a time to a throwaway copy of the code and run the tests that should
catch it.  A fault no test catches is reported as SURVIVED.  The working files are never changed.

run: python -B tests/mutation_check.py WORKDIR OUT.json"""
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MUTATIONS = [
    ('lineage: crossing to resume_origin too early (skips intermediate epochs)', 'lineage_check.py',
     "ref = node['prev_same_branch'] if node['prev_same_branch'] is not None else node['resume_origin']",
     "ref = node['resume_origin'] if node['resume_origin'] is not None else node['prev_same_branch']", 'test_lineage'),
    ('lineage: final check accepts an incomplete chain', 'lineage_check.py', "    if missing:\n        problems.append('chain incomplete", "    if False:\n        problems.append('chain incomplete", 'test_lineage'),
    ('lineage: leaf change needs no registered reason', 'lineage_check.py', "if row.get('basis') != 'recovery' or row.get('reason_code') not in reasons:", "if False:", 'test_lineage'),
    ('lineage: junction epoch not checked', 'lineage_check.py', "if epoch != source['epoch'] + 1:", "if False:", 'test_lineage'),
    ('budget: peak counts one copy', 'entry_budget.py', "return 2 * self.limits.save_hard_limit_bytes", "return self.limits.save_hard_limit_bytes", 'test_samples_config_budget'),
    ('budget: global floor ignored', 'entry_budget.py', "if projected < FOUR_TB_FLOOR:", "if False:", 'test_samples_config_budget'),
    ('budget: writer does not enforce the limit', 'entry_budget.py', "if self.written + size > self.limit:", "if False:", 'test_samples_config_budget'),
    ('budget: formal backend no longer refuses', 'entry_budget.py', "raise LedgerNotClosed('ledger adapter is not closed: formal runs are refused (approval note line 31)')", "pass", 'test_samples_config_budget test_flow_standin'),
    ('config: pending allowed in formal modes', 'entry_config.py', "problems.append('field still pending a decision: %s (%s)' % (name, spec[1]))\n                continue", "continue", 'test_samples_config_budget'),
    ('config: synthetic values accepted in formal modes', 'entry_config.py', "elif fixture is not None or synthetic is not None:", "elif False:", 'test_samples_config_budget'),
    ('env: whole environment exported', 'entry_determinism.py', "    for name in ENV_WHITELIST:\n        out[name] =", "    for name in list(ENV_WHITELIST) + list(environ):\n        out[name] =", 'test_samples_config_budget'),
    ('determinism: warn_only accepted', 'entry_determinism.py', "if torch.is_deterministic_algorithms_warn_only_enabled():", "if False:", 'test_flow_standin'),
    ('samples: membership compares totals only', 'entry_samples.py', "        if missing:\n            problems.append('%s: %d missing", "        if False:\n            problems.append('%s: %d missing", 'test_samples_config_budget'),
    ('samples: duplicates tolerated', 'entry_samples.py', "repeated = [k for k, n in actual.items() if n > 1]", "repeated = []", 'test_samples_config_budget'),
    ('samples: padding omitted from the distributed rule', 'entry_samples.py', "            padded.extend(order[:total - len(padded)])", "            break", 'test_samples_config_budget'),
    ('checkpoint: loader generator not restored on resume', 'entry_checkpoint.py', "ctx.generator.set_state(rng['loader_generator'])", "pass", 'test_flow_standin'),
    ('checkpoint: global RNG not restored on resume', 'entry_checkpoint.py', "restore_global_rng(ctx.pending_rng, ctx.torch, ctx.np, _cuda_device(pl_module))", "pass", 'test_flow_standin'),
    ('checkpoint: lineage appended before publish verification', 'entry_checkpoint.py', "if lineage_check.sha256_file(final) != digest:", "if True:", 'test_flow_standin'),
    ('checkpoint: scheduler misalignment ignored', 'entry_checkpoint.py', "if config.scheduler.last_epoch != ctx.completed:", "if False:", 'test_flow_standin'),
    ('checkpoint: resume binding not checked', 'entry_checkpoint.py', "verify_resume_binding(checkpoint.get('cl89_meta'), ctx.binding)", "pass", 'test_flow_standin'),
    ('checkpoint: unregistered file accepted for resume', 'entry_checkpoint.py', "raise ResumeRefused('checkpoint %s is not registered in RUN_LINEAGE' % sha256)", "return {'checkpoint_path': checkpoint_path, 'checkpoint_sha256': sha256, 'epoch': 1, 'branch_id': 'x', 'run_id': run_id}", 'test_flow_standin'),
    ('entry: validation dataset also built', 'train_entry.py', "dataset = rt.build_dataset(cfg, val=False)", "dataset = rt.build_dataset(cfg, val=False); rt.build_dataset(cfg, val=True)", 'test_flow_standin test_static_checks'),
    ('entry: tail batch not recorded', 'train_entry.py', "if len(indices) < per_device_batch(values):", "if False:", 'test_flow_standin'),
    ('entry: exposure also counts batches that never entered a step', 'tests/standins/pytorch_lightning/__init__.py', "                self._hook('on_train_batch_start', batch, batch_idx)\n", "                self._hook('on_train_batch_start', batch, batch_idx)\n                [self._hook('on_train_batch_start', b, batch_idx) for b in it.buffer]\n", 'test_flow_standin'),
    ('entry: sanity steps left at default', 'train_entry.py', "'num_sanity_val_steps': values['num_sanity_val_steps'], ", "", 'test_flow_standin'),
    ('entry: read layout not checked', 'train_entry.py', "    check_read_layout(values)\n", "", 'test_flow_standin'),
    ('entry: shuffle trace not verified', 'train_entry.py', "    problems = entry_determinism.verify_shuffle_trace(trace.calls, expected)", "    problems = []", 'test_flow_standin'),
    ('compare: tensor bits ignored', 'compare_runs.py', "if sa[:2] == sb[:2] and sa[2] != sb[2]:", "if False:", 'test_compare'),
    ('compare: unknown type skipped', 'compare_runs.py', "out.append({'path': path, 'what': 'unsupported type, not skipped', 'type': type(a).__name__})", "pass", 'test_compare'),
    ('compare: float compared by value', 'compare_runs.py', "if struct.pack('<d', a) != struct.pack('<d', b):", "if a != b:", 'test_compare'),
    ('landlock: common parent allowed', 'landlock_shell_candidate.py', "if _is_at_or_under(root, path):", "if False:", 'test_landlock_candidate'),
]


def main(workdir, out_path):
    results = []
    env = dict(os.environ, CUDA_VISIBLE_DEVICES='', PYTHONDONTWRITEBYTECODE='1')
    for number, (label, name, old, new, tests) in enumerate(MUTATIONS):
        copy = os.path.join(workdir, 'm%02d' % number)
        shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns('evidence', '__pycache__'))
        path = os.path.join(copy, name)
        with open(path, encoding='utf-8', newline='') as handle:
            text = handle.read()
        if text.count(old) != 1:
            results.append({'label': label, 'status': 'NOT_APPLIED', 'occurrences': text.count(old)})
            shutil.rmtree(copy)
            continue
        with open(path, 'w', encoding='utf-8', newline='') as handle:
            handle.write(text.replace(old, new))
        done = subprocess.run([sys.executable, '-B', '-m', 'unittest'] + tests.split(), cwd=os.path.join(copy, 'tests'),
                              capture_output=True, text=True, encoding='utf-8', errors='replace', env=env, timeout=600)
        caught = done.returncode != 0
        failing = [line.split()[1] for line in done.stderr.splitlines() if line.startswith(('FAIL:', 'ERROR:'))]
        results.append({'label': label, 'status': 'CAUGHT' if caught else 'SURVIVED', 'failing': failing[:5]})
        shutil.rmtree(copy)
    summary = {'total': len(results), 'caught': sum(r['status'] == 'CAUGHT' for r in results),
               'survived': [r['label'] for r in results if r['status'] == 'SURVIVED'],
               'not_applied': [r['label'] for r in results if r['status'] == 'NOT_APPLIED'], 'results': results}
    with open(out_path, 'w', encoding='utf-8', newline='\n') as handle:
        json.dump(summary, handle, ensure_ascii=False, indent=1)
    return 0 if not summary['survived'] and not summary['not_applied'] else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
