"""In-memory PC only. No native record, no issue."""
from pathlib import Path
import time,json,sys,io,hashlib
from unittest.mock import patch
w=Path(__file__).resolve().parent
s=(w/'follow_samples.py').read_text()
f=(w/'fixture2040.py').read_text()
exec(f[f.index('data={}'):f.index('for tag in')])
def enc(x):return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
def opened(p,*a,**kw):
 if p.name=='stdout.txt' and p.parent.name.startswith('999997_'):return io.BytesIO(sample) if 'b' in kw.get('mode',a[0] if a else 'r') else io.StringIO(sample.decode())
 return op(p,*a,**kw)
real_file=Path.is_file
origin=json.loads((w/'grant06.json').read_bytes())
source=origin['source']
slot=json.loads((w/'priority06.json').read_bytes())
ref=sha((w/'grant06.json').read_bytes())
base=dict(state='CLOSED',stage='p06',parent_exit=0,rows=36854,codes=[0,0],closed='1'*64,runtime='2'*64,grant=ref,start="4"*64,begin=1797739200000000000,end=1797742910000000000)
old=b'local\n'+enc(base)
z=dict(state='CLOSED',stage='c06',parent_exit=0,rows=36854,codes=[0],grant=grant,closed='3'*64)
sample=('2026-12-20T12:15:00+08:00\n{"stage":"p06","state":"PENDING","started":true,"hold":false}\nT\nGPU '+slot['gpu']+', 610.57.04, 2140, 30010, 1 count 1\np06_pane 1 worker 2 tick 3 used_mib 2100\n').encode()
for mode in ('enough','short','expired','wrongPID','claim_bound','idle','lifetime'):
 data={'c06.grant.json':b'pair synthetic'}
 gpu={'idle':'32133 MiB, 0 %\n0','short':'2499 MiB, 9 %\n1'}.get(mode,'2500 MiB, 9 %\n1')
 raw=b'local\n'+enc(z)+('admit '+str(time.time())+' room_after_8 9999\n'+slot['gpu']+', 610.57.04, '+gpu+'\n').encode()
 data['pk']=enc(dict(run=slot['run'],source=source,gpu=slot['gpu'],driver='610.57.04',host='newslab-server-241',stage='p06',
 placement='single_row',rows=36854,scope='process_device_full_lifetime' if mode=='lifetime' else 'process_device_samples',coverage='complete' if mode=='lifetime' else 'observed_only',
 start=base['start'],duration_ns=3710*10**9,pane=1,worker=4 if mode=='wrongPID' else 2,tick=3,upper_bound=mode=='claim_bound',
 closed=base['closed'],grant=ref,runtime=base['runtime'],peak_mib=2100,native_record=999997,native_sha=sha(sample)))
 data['allow']=enc(dict(decision='SHARED_VERIFIED',stage='p07',run=slot['run'],capacity=sha(raw),source=source,peak_sha=sha(data['pk']),margin_mib=400,
 sharing='078a92eb40468cede1318855dbf75a6d752f25d52586754dd71891079aee3561',schedule='0da4da1e4d73c44ea8199f7efef81b3558b6b38398e633f12a8da6fe0727949a',
 duration_ns=67*60*10**9,expires_ns=1797770400000000000,cpu_io_ok=True,throughput_ok=True,k6_t1_clear=True,remaining_host_bytes=1000))
 args=['fixture','p07','999999',sha(raw),'999998',sha(old)]
 if mode!='idle':args+=['pk',sha(data['pk']),'allow',sha(data['allow'])]
 now=1797770400000000000 if mode=='expired' else 1797744000000000000
 passed=True
 with patch.object(Path,'open',opened),patch.object(Path,'is_file',lambda p:p.name in ('pk','allow') or real_file(p)),patch.object(sys,'argv',args),patch.object(time,'time_ns',lambda:now),patch('builtins.print',lambda *a:None):
  try:exec(compile(s,'fixture','exec'),dict(__file__=str(w/'follow_samples.py')))
  except AssertionError:passed=False
 assert passed==(mode in ('enough','idle','lifetime')) and passed==('issue_p07.sh' in data)
 if passed:
  ticket=json.loads(data['p07.priority.json'])
  assert ticket['mode']==('shared' if mode!='idle' else 'group_idle')
  if mode=='enough':assert ticket['peak_basis']=='observed_only' and ticket['upper_bound'] is False and ticket['peak_proof']==sha(data['pk']) and ticket['host_bytes']==8*2**30+1000 and ticket['margin_mib']==400
 print(mode,'issued in memory' if passed else 'stopped before writing')

