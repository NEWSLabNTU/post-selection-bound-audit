"""Second estimate of the NDPNet 20261007 end: seed 07 start + the whole duration of seed 06 (same card, same config),
and the per-epoch hours of both seeds, from a progress118_ndp record. Estimates only.

Usage: python -B ndp07_end_by_06.py <record name in records/>
Seed 06 start: supervisor.log BEGIN_SEED 20261006; seed 06 end: mtime of 20261006/epoch32.ckpt.
Seed 07 start: supervisor.log BEGIN_SEED 20261007; seed 07 epoch 3 end: mtime of 20261007/gpu_memory.jsonl
(its last row is epoch_end 3).
"""
import datetime
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
text = (HERE.parent / 'records' / sys.argv[1]).read_text(encoding='utf-8')
line = next(x for x in text.splitlines() if 'PROGRESS ' in x)
p = json.loads(line[line.index('PROGRESS ') + len('PROGRESS '):])
begin = {m[0]: datetime.datetime.fromisoformat(m[1]) for m in re.findall(r'BEGIN_SEED (\d+) (\S+)', p['supervisor_tail'])}
end06 = datetime.datetime.fromisoformat(next(r[2] for r in p['20261006']['listing'] if r[0] == 'epoch32.ckpt'))
d06 = (end06 - begin['20261006']).total_seconds()
g07 = p['20261007']['gpu_memory']
assert g07[-1]['event'] == 'epoch_end' and g07[-1]['formal_epochs_completed'] == 3
t3 = datetime.datetime.fromisoformat(p['20261007']['gpu_memory_mtime'])
d07 = (t3 - begin['20261007']).total_seconds()
print(f"seed 06: {begin['20261006'].isoformat()} -> {end06.isoformat(timespec='seconds')} = {d06 / 3600:.2f} h, "
      f'{d06 / 32 / 3600:.3f} h/epoch over 32 epochs')
print(f"seed 07: {begin['20261007'].isoformat()} -> epoch 3 end {t3.isoformat(timespec='seconds')} = "
      f'{d07 / 3600:.2f} h, {d07 / 3 / 3600:.3f} h/epoch')
e1 = begin['20261007'] + datetime.timedelta(seconds=d06)
e2 = begin['20261007'] + datetime.timedelta(seconds=d07 / 3 * 32)
print(f'seed 07 end if it takes as long as seed 06: ~{e1.isoformat(timespec="minutes")}')
print(f'seed 07 end at its own first-3-epoch rate: ~{e2.isoformat(timespec="minutes")}')
