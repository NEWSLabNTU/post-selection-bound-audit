"""Diagnose the literal name and record the local evidence at interruption. Do not hash the drafts."""
import json
from pathlib import Path

task = Path(__file__).resolve().parents[1]
records = task/'records'
transfer = records/'S04_TRANSFER_01'
print('first diagnostic:')
failure = (records/'S05_HASH_TOOL_FIRST_RESPONSE.txt').read_text(encoding='utf-8')
print(next(line for line in failure.splitlines() if '语法不正确' in line))
print('directory entries (names only):', sorted(p.name for p in (task/'drafts').iterdir()))
guards = sorted(transfer.glob('guard_*.json'))
last = json.loads(guards[-1].read_bytes())
print('last committed guard',guards[-1].name,'fields', {k:last[k] for k in ('started','time','baseline','peak','threshold','count')})
print('last committed PC transfer row:',(records/'S04_TRANSFER_RAW.txt').read_text(encoding='utf-8-sig').splitlines()[-1])
for host in ('142','241'):
    receipts = sorted(transfer.glob('*_'+host+'.json'))
    r = json.loads(receipts[-1].read_bytes())
    print('host',host,'latest saved meta',receipts[-1].name,'SSH sequence',r['n'],'rc',r['rc'],'end',r['end'])
for name in ('end.json','source_sha256.json'):
    print('post-transfer receipt',name,'present', (transfer/name).is_file())
print('existing CL812 remote call scan and hashes: records/S05_COLLECT_RAW.txt')
print('local relay stopped by exact task and script match; command result 399c4a, session 46132 exited -1.')
