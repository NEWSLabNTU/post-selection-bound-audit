import json, os, sys
b, step, rc = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/mtr08_gpu1_restart_20261219/cases/rehearsal_pc_01/previous_running', {'epoch': 1, 'batch_idx': 0, 'global_step': 0}, 0
open(b + '/launch_count', 'a').write('x')
if rc:
    sys.exit(rc)
os.makedirs(b + '/new_out/runs/r2')
open(b + '/new_out/runs/r2/step_log_rank0.jsonl', 'w').write(json.dumps(step) + '\n')
