"""Verify the certified contiguous relay prefix and the exact terminal retry scope."""
import json
from pathlib import Path


ledger = Path(__file__).resolve().parent / 'relay_ledger_20261128.jsonl'
rows = [json.loads(line) for line in ledger.read_text(encoding='utf-8').splitlines() if line]
plan = rows[0]
offset = 0
count = 0
for row in rows:
    if row['event'] != 'chunk_verified':
        continue
    observed = (row['name'], row['offset'], row['bytes'])
    expected = ('0.h5', offset, plan['chunk_bytes'])
    if observed != expected or len({row['source_sha256'], row['relay_sha256'], row['sha256']}) != 1:
        raise ValueError(f'certified chunk expected={expected} observed={observed} digest_match=False')
    offset += row['bytes']
    count += 1
terminal = rows[-1]
term_expected = f'chunk retry bound exhausted for 0.h5 at {offset}'
attempts = [row['attempt'] for row in rows if row['event'] == 'chunk_attempt' and row['offset'] == offset]
expected_attempts = list(range(1, plan['retry_bound'] + 1))
whole = [row['name'] for row in rows if row['event'] == 'file_verified']
print(f'CONTIGUOUS_CERTIFIED chunks={count} bytes={offset} every_three_sha_match=True')
print(f'TERMINAL expected={term_expected!r} observed={terminal["reason"]!r}')
print(f'ATTEMPTS expected={expected_attempts} observed={attempts}')
print(f'WHOLE_FILE_RECEIPTS expected=[] observed={whole}')
if terminal['event'] != 'stop' or terminal['reason'] != term_expected or attempts != expected_attempts or whole:
    raise ValueError('terminal ledger is inconsistent with a contiguous certified prefix and bounded retry stop')
