"""Feed the initial and continuation measurements in time order to the frozen property 12 check."""
import json
from pathlib import Path
from check_delivery import check_guard

task=Path(__file__).resolve().parents[1]
records=task/'records'
old=records/'S04_TRANSFER_01'
current=records/'S06_TRANSFER_02'
target=records/'S06_JOINED_GUARD_01'
target.mkdir()
def copy(src,dst):
    with dst.open('xb') as f:
        f.write(src.read_bytes())
copy(old/'baseline.json',target/'baseline.json')
samples=sorted(old.glob('guard_*.json'))+[current/'interrupted_guard.json',current/'verified_prefix_guard.json']+sorted(current.glob('guard_*.json'))
for i,p in enumerate(samples):
    copy(p,target/f'guard_{i:05d}.json')
copy(current/'end.json',target/'end.json')
print('source samples',len(samples),'first',samples[0],'last',samples[-1])
check_guard(target)
