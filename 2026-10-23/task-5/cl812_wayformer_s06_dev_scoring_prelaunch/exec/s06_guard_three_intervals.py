"""Preserve all three transfer intervals for the unchanged property 12 validator."""
from pathlib import Path
from check_delivery import check_guard

records=Path(__file__).resolve().parents[1]/'records'
old=records/'S04_TRANSFER_01'
second=records/'S06_TRANSFER_02'
third=records/'S06_TRANSFER_03'
target=records/'S06_JOINED_GUARD_03'
target.mkdir()
def persist(src,dst):
    with dst.open('xb') as f:f.write(src.read_bytes())
persist(old/'baseline.json',target/'baseline.json')
samples=sorted(old.glob('guard_*.json'))+[second/'interrupted_guard.json',second/'verified_prefix_guard.json']
samples+=sorted(second.glob('guard_*.json'))+sorted(third.glob('guard_*.json'))
for n,p in enumerate(samples):
    persist(p,target/f'guard_{n:05d}.json')
persist(third/'end.json',target/'end.json')
print('samples',len(samples),'first',samples[0],'last',samples[-1])
check_guard(target)
