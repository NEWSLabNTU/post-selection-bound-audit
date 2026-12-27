import sys,json,traceback,re
sys.dont_write_bytecode=True
from pathlib import Path
S=Path(__file__).resolve().parent
T=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/tail08')
sys.path[:0]=[str(S/'chain'),str(T/'b08_r2')]
print(sys.version)
# 1. the sender with a ticket that recover08.validate must refuse
import wire08b as w
names=w.listing();docs=(b'ruling\n',b'review\n',b'request\n')
a=dict(attempt='08B',verdict='PASS',implementation=w.sha(names),ruling=w.sha(docs[0]),independent_review=w.sha(docs[1]),request=w.sha(docs[2]),classified='not a digest')
t=w.enc(a);raw=w.packet(w.sha(names),t,w.sha(t),*docs)
print('packet built from a ticket without run/scope/original and with a bad classified field:',len(raw),'bytes')
body=raw.decode()
print('job.sh redirect as sent:',re.findall(r'exec [^\\]*errors',body))
# 2. the margin line fails in the same place for an expired ticket
import site139,numpy as np
p=dict(from_ns=1,expires_ns=10**18,duration_ns=1,host_bytes=1,mode='shared',exclusive=False,cpu_io_ok=True,priority_clear=True,peak_mib=6718,margin_mib=17858)
site139.available30=lambda:10**12
def q(arg):return {'--query-gpu=index,uuid,driver_version,memory.free,utilization.gpu':'0, '+site139.GPU+', 580.105.08, 40000, 0'}.get(arg,'')
for name,change,free in (('expired ticket, 40,000 MiB free',dict(expires_ns=5),None),('valid ticket, 40,000 MiB free',{},None)):
    try:
        if not change:site139_time=None
        r=site139.assess30(dict(p,expires_ns=change.get('expires_ns',4*10**18)),q,site139.GPU,False);print(name,'-> accepted')
    except ValueError as e:
        print(name,'->',[(Path(f.filename).name,f.lineno,f.name) for f in traceback.extract_tb(e.__traceback__)][1:],type(e).__name__)
# 3. unit of the peak
import metrics
print('stat of a 0.012 m deviation:',metrics.stat(np.array([0.012,0.0])))
