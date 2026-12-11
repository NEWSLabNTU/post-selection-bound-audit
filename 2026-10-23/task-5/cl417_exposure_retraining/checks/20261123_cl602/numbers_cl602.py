"""CL602 plan, section 'memory and time' and 'disk': every number derived from saved records, nothing typed in.  Read-only.

Sources (all local, saved by earlier sends):
  poll4 ticks 1 and 80 (checks/20261123_cl534/part5/poll4/frozen/records/poll4_run_01): time, M_X v2 steps, GPU 1 used MiB
  CL587 output (checks/20261123_cl587/records/send_01/mx.stdout.txt): nvidia-smi block (GPU 1 used/total, M_X's process memory),
      A_FILE sizes and line counts of M_X v1 (static, 16,478 rows), B_CK_SIZES (checkpoint bytes)

usage: python -I -B numbers_cl602.py"""
import datetime, re

C = 'D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/'
P = C + '20261123_cl534/part5/poll4/frozen/records/poll4_run_01/'
S = C + '20261123_cl587/records/send_01/mx.stdout.txt'
STEPS_PER_EPOCH_MX = 4137  # v2's lineage: epoch 1 at global_step 4137 (CL587 A_CKPT line), checked below
EPOCHS = 100


def tick(name):
    t = open(P + name, encoding='utf-8').read()
    when = datetime.datetime.fromisoformat(re.search(r'^time=(\S+)$', t, re.M).group(1))
    steps = int(re.search(r'^steps=(\d+)$', t, re.M).group(1))
    gpu1 = int(re.search(r'^1, (\d+) MiB', t, re.M).group(1))
    return when, steps, gpu1


a, b = tick('tick_00001.txt'), tick('tick_00080.txt')
hours = (b[0] - a[0]).total_seconds() / 3600
rate = (b[1] - a[1]) / hours
print('RATE ticks 1->80: %s steps %d -> %s steps %d: %.4f h, %d steps, %.1f steps/h, %.4f s/step' % (
    a[0].isoformat(), a[1], b[0].isoformat(), b[1], hours, b[1] - a[1], rate, 3600 / rate))
out = open(S, encoding='utf-8').read()
ck1 = re.search(r'^A_CKPT\|v2\|cl417-mx-s20261007-v2\|epoch 1\|global_step (\d+)\|', out, re.M).group(1)
print('CHECK v2 epoch 1 global_step %s (constant %d) %s' % (ck1, STEPS_PER_EPOCH_MX, 'equal' if int(ck1) == STEPS_PER_EPOCH_MX else 'DIFFERENT'))
total = STEPS_PER_EPOCH_MX * EPOCHS
left = total - b[1]
end = b[0] + datetime.timedelta(hours=left / rate)
print('M_X_END total %d steps, %d left at %s, at %.1f steps/h: %.2f h -> %s (epoch-boundary costs are inside the rate)' % (
    total, left, b[0].isoformat(), rate, left / rate, end.isoformat(timespec='minutes')))
print('EPOCH_MX %d steps at %.4f s/step = %.1f min' % (STEPS_PER_EPOCH_MX, 3600 / rate, STEPS_PER_EPOCH_MX * 3600 / rate / 60))
g1 =re.search(r'\|\s+1  NVIDIA[^\n]*\n\|[^|]*\|\s+(\d+)MiB /\s+(\d+)MiB', out)
used, total_mib = int(g1.group(1)), int(g1.group(2))
proc = re.search(r'^\|\s+1\s+N/A\s+N/A\s+3012027\s+C\s+\S+\s+(\d+)MiB', out, re.M)
mx_mib = int(proc.group(1))
print('GPU1 18:45:43 used %d of %d MiB; M_X v2 process 3012027 %d MiB; others %d MiB; free after M_X %d MiB; gate 16384; margin %d MiB' % (
    used, total_mib, mx_mib, used - mx_mib, total_mib - (used - mx_mib), total_mib - (used - mx_mib) - 16384))
print('GPU1 %s used %d MiB (tick 80): free now %d MiB, a replay of the same config needs about %d MiB -> %s' % (
    b[0].isoformat(), b[2], total_mib - b[2], mx_mib, 'does not fit beside M_X v2' if total_mib - b[2] < mx_mib else 'fits'))
rows = {}
for fn in ('step_log_rank0.jsonl', 'exposure_rank0.jsonl', 'run_events.jsonl', 'sample_manifest.jsonl'):
    mm = re.search(r'^A_FILE\|v1\|cl417-mx-s20261007-v1\|\w+\|%s\|observed=bytes (\d+) complete_lines (\d+)' % re.escape(fn), out, re.M)
    rows[fn] = (int(mm.group(1)), int(mm.group(2)))
ckb = int(re.search(r'^B_CK_SIZES\|E5\|v1-v2\|epoch 1\|observed=a_bytes (\d+)', out, re.M).group(1))
per_epoch = {fn: (b_ * STEPS_PER_EPOCH_MX / n if fn in ('step_log_rank0.jsonl', 'exposure_rank0.jsonl') else b_) for fn, (b_, n) in rows.items()}
for fn, v in per_epoch.items():
    print('DISK_MX %s %.0f bytes for one epoch (v1: %d bytes, %d lines)' % (fn, v, rows[fn][0], rows[fn][1]))
print('DISK_MX checkpoint epoch 1 %d bytes; capture state file at most the same' % ckb)
print('DISK_MX sum of the above %.1f MB (decimal), before code, logs and the inputs copy' % ((sum(per_epoch.values()) + 2 * ckb) / 1e6))
