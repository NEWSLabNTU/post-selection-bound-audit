"""Local accounting of public df observations and planning quantities. No study module imports."""
import json,hashlib,pathlib,math
q=pathlib.Path(__file__).resolve().parent
t=q.parents[2]
d=t/'cl471_wayformer_training/remote/ssh142_log/2871_10.2.15.142'
m=json.loads((d/'meta.json').read_bytes())
print(m)
for k in ['request','stdout','stderr']:
 b=(d/(k+'.txt')).read_bytes()
 print(k,len(b.splitlines()),'raw',hashlib.sha256(b).hexdigest())
 if k=='request':b=b.replace(b'\r\n',b'\n')
 if hashlib.sha256(b).hexdigest()!=m[k+'_sha256']:raise ValueError(k)
print((d/'stdout.txt').read_text())
w=4817
n=math.ceil(w*2563170/2915)
payload=n*3*(6*60*5*4+6*4+2)
indices=3*512*n
history=math.ceil(w*4559505374/2915)
ledger=math.ceil((payload+indices)*1.2)
common=ledger+math.ceil(history*1.2)
avail=int((d/'stdout.txt').read_text().splitlines()[2].split()[3])
print(dict(w=w,n=n,payload=payload,indices=indices,ledger=ledger,history=history,combined=common,available=avail,
           remaining=avail-common,remaining_per_proxy_window=(avail-common)//w))
for unit in [100,200,300]:
 peak=common+w*unit*1000000
 print('extra MB per proxy window',unit,'peak',peak,'remaining',avail-peak)
