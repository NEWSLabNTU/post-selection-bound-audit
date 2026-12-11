"""Stand-in of the DenseTNT supervisor's receipt write (seed_control.py write_receipt: open 'x', json.dump, no newline),
in the field layout of the real 118 receipt formal_20261006.complete.json (records/read118_01.txt), with 07 values.
Usage: python3 -B write_receipt.py <good|bad_adam|empty_then_good> <last.pt> <receipt path>
empty_then_good: the file exists empty for 7 s before the content is written (a reader catching it mid-write).
"""
import hashlib
import json
import sys
import time
from pathlib import Path

mode, weight, out = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
values = dict(epoch=30, run=dict(seed=20261007, order_sha256='2aaba10e6c563ce7fbffa5faf46c7e20958ba2384c03d7ce9c3c77813dafc611',
                                 members=387903, batch_size=16, updates_per_epoch=24244),
              bytes=weight.stat().st_size, checkpoint_sha256=hashlib.sha256(weight.read_bytes()).hexdigest(),
              adam_max_step=727320, tensors=102, allocated=7323637248, reserved=13123977216, exit_code=0)
if mode == 'bad_adam':
    values['adam_max_step'] = 727319
with out.open('x') as f:
    if mode == 'empty_then_good':
        f.flush()
        time.sleep(7)
    json.dump(values, f)
