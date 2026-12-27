import re,json,datetime as dt,sys
from pathlib import Path
V=Path(__file__).resolve().parent
rec=V.parents[1]
read=lambda p:p.read_text(encoding='utf8')
t=read(V/sys.argv[1])
stamp=dt.datetime.fromisoformat
def meta(name):
    return json.loads(re.search(r'^META s08_reference_xy30 '+name+r'\.json \w+ (.*)$',t,re.M)[1])
start,head,seal=map(meta,['START','HEADER','SEAL'])
window=head['windows']
wall=(stamp(seal['time'])-stamp(start['time'])).total_seconds()
size=int(re.search(r'OUTPUT_BYTES s08_reference_xy30 (\d+)',t)[1])
e=[json.loads(x.split(' ',2)[2]) for x in t.splitlines() if x.startswith('EVENT handover_s08_main ')]
th,=[x for x in e if x['kind']=='threshold']
mib=2**20
threshold=((-(-head['peak_reserved_bytes']//mib)+th['context_mib']+th['margin_mib']+15)//16)*16
print('peak bytes observed',head['peak_reserved_bytes'],'expected from handover',th['peak_reserved_bytes'],'threshold observed',th['min_free_mib'],'expected',threshold)
assert th['peak_reserved_bytes']==head['peak_reserved_bytes'] and th['min_free_mib']==threshold
print('REF',window,'wall_s',wall,'windows_per_s',window/wall,'effective_MB_s',size/1e6/wall,'bytes',size)
print('peak reserved and allocated MiB',head['peak_reserved_bytes']/mib,head['peak_allocated_bytes']/mib)
for k,v in head['seconds'].items(): print(k,v,'s',window/v,'windows/s')
time,done,total,rate=re.findall(r'PROGRESS (\S+) actions (\d+) of (\d+), ([0-9.]+) per second',t)[-1]
print('ACTIONS',time,done,total,rate,'pct',100*int(done)/int(total))
prev=read(rec/'READ_FINAL_S07_241.txt')
walls=list(map(float,re.findall(r'^SEG .*? wall ([0-9.]+) peak',prev,re.M)))
assert len(walls)==11
old=read(rec.parent/'DELIVERY_CL1058_SECOND_RETURN_S07_MAIN_20261213.md')
num=lambda x:float(x.replace(',',''))
whole=num(re.search(r'Seed 07, full-action ledger .*? \| ([0-9,]+) ',old)[1])
forward=num(re.search(r'Ledger, forward and write \| ([0-9,.]+) s',old)[1])
end=stamp(time)+dt.timedelta(seconds=(int(total)-int(done))/float(rate))
close=end+dt.timedelta(seconds=whole-forward)
print('07 ledger non-forward allowance s',whole-forward,'07 later active s',sum(walls))
print('forward ETA',end,'main ETA',close,'later active time added',close+dt.timedelta(seconds=sum(walls)))
