"""CL1288 offline planning. Only historical aggregate timings and the fixed roster."""
from pathlib import Path
from datetime import datetime
import json, re, hashlib
p=Path(__file__).resolve().parent.parent
d=p/'cl807_wayformer_noise_production/records'
x=p/'wayformer_posttraining_ports/policy31/cl1134_xhost'
fixed=(x/'subset41.json').read_bytes()
r=json.loads(fixed)
assert r['indices']==list(range(31)) and len(set(r['windows']))==31 and r['batch']==128
print('development subset sha256',hashlib.sha256(fixed).hexdigest(),'idx0 0..30','cache',r['cache'])
b=json.loads((d/'CL807_RANK_TIMING_01_20261203_RAW.txt').read_text().splitlines()[0].split(' ',1)[1])['files']['b10_production.gpu.json']['gpu']
s=[b['wall_seconds']]
assert b['actions']==28800
for no,last in [(7,15),(8,11)]:
 lines=(d/f'CL807_S0{no}_GPU_CHAIN_STATUS_{last}_RAW.txt').read_text().splitlines()
 assert lines[60].startswith('{"actions":28800,')
 a,t=[datetime.strptime(re.search(r'\d\d:\d\d:\d\d',v)[0],'%H:%M:%S') for v in lines[26:28]]
 s.append((t-a).total_seconds())
print('B10 CL807 seconds per checkpoint (07/08 file times at 1s precision)',s,'total minutes',sum(s)/60)
z=(x/'REPORT_CL1166_CL1168_SUBSET243_AND_PC_STOP.md').read_text(encoding='utf-8-sig').splitlines()
ys=[float(v.split('|')[3].strip().replace(',','')) for v in z[39:42]]
assert '54,354' in z[22] or '54,354' in '\n'.join(z[17:25])
print('formal walls s (rounded)',ys,'synthetic window proxy minutes',sum(ys)*101/2915/60)
print('paired dev estimate minutes per card',sum(ys)*54354/2563170/60)
print('S0 + D cases per seed',100*32,'orders',100*32*4,'B10 forward calls per seed',100*32*9)
print('r1 total proxy minutes incl rounded baseline and 3 B10',20+sum(s)/60)
print('GPU1 booked min 120 + 15 = 135; GPU0 booked min 15; wall for paired replay simultaneous; total 150 card-min + switching')
