"""Reconstruct the already transferred label-free cache for a local I3 read."""
from hashlib import sha256
from pathlib import Path

from run_stage_b_r4 import receive

task = Path(__file__).resolve().parent
original = task / 'rehearsal_r4_exec_01'
destination = task / 'rehearsal_r5_i3_cache'
source = original / 'history_cache.tar'
transfer = original / 'history_cache.receipt.json'
expected = '32c25ea74f22772da226fa39bbf3e939c6bc85cc568e382d5d752c3c5e7b9b64'
receive(source, dict(path=transfer, sha256=expected), destination)
print('I3_CACHE', destination, sha256((destination/'INDEX.json').read_bytes()).hexdigest())
