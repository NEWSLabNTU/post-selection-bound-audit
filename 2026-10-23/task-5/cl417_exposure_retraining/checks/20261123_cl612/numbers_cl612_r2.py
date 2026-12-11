"""r2 (supersedes numbers_cl612.py, which stays with its record numbers_01): one change, the payloads are read from packages/out_r3 (the
packages of revision r3).

CL612 section 4: the GPU memory, time and disk need of one formal run with recording, and the budget headroom of its last save, derived
only from saved records and the generated payload; nothing typed in.  Read-only.

Sources: CL587 output (checks/20261123_cl587/records/send_01/mx.stdout.txt: nvidia-smi block, v1's file sizes and lines, checkpoint bytes);
poll4 ticks 1 and 80 (checks/20261123_cl534/part5/poll4/frozen/records/poll4_run_01); the v3 payload (packages/out/.../job_payload.json:
budget fields, epochs, samples, batch).

usage: python -I -B numbers_cl612.py"""
import datetime, json, re

C = 'D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/'
OUT = open(C + '20261123_cl587/records/send_01/mx.stdout.txt', encoding='utf-8').read()
P = C + '20261123_cl534/part5/poll4/frozen/records/poll4_run_01/'
PAY = json.load(open(C + '20261123_cl612/packages/out_r3/241/00000000_04_00.0/cl417-mx-s20261007-v3/job_payload.json', encoding='utf-8'))  # r2
PAY_MY = json.load(open(C + '20261123_cl612/packages/out_r3/241/00000000_04_00.0/cl417-my-s20261007-v3/job_payload.json', encoding='utf-8'))  # r2
com = PAY['common']


def tick(name):
    t = open(P + name, encoding='utf-8').read()
    return (datetime.datetime.fromisoformat(re.search(r'^time=(\S+)$', t, re.M).group(1)), int(re.search(r'^steps=(\d+)$', t, re.M).group(1)))


a, b = tick('tick_00001.txt'), tick('tick_00080.txt')
rate = (b[1] - a[1]) / ((b[0] - a[0]).total_seconds() / 3600)
per_epoch = int(re.search(r'^A_CKPT\|v2\|cl417-mx-s20261007-v2\|epoch 1\|global_step (\d+)\|', OUT, re.M).group(1))
epochs = PAY['target_epochs']
batch = PAY['batch']
my_steps = -(-PAY_MY['samples'] // batch)  # drop_last false
print('TIME rate %.1f steps/h (poll4 ticks 1->80); M_X %d steps/epoch x %d epochs = %d steps = %.1f h; M_Y %d samples / batch %d = %d steps/epoch -> %.1f h' % (
    rate, per_epoch, epochs, per_epoch * epochs, per_epoch * epochs / rate, PAY_MY['samples'], batch, my_steps, my_steps * epochs / rate))
g1 = re.search(r'\|\s+1  NVIDIA[^\n]*\n\|[^|]*\|\s+(\d+)MiB /\s+(\d+)MiB', OUT)
proc = int(re.search(r'^\|\s+1\s+N/A\s+N/A\s+3012027\s+C\s+\S+\s+(\d+)MiB', OUT, re.M).group(1))
print('GPU M_X v2 process on GPU1 %d MiB at 11-23 18:45:43 (CL587 nvidia-smi); the revision adds no GPU allocation by design, measured in the run '
      '(I8_ALLOC); job start gate %d MiB free' % (proc, PAY['corun']['min_free_mib']))
ck = int(re.search(r'^B_CK_SIZES\|E5\|v1-v2\|epoch 1\|observed=a_bytes (\d+)', OUT, re.M).group(1))
rows = {}
for fn in ('step_log_rank0.jsonl', 'exposure_rank0.jsonl', 'sample_manifest.jsonl', 'run_events.jsonl'):
    m = re.search(r'^A_FILE\|v1\|cl417-mx-s20261007-v1\|\w+\|%s\|observed=bytes (\d+) complete_lines (\d+)' % re.escape(fn), OUT, re.M)
    rows[fn] = (int(m.group(1)), int(m.group(2)))
steps_total = per_epoch * epochs
logs = sum(rows[fn][0] * steps_total / rows[fn][1] for fn in ('step_log_rank0.jsonl', 'exposure_rank0.jsonl'))
manifest = rows['sample_manifest.jsonl'][0]
state_est, state_bound = ck / 3.0, ck
print('DISK per formal run: %d checkpoints x %d = %d; step + exposure logs %.0f (v1 bytes per row x %d rows); sample manifest %d; '
      'initial state file about %.0f (checkpoint / 3: parameters, against parameters + two Adam moments), at most %d; record JSON tens of KB' % (
          epochs, ck, epochs * ck, logs, steps_total, manifest, state_est, state_bound))
total = epochs * ck + logs + manifest + state_bound
print('DISK total per formal run, with the state file at its bound: %.2f GB (decimal); timing log and events not counted (small)' % (total / 1e9))
R = com['budget_reservation_bytes'] if 'budget_reservation_bytes' in com else PAY['runs'][0]['reservation']
L, Cc, F, V, S = (com['budget_log_reserve_bytes'], com['budget_recovery_copy_reserve_bytes'], com['budget_failure_retention_reserve_bytes'],
                  com['budget_verification_reserve_bytes'], com['budget_save_hard_limit_bytes'])
remaining = R - (epochs - 1) * ck - state_bound - L - Cc - F - V
print('BUDGET last save (epoch %d) before_save: remaining = R %d - %d earlier checkpoints x %d - state file %d - reserves (log %d + recovery %d + failure %d + '
      'verification %d) = %d; needed 2 x save limit = %d; headroom %d (logs are charged to the log reserve, so they cancel out of remaining)' % (
          epochs, R, epochs - 1, ck, state_bound, L, Cc, F, V, remaining, 2 * S, remaining - 2 * S))
print('BUDGET log reserve %d against step + exposure logs %.0f: %s' % (L, logs, 'enough' if logs < L else 'NOT ENOUGH'))
