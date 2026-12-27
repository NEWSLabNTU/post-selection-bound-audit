import base64,gzip,hashlib,json,math,re,struct,sys,sqlite3
from pathlib import Path
o=Path(__file__).resolve().parent
l=o.parent
t=o.parents[3]
s,tag=sys.argv[1:]
assert s in ('06','07','08') and re.fullmatch('[a-z0-9]+',tag)
seed=int('202610'+s)
def check(key,v,expect):
 print(key,'observed',v,'expected',expect)
 if v!=expect: raise ValueError(key)
def digest(b):return hashlib.sha256(b).hexdigest()
def decode(x):return base64.b64decode(x,validate=True)
def pretty(v):return (json.dumps(v,indent=2,ensure_ascii=False)+'\n').encode()
src=json.loads((o/'records'/('source'+s+'_'+tag+'.json')).read_bytes())
d=t/'cl131_post_seed2_tools/phase_b/ssh_log'/('%04d_10.4.42.243'%src['n'])
check('metadata',json.loads((d/'meta.json').read_bytes())==src,True)
check('SSH status',src['rc'],0)
exp=o/('export'+s+'.sh')
check('request',digest(exp.read_bytes()),src['request_sha256'])
out=(d/'stdout.txt').read_bytes()
check('stdout',digest(out),src['stdout_sha256'])
def field(k):
 b,=[line[len(k)+1:] for line in out.splitlines() if line.startswith(k+b' ')]
 return b
f=json.loads(field(b'FACTS'))
rc=decode(f.pop('receipt_b64'))
rb=decode(f.pop('readback_b64'))
rec=json.loads(rc)
readback=json.loads(rb)
check('receipt',digest(rc),f['receipt_sha256'])
check('readback',digest(rb),f['readback_sha256'])
if s=='06':
 cfg=json.loads((l/'CONFIG_NDP_NOISE_CL1017_34_CANDIDATE.json').read_bytes())
 check('prior receipt 06',digest(rc),cfg['sha256'][f['receipt']])
elif s=='07':
 report=(l/'cl1068_start_on_free_memory/cl1070_execution/DELIVERY_CL1070_NDP07_FORMAL_LEDGER.md').read_text('utf8')
 prefix=re.search(r'SHA begins ([a-f0-9]+)',report)[1]
 check('prior receipt 07 prefix',digest(rc)[:len(prefix)],prefix)
launch,=l.glob('RUN_NDP'+s+'_243_FORMAL*.sh')
text=launch.read_text('utf8')
w=re.search(r'^W=(.+)$',text,re.M)[1]
root=w if s=='06' else re.search(r'^S="(.+)"',text,re.M)[1].replace('$HOME','/home/thsxw')
expected=root+'/ledger_ndpnet_'+str(seed)+'/predictions.sqlite'
f['launch']=launch.name
f['path_agrees']=expected==f['database']
print('launch path expected',expected,'observed',f['database'],'agrees',f['path_agrees'])
for v in [rec['checkpoint_sha256'],f['index_sha256'],f['adapter_sha256'],f['actions_sha256'],f['verifier_sha256']]:
 check('launch includes '+v,v in text,True)
check('readback code',f['verifier_sha256'],digest((l/'readback_ledger.py').read_bytes()))
check('source binding',[f['sha256'],f['size'],f['rows']],[rec['prediction_sha256'],rec['sqlite_bytes'],rec['predictions']])
check('readback binding',[f['sha256'],f['size'],f['rows']],[readback['sqlite_sha256'],readback['sqlite_bytes'],readback['predictions']])
native=l.parent/'post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl'
win=native.read_bytes()
check('PC index',digest(win),f['index_sha256'])
rows=[json.loads(x) for x in win.splitlines()]
windows={x['window_id']:x for x in rows}
check('windows',[len(windows),len(rows),f['s0']],[readback['windows']]*3)
check('action total',f['rows'],sum(x['actions'] for x in rows))
manifest=gzip.decompress(decode(field(b'MANIFEST')))
check('manifest',digest(manifest),f['manifest_sha256'])
items=[line.split('\t') for line in manifest.decode().splitlines()]
check('history payloads and order',[(a,e) for a,b,c,e in items]==[(x['payload'],x['payload_sha256']) for x in rows],True)
check('payload total',sum(int(x[1]) for x in items),f['history_bytes'])
packed=decode(field(b'GZIP'))
stream=gzip.decompress(packed)
check('compressed',digest(packed),f['gzip_sha256'])
check('raw',digest(stream),f['stream_sha256'])
meta={k:json.loads(v) for k,v in f['metadata'].items()}
check('metadata',meta=={k:v for k,v in rec.items() if k not in ('predictions','prediction_sha256','sqlite_bytes')},True)
check('schema metadata',[meta[k] for k in ('model','seed','rehearsal','xy_dtype','xy_shape','scores_dtype')],['ndpnet',seed,False,'<f8',[6,60,2],'<f8'])
test=sqlite3.connect(':memory:')
test.execute('PRAGMA temp_store=MEMORY')
for stmt in f['ddl'].values():
 assert stmt.startswith('CREATE TABLE ')
 test.execute(stmt)
test.executemany('INSERT INTO metadata VALUES (?,?)',f['metadata'].items())
pos=0
seen=set()
lo,hi=1.,0.
while pos<len(stream):
 a,b,c=struct.unpack_from('<III',stream,pos)
 pos+=12
 assert 0<a<65536 and (b,c)==(5760,48)
 values=json.loads(stream[pos:pos+a])
 pos+=a
 xy,score=stream[pos:pos+b],stream[pos+b:pos+b+c]
 pos+=b+c
 model,k,ck,key,sdc,anchor,act,ids,old,new,top=values
 x=windows[key]
 assert key not in seen and (model,k,ck,sdc,anchor,act,old,new)==('ndpnet',seed,meta['checkpoint_sha256'],x['sdc_id'],x['anchor'],'S0',None,None)
 assert json.loads(ids)==x['roster']
 seen.add(key)
 sc=struct.unpack('<6d',score)
 assert all(map(math.isfinite,struct.unpack('<720d',xy)+sc))
 assert 0<=min(sc)<=max(sc)<=1 and top==sc.index(max(sc))
 lo,hi=min(lo,min(sc)),max(hi,max(sc))
 test.execute('INSERT INTO predictions VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)',(*values,xy,score))
check('complete S0 key set',seen==set(windows),True)
check('13-column DDL reload',test.execute('SELECT count(*) FROM predictions').fetchone()[0],len(rows))
check('framing',pos,len(stream))
print('finite XY and scores, matching roster, first max and [0,1] observed',len(seen),'expected',len(rows),'score min/max',lo,hi)
f.update(min_score=lo,max_score=hi,verified_rows=len(seen),checkpoint_sha256=meta['checkpoint_sha256'],export_sha256=digest(exp.read_bytes()),ssh=src)
dest=o/('s'+s+'_'+tag)
dest.mkdir()
def put(name,b):
 p=dest/name
 with p.open('xb') as h:h.write(b)
 check(name,digest(p.read_bytes()),digest(b))
put('receipt.json',rc)
put('readback.json',rb)
put('history.tsv',manifest)
put('schema.sql',(';\n'.join(f['ddl'].values())+';\n').encode())
put('metadata_raw.json',pretty(f['metadata']))
put('s0_meta_%s.json'%seed,pretty(meta))
put('s0_rows_%s.gz'%seed,packed)
put('facts.json',pretty(f))
lines=['HOST 10.4.42.243 SEED '+str(seed),'METADATA '+json.dumps(f['metadata']),'ROWS %d STREAM_SHA256 %s WINDOWS %d ZERO_ROW_WINDOWS 0'%(len(seen),digest(stream),len(rows)),'LOCAL_STREAM '+digest(stream),'EXIT 0 LOCAL '+str(dest/('s0_rows_%s.gz'%seed))+' BYTES '+str(len(packed))+' SHA256 '+digest(packed),'SSH '+str(d),'EXPORT_SHA256 '+f['export_sha256'],'SOURCE_SHA256 '+f['sha256'],'RECEIPT_SHA256 '+digest(rc),'RESULT OK']
put('transfer.txt',('\n'.join(lines)+'\n').encode())
print('RESULT: PASS',seed)
