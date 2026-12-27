nvidia-smi --query-gpu=uuid,memory.used --format=csv,noheader
set -eu
nice -n 19 python3 -I -B - 08 <<'PY'
from pathlib import Path
import subprocess,base64,datetime as dt,gzip,hashlib,json,os,re,shutil,sqlite3,struct,sys
def now(): return dt.datetime.now().astimezone().isoformat()
def digest(b): return hashlib.sha256(b).hexdigest()
def filehash(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for chunk in iter(lambda:f.read(8388608),b''): h.update(chunk)
 return h.hexdigest()
def check(k,obs,exp):
 print('CHECK',k,'observed',obs,'expected',exp,flush=True)
 if obs!=exp: raise ValueError(k)
def b64(b):return base64.b64encode(b).decode()
def stamp(p):return dt.datetime.fromtimestamp(p.stat().st_mtime).astimezone().isoformat()
def safe(p,base):
 assert p.resolve()==p and base in p.parents and p.is_file(),p
 return p
w=Path('/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203')
s=sys.argv[1]
seed=int('202610'+s)
root={'06':w,'07':Path.home()/'ndpnet_densetnt_evalprep_20261203_s07_20261210','08':Path(str(w)+'_s08_20261211')}[s]
r={'06':w/'runtime/ndp06_formal_20261209','07':root/'runtime_s07_formal_20261210','08':root}[s]
log=safe(r/('run.log' if s=='07' else 'production.log'),root)
ex=safe(r/'exit.txt',root)
info=dict(seed=seed,root=str(root),start=now(),exit_path=str(ex),exit_mtime=stamp(ex),log=str(log),log_birth=subprocess.check_output(['stat','-c','%w',str(log)]).decode().strip(),nice=os.nice(0))
check('nice',info['nice'],19)
info['exit']=ex.read_text().strip()
check('exit',info['exit'],'EXIT 0' if s=='08' else '0')
lines=log.read_bytes().splitlines(keepends=True)
marker='NDP'+s+'_FORMAL_READBACK_COMPLETE'
check('marker',lines[-1].decode().strip().split()[0],marker)
info['marker']=lines[-1].decode().strip()
rb,=[l for l in lines if l.startswith(b'{"result":')]
readback=json.loads(rb)
info.update(readback_sha256=digest(rb),log_sha256=filehash(log),readback_line=lines.index(rb)+1,readback_b64=b64(rb))
check('readback',[readback[k] for k in ('result','seed','model','sample')],['PASS',seed,'ndpnet',False])
out=root/('ledger_ndpnet_'+str(seed))
db=safe(out/'predictions.sqlite',root)
receipt=safe(out/'receipt.json',root)
raw=receipt.read_bytes()
rec=json.loads(raw)
result,=[json.loads(l[14:]) for l in lines if l.startswith(b'LEDGER_RESULT ')]
check('logged_receipt',rec==result,True)
info.update(database=str(db),receipt=str(receipt),receipt_sha256=digest(raw),receipt_b64=b64(raw))
print('RECEIPT',digest(raw),flush=True)
def stat():return (db.stat().st_ino,db.stat().st_size,db.stat().st_mtime_ns)
def sidecars():return [a for a in ('-wal','-journal','-shm') if os.path.lexists(str(db)+a)]
check('sidecars',sidecars(),[])
before=stat()
info.update(size=before[1],hash_start=now())
print('HASH_START',info['hash_start'],flush=True)
info.update(sha256=filehash(db),hash_end=now())
print('HASH_END',info['hash_end'],flush=True)
for k,val,other in [('sqlite_bytes',before[1],'sqlite_bytes'),('prediction_sha256',info['sha256'],'sqlite_sha256')]:
 check(k,[val,readback[other]],[rec[k]]*2)
conn=sqlite3.connect(db.as_uri()+'?mode=ro&immutable=1',uri=True)
conn.execute('PRAGMA temp_store=MEMORY')
conn.execute('PRAGMA query_only=ON')
ddl=dict(conn.execute("SELECT name,sql FROM sqlite_master WHERE type='table' AND name IN ('metadata','predictions')"))
meta=dict(conn.execute('SELECT key,value FROM metadata'))
check('metadata',all(json.loads(v)==rec[k] for k,v in meta.items()),True)
columns=[a[1] for a in conn.execute("PRAGMA table_info('predictions')")]
check('columns',columns,'model seed checkpoint_sha256 window_id sdc_id anchor action consumed_ids outgoing incoming top_index xy60 scores'.split())
info.update(ddl=ddl,metadata=meta,columns=columns)
info['rows']=conn.execute('SELECT count(*) FROM predictions').fetchone()[0]
check('rows',[info['rows'],readback['predictions']],[rec['predictions']]*2)
stream=bytearray()
n=0
for row in conn.execute("SELECT * FROM predictions WHERE action='S0' ORDER BY window_id"):
 a=json.dumps(row[:11],separators=(',',':')).encode()
 b,c=row[11:]
 stream.extend(struct.pack('<III',len(a),len(b),len(c))+a+b+c)
 n+=1
conn.close()
check('S0',n,readback['counts']['S0'])
check('stable_db',stat(),before)
check('sidecars_end',sidecars(),[])
packed=gzip.compress(bytes(stream),compresslevel=4,mtime=0)
info.update(s0=n,stream_sha256=digest(stream),gzip_sha256=digest(packed),compressed_bytes=len(packed),stream_bytes=len(stream))
idx=safe(root/'native_v1/windows.jsonl',root)
adapter=safe(w/'entry'/('predict_ledger_243_ndpnet.py' if s=='06' else 'predict_ledger_243_ndpnet_s07_progress.py'),w)
desc=safe(w/'entry/scenario_descriptor_set.pb',w)
info.update(adapter=str(adapter),adapter_sha256=filehash(adapter),index=str(idx),index_sha256=filehash(idx),descriptor=str(desc),descriptor_sha256=filehash(desc),actions_sha256=filehash(safe(w/'entry/shared_actions.py',w)),verifier_sha256=filehash(safe(w/'entry/readback_ledger.py',w)))
check('adapter',info['adapter_sha256'],rec['adapter_sha256'])
check('index',[info['index_sha256'],readback['index_sha256']],[rec['action_table_sha256']]*2)
check('actions',info['actions_sha256'],rec['action_code_sha256'])
manifest=bytearray()
total=0
for line in idx.read_bytes().splitlines():
 x=json.loads(line)
 name=x['payload']
 assert re.fullmatch(r'payloads/[0-9a-f]+\.pb\.gz',name),name
 blob=safe(idx.parent/name,idx.parent).read_bytes()
 un=digest(gzip.decompress(blob))
 if un!=x['payload_sha256']: raise ValueError((name,un,x['payload_sha256']))
 total+=len(blob)
 manifest.extend(('%s\t%d\t%s\t%s\n'%(name,len(blob),digest(blob),un)).encode())
check('history_windows',manifest.count(b'\n'),n)
info.update(history_bytes=total,manifest_sha256=digest(manifest),free_bytes=shutil.disk_usage(root).free,finish=now())
print('FACTS',json.dumps(info,sort_keys=True))
print('MANIFEST',b64(gzip.compress(bytes(manifest),mtime=0)))
print('GZIP',b64(packed))
print('END',seed)
PY
