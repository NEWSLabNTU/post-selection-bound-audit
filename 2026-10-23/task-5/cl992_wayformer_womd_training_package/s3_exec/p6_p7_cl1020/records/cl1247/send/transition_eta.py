from pathlib import Path
from datetime import datetime
import json,re,sys
V=Path(__file__).resolve().parent
rec=V.parents[1]
dt=datetime.fromisoformat
def text(p):return p.read_text(encoding='utf8')
a=text(rec/'READ_AFTER_CL1095_241.txt')
b=text(rec/'READ_FINAL_S07_241.txt')
ref,=[json.loads(x)['time'] for x in a.splitlines() if 's07_zero_gates"' in x and '"kind": "segment_start"' in x]
end=re.search(r"CHAIN 11 segments, ended 11 rc \[0\] sealed \[True\] \{'status': 'completed', 'time': '([^']+)'",b)[1]
period=dt(end)-dt(ref)
print('07 zero start',ref,'later end',end,'elapsed including gaps',period)
t=text(V/sys.argv[1])
def ev(name,kind):
    return [d for x in t.splitlines() if x.startswith('EVENT '+name+' ') for d in [json.loads(x.split(' ',2)[2])] if d['kind']==kind]
last,=ev('waiter_s08_main','segment_end')
print('terminal',last,'expected rc 0 sealed true')
assert last['rc']==0 and last['sealed']
meta={x.split()[2]:(x.split()[3],json.loads(x.split(' ',4)[4])) for x in t.splitlines() if x.startswith('META s08_full_actions ')}
seal=meta['SEAL.json'][0]
head=meta['HEADER.json'][1]
print('actions',head['actions'],'windows',head['windows'],'forward/write seconds',head['forward_and_write_seconds'],'whole actions/s',head['actions']/last['wall_seconds'])
print('post progress to terminal',dt(last['time'])-dt(re.findall(r'PROGRESS (\S+) actions 3150786 of 3150786',t)[-1]))
print('seal',seal)
for row in ev('s08_noise_from_ledger','threshold'):
    print('observed',row['ledger_seal_sha256'],'expected',seal)
    assert row['ledger_seal_sha256']==seal
for row in ev('waiter_s08_later','segment_start'):
    if row['n']==0:
        print('start',row['time'],'gap',dt(row['time'])-dt(last['time']),'estimated end',dt(row['time'])+period)
