"""PC-only rollup from the single logged route. No remote operations."""
from pathlib import Path
import csv,hashlib,json,collections,io
z=Path(__file__).resolve().parent
def sha(x):return hashlib.sha256(x).hexdigest()
def need(b,n):
 if not b:raise ValueError(n)
def keep(name,b):
 with (z/name).open('xb') as f:f.write(b)
 print(name,sha(b))
 return sha(b)
raw=(z/'route.txt').read_bytes()
need(sha(raw)=='eb680218a916d043941d95f3c8cd8475538ae3b613cd2f29d52597f63141a2f9' and not (z/'stderr.txt').read_bytes(),'receipt pin')
lines=raw.decode('utf-8').splitlines()
need(lines[-2:]==['','[ssh_log] #9397 host=10.4.42.241 rc=0'],'route')
events=iter(enumerate(lines[:-2],1))
def take(event):
 i,line=next(events)
 d=json.loads(line)
 need(d['event']==event,i)
 return i,d
_,host=take('host')
need(host['name']=='newslab-server-241','host')
pins={int(r['row']):r for r in csv.DictReader((z.parent/'cl1251_review/deferred_33.tsv').read_text(encoding="utf8").splitlines(),delimiter='\t')}
out=[]
for seed,r,k in [(20261006,18,3),(20261007,25,20),(20261008,32,27)]:
 root=pins[k]['target'].rsplit('/',1)[0]
 entries=[];bytype=collections.Counter();controls={};paths=set()
 def add(kind,ordinal):
  i,d=take(kind)
  need(d['row']==r and d['seed']==seed and d['path'].startswith(root+'/') and d['ordinal']==ordinal and d['path'] not in paths,i)
  paths.add(d['path'])
  if kind in ('index','header','shard'):
   need(d['observed']==d['prebound'] and len(d['observed'])==64,i)
   if kind!='shard':
    ref=pins[k+int(kind=='header')]
    need(d['path']==ref['target'] and d['observed']==ref['proposed'],i)
   status='C02_PIN' if kind!='shard' else 'INDEX_PIN'
  else:
   need(d['prebound'] is None and d['observed_metadata']==d['reference_metadata'] and len(d['observed_metadata'])==64,i)
   status='NEW_RAW_SHA_METADATA_MATCH'
  if not ordinal:controls[kind]=d['observed']
  bytype[kind]+=d['size']
  entries.append(dict(receipt_line=i,classification=status,**d))
  return d['path']
 add('index',0);add('header',0);add('completion',0)
 for pos in range(1,2916):
  j=add('sidecar',pos)
  n=add('shard',pos)
  need(j.endswith('.json') and n==j[:-5]+'.npz',pos)
 _,d=take('inventory')
 need(d['seed']==seed and d['root']==root and d['row']==r and d['files']==len(entries)==5833 and d['windows']==2915 and d['missing']==d['extra']==0 and d['total_bytes']==sum(bytype.values()),seed)
 f=io.StringIO(newline='')
 w=csv.DictWriter(f,fieldnames=list(entries[0]),delimiter='\t',lineterminator='\n')
 w.writeheader();w.writerows(entries)
 name='MEMBERS_'+str(seed)+'.tsv'
 h=keep(name,f.getvalue().encode('utf-8'))
 out.append(dict(**d,bytes_by_type=bytype,sha256_controls=controls,first_line=entries[0]['receipt_line'],last_line=entries[-1]['receipt_line'],prebound=2917,new_raw=2916,inventory=str(z/name),inventory_sha256=h))
_,done=take('complete')
need(done['ledgers']==3 and next(events,None) is None,'end')
summary=dict(host=host,route=9397,raw_sha256=sha(raw),ledgers=out,complete=done,files=sum(d['files'] for d in out),bytes=sum(d['total_bytes'] for d in out))
keep('SUMMARY.json',json.dumps(summary,indent=2).encode())
print(json.dumps(summary))
