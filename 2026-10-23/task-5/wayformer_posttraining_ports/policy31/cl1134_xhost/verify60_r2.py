import csv,hashlib,json,sys,base64,zlib,re,datetime,collections,posixpath
from pathlib import Path
q=Path(__file__).resolve().parent
r=q/'records'
t=q.parents[2]
cl=t/'cl788_wayformer_ledger_stage_b'
sha=lambda b:hashlib.sha256(b).hexdigest()
def tsv(p):return list(csv.DictReader(p.read_text('utf8').splitlines(),delimiter='\t'))
def save(name,head,rows):
 with (r/name).open('x',encoding='utf8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head.split());w.writerows(rows)
def same(a,b):
 print('expected',b,'observed',a)
 assert a==b
def pinned(p,h):
 b=p.read_bytes();same(sha(b),h);return b
def stamp(x):
 d=datetime.datetime.fromisoformat(x)
 return int(d.timestamp())*10**9+d.microsecond*1000
def starts():
 a=cl/'records'
 f=a/'s20261006_formal_first_readback/formal_gpu.json'
 s=[json.loads(f.read_bytes())['started']]
 print(f,sha(f.read_bytes()),s[0])
 for seed,n in [(20261007,'S07_PROGRESS_20261205_03_RAW.txt'),(20261008,'S08_SEGMENTED_PROGRESS_20261205_02_RAW.txt')]:
  f=a/n
  rows=[json.loads(l[18:]) for l in f.read_text('utf8').splitlines() if l.startswith('FULL02_STEP_START ')]
  x,=[x['time'] for x in rows if x['seed']==seed and x['op']=='formal']
  print(f,sha(f.read_bytes()),x);s.append(x)
 return s
b='/mnt/disk1/thsxw/unitraj_av2_v1/'
roots=[b+'env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/',b+'repos/MetaDrive/',b+'repos/ScenarioNet/']
prod=['/home/thsxw/cl464/'+x for x in ('venv310/lib/python3.10/site-packages','src/MetaDrive','src/ScenarioNet')]
def split(p):
 x,=[(i,p[len(root):]) for i,root in enumerate(roots) if p.startswith(root)]
 assert re.fullmatch(r'[\w.+/-]+',x[1]) and '..' not in x[1].split('/') and not x[1].startswith('/')
 return x
def compare(a,b):return 'unknown' if not a or not b else 'same' if a==b else 'different'
def timing(n,s):return 'unknown' if n is None else 'later' if n>stamp(s) else 'not_later'
def choice(drift,late,changed,missing):
 if missing:return 'incomplete'
 if drift or late:return 'unestablished'
 return 'private_required' if changed else 'identical'
def generate():
 src=(q/'read60.py').read_text('utf8')
 compile(src,'read60.py','exec')
 payload=base64.b64encode(zlib.compress(json.dumps([prod,paths,list(bind)+list(gpu)]).encode())).decode()
 text="nvidia-smi --query-gpu=index --format=csv >&2\nset -eu\nexport CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1\nnice -n 19 python3 -IBS -c '"+('PAYLOAD="'+payload+'"\n'+src).replace("'","'\"'\"'")+"'\n"
 assert not re.search(r'\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-cuda-mps|docker|podman|rm)\b',text)
 with (q/'collect60.sh').open('xb') as f:f.write(text.encode())
 print('collector',sha(text.encode()),len(text))
def rowhash(h):
 if not h:return ''
 assert h.startswith('sha256=')
 return base64.urlsafe_b64decode(h[7:]+'==').hex()
def classify(p):
 if re.search(r'\.so(?:\.|$)',p):return 'shared'
 if '.dist-info/' in p or '.egg-info/' in p:return 'metadata'
 if '/bin/' in p:return 'entry'
 if p.endswith(('.py','.pyi')):return 'python'
 if p.endswith(('.pyc','.pyo')):return 'bytecode'
 return 'other'
def index(rows):
 occ=collections.Counter();out={}
 for p,h,n in rows:
  occ[p]+=1;out[p,occ[p]]=h,n
 return out
def audit(number):
 log=t/'cl471_wayformer_training/remote/ssh142_log'/(number+'_10.2.15.142')
 m=json.loads((log/'meta.json').read_bytes());print(m);same(m['rc'],0)
 for k in ['request','stderr','stdout']:
  raw=(log/(k+'.txt')).read_bytes()
  if k=='request':
   raw=raw.replace(b'\r\n',b'\n');same(sha(raw),sha((q/'collect60.sh').read_bytes()))
  same(sha(raw),m[k+'_sha256']);print(k,'lines',len(raw.splitlines()))
 lines=raw.decode().splitlines()
 data=zlib.decompress(base64.b64decode(next(x[5:] for x in lines if x.startswith('BLOB '))))
 same(sha(data),next(x.split()[1] for x in lines if x.startswith('RESULT ')))
 dist,actual=json.loads(data)
 same(len(actual),len(paths))
 drift=[];absent=[];record={};changes=collections.Counter();catalog=[]
 for k,v in bind.items():
  z=dist.get(k,{})
  txt=z.get('text')
  h=sha(txt.encode()) if txt is not None else None
  same(h,z.get('sha'))
  print('V1',k,compare(h,v['record_sha256']));print('expected',v['record_sha256'],'observed',h)
  if h!=v['record_sha256']:drift.append(k)
  if txt is None:absent.append(k);continue
  with (r/('record60_'+k+'.csv')).open('xb') as f:f.write(txt.encode())
  tab=index(csv.reader(txt.splitlines()))
  for (p,i),(digest,n) in tab.items():
   if digest:record[k,posixpath.normpath(p)]=rowhash(digest)
  if old[k]['matches']=='False':
   rows=tsv(r/('W1_51_'+k+'.tsv'))
   cur=index((x['path'],x['digest243'],x['size243']) for x in rows)
   diff=[]
   for key in sorted(set(cur)|set(tab)):
    if cur.get(key)==tab.get(key):continue
    p,i=key
    reason='142_only' if key not in cur else '243_only' if key not in tab else 'changed'
    diff.append([p,i,classify(p),reason,*tab.get(key,('','')),*cur.get(key,('',''))])
    changes[classify(p)]+=1
   save('diff60_'+k+'.tsv','path occurrence class reason digest142 size142 digest243 size243',diff)
   print('W1',k,len(diff),collections.Counter(x[3] for x in diff))
  catalog.append([k,v['version'],z['version'],v['record_sha256'],h,compare(h,v['record_sha256']),z['path']])
 save('packages60.tsv','package bound_version version142 bound_record record142 status path',catalog)
 save('cuda60.tsv','package version243 version142 record243 record142 path142',([k,x['version243'],dist.get(k,{}).get('version','unknown'),x['record243'],dist.get(k,{}).get('sha','unknown'),dist.get(k,{}).get('path','')] for k,x in gpu.items()))
 print('W3',len(gpu),'missing',sorted(set(gpu)-set(dist)),'version different',[k for k,x in gpu.items() if dist.get(k,{}).get('version')!=x['version243']])
 seen=[];late=[];changed=[];unknown=[];count=collections.Counter()
 for x,(i,rel),(p,h,n) in zip(targets,paths,actual):
  assert p==prod[i]+'/'+rel
  k=x['package'];hh=record.get((k,rel),'') if not i else ''
  a=compare(h,x['sha243']);c=compare(hh,x['sha243'])
  times=[timing(n,s) for s in start] if not hh else ['na']*3
  if 'later' in times:late.append(p)
  if 'different' in (a,c):changed.append(p)
  if not h or 'unknown' in times:unknown.append(p)
  count[(a,c,*times)]+=1
  seen.append([k,x['path'],p,x['sha243'],h,hh,a,c,n,*times])
 save('files60.tsv','package path243 path142 sha243 sha142 row142 physical record mtime_ns vs06 vs07 vs08',seen)
 print('W1 classes',changes,'V2/V3',count)
 print('expected same and no later. Observed',len(changed),len(late),len(unknown),drift)
 print('expected V1=15 V2=2686 V3=no later',len(catalog),len(seen),sum(1 for a in seen if not a[5]))
 state=choice(drift,late,changed,unknown or absent)
 result=dict(schema='CL1160',state=state,drift=drift,absent=absent,changed=changed,late=late,unknown=unknown,starts=start,files=len(seen),packages=len(catalog),raw=sha(data),evidence=sha((r/'files60.tsv').read_bytes()),snapshot=sha((r/'loaded51.tsv').read_bytes()))
 with (q/'decision60.json').open('xb') as f:f.write(json.dumps(result,sort_keys=True,separators=(',',':')).encode())
 print('CL1160',state,sha((q/'decision60.json').read_bytes()))
if __name__=='__main__':
 assert __debug__
 bind=json.loads(pinned(cl/'PRODUCTION_BINDINGS_CL788.json','d23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac'))['distributions']
 pinned(r/'loaded51.tsv','47379b29071d709b82b7591b7c58b79dac1b62c2ed62d54978811017498e48bd')
 targets=[x for x in tsv(r/'loaded51.tsv') if x['status']=='unknown']
 paths=[split(x['path']) for x in targets]
 old={x['package']:x for x in tsv(q/'RECORD41.tsv')}
 gpu={x['package']:x for x in tsv(r/'cuda51.tsv')}
 same((len(bind),len(gpu),len(set(paths)),len(paths)),(15,19,2686,2686))
 start=starts()
 if sys.argv[1]=='prepare':generate()
 elif sys.argv[1]=='test':
  same([compare(sha(x),sha(b'abc')) for x in [b'abc',b'abd']],['same','different'])
  same([compare(x,'a'*64) for x in ['a'*64,'b'+'a'*63]],['same','different'])
  for s in start:same([timing(stamp(s)+x,s) for x in (0,1)],['not_later','later'])
  same([choice(*x) for x in [(0,0,0,0),(0,0,1,0),(1,0,1,0),(0,1,1,0),(0,0,0,1)]],['identical','private_required','unestablished','unestablished','incomplete'])
 else:audit(sys.argv[1])
