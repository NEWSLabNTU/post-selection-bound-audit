"""CL548 package, step table: does a 150-epoch run stay inside the entry's own budgets?  Upper bounds from the sizes measured on 142.
Read: records/s17_budget_sizes_142_1.txt, the package's make_config (the budgets), the entry's own JSON form, two saved .out files.
Expected, fixed here: five items, 0 different.
  1 small writes charged to the log reserve stay under it          2 a checkpoint stays under the hard save limit
  3 before the 150th save the quota still holds the save's peak    4 after the last save the quota still holds
  5 the result line of a finished run starts its own line in .out (what the daemon looks for)
Bounds: exposure rows are built at their longest; step and timing rows take the longest measured row plus every field that can still grow.
Not covered: writers nobody measured; the size of a run that differs from the gate runs in more than length."""
import json
import math
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
RECORDS, EPOCHS, BATCH = 705832, 150, 128
per_epoch = math.ceil(RECORDS / BATCH)
steps = per_epoch * EPOCHS

rows = {}
for l in (H / 'records/s17_budget_sizes_142_1.txt').read_text(encoding='utf-8').replace('\r', '').split('\n'):
    m = re.match(r'^SIZE (\d+) (\d+) lines=(\S+) maxline=(\S+) (\S+)$', l)
    if m:
        name = m.group(5).rsplit('/', 1)[1]
        rows.setdefault(name if not name.startswith('epoch=') else 'checkpoint', []).append(
            (int(m.group(1)), int(m.group(2)) * 512, m.group(3), m.group(4)))
longest = lambda name: max(int(r[3]) for r in rows[name]) + 1
dump = lambda row: len((json.dumps(row, sort_keys=True, ensure_ascii=False, separators=(',', ':')) + '\n').encode('utf-8'))

exposure = dump({'epoch': EPOCHS, 'batch_idx': per_epoch - 1, 'global_step': steps, 'rank': 0, 'indices': [RECORDS - 1] * BATCH})
# epoch, batch_idx, global_step: at most 2+1+3 digits more; up to five numbers of the scheduler and lr state at their longest: 5 x 24
step = longest('step_log_rank0.jsonl') + 6 + 5 * 24
timing = longest('timing_rank0.jsonl') + 6 + 3 * 24
manifest = (longest('sample_manifest.jsonl') + 8) * RECORDS
per_epoch_rows = (max(r[0] for r in rows['budget_log.jsonl']) + max(r[0] for r in rows['RUN_LINEAGE.jsonl'])
                  + max(r[0] for r in rows['run_events.jsonl']))  # three epochs' worth, charged in full for every epoch
other = per_epoch_rows * EPOCHS + max(r[0] for r in rows['run_record.json']) + 64 * 4096 + (1 << 20)
log_bytes = (exposure + step + timing) * steps + manifest + other

cfg = (H / 'remote/make_config_v2.py').read_text(encoding='utf-8')
GIB, MIB = 1 << 30, 1 << 20
value = {}
for name in ('budget_verification_reserve_bytes', 'budget_failure_retention_reserve_bytes', 'budget_recovery_copy_reserve_bytes',
             'budget_log_reserve_bytes', 'budget_save_hard_limit_bytes', 'budget_reservation_bytes'):
    n, unit = re.search(r"'%s': (\d+) \* (GIB|MIB)" % name, cfg).groups()
    value[name] = int(n) * (GIB if unit == 'GIB' else MIB)
save_logical = max(r[0] for r in rows['checkpoint'])
save_disk = max(r[1] for r in rows['checkpoint']) + 4096
margins = (value['budget_verification_reserve_bytes'] + value['budget_failure_retention_reserve_bytes']
           + value['budget_recovery_copy_reserve_bytes'])
log_held = max(value['budget_log_reserve_bytes'], log_bytes)  # used log bytes and the unspent reserve together
before_last = (EPOCHS - 1) * save_disk + log_held + margins + 2 * MIB + 2 * value['budget_save_hard_limit_bytes']
after_last = EPOCHS * save_disk + log_held + margins + 2 * MIB

bad = []


def check(name, ok, seen):
    print('%s %s | observed %s' % ('OK  ' if ok else 'DIFF', name, seen))
    if not ok:
        bad.append(name)


print('INPUT steps_per_epoch=%d steps=%d exposure=%d step=%d timing=%d bytes_per_step=%d manifest=%d other=%d'
      % (per_epoch, steps, exposure, step, timing, exposure + step + timing, manifest, other))
check('1 log reserve', log_bytes <= value['budget_log_reserve_bytes'],
      'bound=%d reserve=%d share=%.4f' % (log_bytes, value['budget_log_reserve_bytes'], log_bytes / value['budget_log_reserve_bytes']))
check('2 save hard limit', save_logical < value['budget_save_hard_limit_bytes'], 'largest=%d limit=%d' % (save_logical, value['budget_save_hard_limit_bytes']))
check('3 quota before the last save', before_last <= value['budget_reservation_bytes'], 'bound=%d quota=%d' % (before_last, value['budget_reservation_bytes']))
check('4 quota after the last save', after_last <= value['budget_reservation_bytes'], 'bound=%d quota=%d' % (after_last, value['budget_reservation_bytes']))
own_line = []
for rel in ('raw/ddptest/ddpt_single2_s20261006.out', 'raw/ddptest/ddpt_single_s20261006.out'):
    data = (H / rel).read_bytes()
    lines = [x for x in data.decode('utf-8', 'replace').splitlines() if x.startswith('{')]  # as the daemon's result_of reads
    own_line.append((rel.rsplit('/', 1)[1], bool(lines) and json.loads(lines[-1]).get('exit_code') == 0, len(data)))
check('5 result line on its own line', all(x[1] for x in own_line), own_line)
print('OUT_FILE bytes_per_run_if_linear=%d (outside the budget, on /tmp3)' % (max(x[2] for x in own_line) * steps // 300))
print('BUDGET_PROJECTION items=5 differences=%d %s' % (len(bad), bad))
raise SystemExit(1 if bad else 0)
