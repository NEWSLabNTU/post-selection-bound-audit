import pathlib,json,hashlib,subprocess,os,pickle,shutil,time
R=pathlib.Path('/mnt/evo/thsxw/womd_train');L=R/'cl211_logs'
m=json.loads((L/'cleanup_inventory.json').read_text()); roots=[R/n for n in ('repilot_b','cache_v1','converted_v1','pilot')]
assert m['roots']==list(map(str,roots))
assert json.loads((L/'full_exit.json').read_text())['done']==91
files=[r for r in m['entries'] if r['kind']=='file'];dirs=[r for r in m['entries'] if r['kind']=='directory']
for root in roots:
 assert root.resolve()==root and not root.is_symlink()
 assert {str(p) for p in root.rglob('*')}=={r['path'] for r in m['entries'] if pathlib.Path(r['path']).is_relative_to(root)}
for row in m['entries']:
 p=pathlib.Path(row['path']);assert sum(p.is_relative_to(r) for r in roots)==1
 assert p.resolve()==p and not p.is_symlink()
 st=p.stat();assert st.st_uid==os.getuid() and (st.st_ino,st.st_size,st.st_mtime_ns)==(row['ino'],row['bytes'],row['mtime_ns'])
for root in (R/'repilot_b/converted/00008',R/'converted_v1/00008',R/'pilot/converted/00008'):
 summary=pickle.loads((root/'dataset_summary.pkl').read_bytes());mapping=pickle.loads((root/'dataset_mapping.pkl').read_bytes())
 assert len(summary)==472 and set(summary)==set(mapping)
 assert {p.name for p in root.iterdir()}==set(summary)|{'dataset_summary.pkl','dataset_mapping.pkl','raw_identity.jsonl','conversion_stats.json','conversion_failures.jsonl'}
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8388608),b''):h.update(b)
 return h.hexdigest()
expected={'pilot/cache/womd/training-00008/0.h5':'8d0274e975997978e69eafd0c172cfa41763b85601eafd9ad5e9f9e9e5ed8774a0'}
# Exact frozen bindings, plus the completed CL211 repilot binding.
assert sha(R/'pilot/cache/womd/training-00008/0.h5')=='8d0274e975997978e69eafd0c172cfa41763b85601eafd9ad5e9f9e5ed8774a0'
assert sha(R/'cache_v1/training-00008/0.h5')=='43237d1f5417671273053702468c13f14099f969a11529af1c25491105efde21'
assert sha(R/'repilot_b/cache/training-00008/0.h5')=='db81bce779e9ad1d968619546778aa5533f693bfbfd4b6b485ed5ca9e3a65cf9'
for i in range(0,len(files),100):
 q=subprocess.run(['fuser','--']+[r['path'] for r in files[i:i+100]],capture_output=True)
 assert q.returncode==1,(q.returncode,q.stderr)
# Preserve the immutable raw verification dependency before removing the superseded pilot.
e=L/'dependency_evidence';e.mkdir(exist_ok=False)
raw=(R/'pilot/raw_verification.json').read_bytes();assert json.loads(raw)['status']=='PASS'
(e/'raw_verification.json').write_bytes(raw)
for folder in ('code','full_code'):
 p=L/folder/'paths_cl208.py';s=p.read_text();assert "PILOT=ROOT/'pilot'" in s
 p.write_text(s.replace("PILOT=ROOT/'pilot'","PILOT=ROOT/'cl211_logs/dependency_evidence'"))
before=shutil.disk_usage('/mnt/evo').free
with (L/'cleanup_actions.jsonl').open('x') as log:
 for row in files:
  p=pathlib.Path(row['path']);row['sha256']=sha(p)
  q=subprocess.run(['rm','--',str(p)],capture_output=True,text=True)
  log.write(json.dumps(dict(action='rm',path=str(p),bytes=row['bytes'],sha256=row['sha256'],rc=q.returncode,stderr=q.stderr))+'\n');log.flush()
  assert q.returncode==0
 for p in sorted([pathlib.Path(r['path']) for r in dirs]+roots,key=lambda x:len(x.parts),reverse=True):
  assert p.resolve()==p and (p in roots or any(p.is_relative_to(r) for r in roots))
  q=subprocess.run(['rmdir','--',str(p)],capture_output=True,text=True)
  log.write(json.dumps(dict(action='rmdir',path=str(p),rc=q.returncode,stderr=q.stderr))+'\n');log.flush();assert q.returncode==0
result=dict(status='PASS',deleted_files=len(files),deleted_directories=len(dirs)+len(roots),file_bytes=sum(r['bytes'] for r in files),free_before=before,free_after=shutil.disk_usage('/mnt/evo').free,raw_verification_sha256=hashlib.sha256(raw).hexdigest())
(L/'cleanup_result.json').write_text(json.dumps(result,indent=2));print(json.dumps(result))
