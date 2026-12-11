import pathlib,subprocess,json,hashlib,shutil,os,stat,time
L=pathlib.Path('/mnt/evo/thsxw/womd_train/cl211_logs');S=pathlib.Path('/mnt/evo/thsxw/womd_probe/stage1');D='/mnt/wd/thsxw/womd_probe_stage1_archive'
assert json.loads((L/'full_exit.json').read_text())['free_bytes']<100000000000
assert (L/'cleanup_result.json').exists() and S.resolve()==S
ssh=['ssh','-i','/home/thsxw/.ssh/id_pull139','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ServerAliveInterval=30','-o','ServerAliveCountMax=10','thsxw@10.4.42.139']
subprocess.run(ssh+['nvidia-smi; hostname; df -B1 /mnt/wd; test ! -e '+D+' && mkdir -- '+D],check=True)
entries=[]
for p in sorted(S.rglob('*')):
 assert p.resolve()==p and not p.is_symlink() and p.stat().st_uid==os.getuid()
 assert p.is_file() or p.is_dir()
 entries.append(dict(path=str(p),relative=str(p.relative_to(S)),kind='file' if p.is_file() else 'directory',bytes=p.stat().st_size,mtime_ns=p.stat().st_mtime_ns,ino=p.stat().st_ino))
files=[r for r in entries if r['kind']=='file'];dirs=[r for r in entries if r['kind']=='directory']
def unoccupied():
 for i in range(0,len(files),100):
  q=subprocess.run(['fuser','--']+[r['path'] for r in files[i:i+100]],capture_output=True)
  assert q.returncode==1,(q.returncode,q.stderr)
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8388608),b''):h.update(b)
 return h.hexdigest()
unoccupied()
manifest=L/'archive_source_sha256.txt'
with manifest.open('x') as f:
 for r in files:
  assert '\n' not in r['relative'] and '\r' not in r['relative'] and '\\' not in r['relative']
  r['sha256']=sha(pathlib.Path(r['path']));f.write(r['sha256']+'  '+r['relative']+'\n')
(L/'archive_inventory.json').write_text(json.dumps(entries,indent=2))
remote='ssh -i /home/thsxw/.ssh/id_pull139 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10'
subprocess.run(['rsync','-a','--stats','-e',remote,str(S)+'/', 'thsxw@10.4.42.139:'+D+'/'],check=True)
assert not (S/'SHA256SUMS_CL211_ARCHIVE.txt').exists()
subprocess.run(['rsync','-a','-e',remote,str(manifest),'thsxw@10.4.42.139:'+D+'/SHA256SUMS_CL211_ARCHIVE.txt'],check=True)
with (L/'archive_destination_verify.log').open('xb') as f:subprocess.run(ssh+['cd '+D+' && sha256sum -c SHA256SUMS_CL211_ARCHIVE.txt'],stdout=f,stderr=subprocess.STDOUT,check=True)
assert {str(p) for p in S.rglob('*')}=={r['path'] for r in entries}
for r in entries:
 p=pathlib.Path(r['path']);st=p.stat();assert p.resolve()==p and (st.st_ino,st.st_size,st.st_mtime_ns)==(r['ino'],r['bytes'],r['mtime_ns'])
unoccupied();before=shutil.disk_usage('/mnt/evo').free
with (L/'archive_source_delete.jsonl').open('x') as log:
 for r in files:
  q=subprocess.run(['rm','--',r['path']],capture_output=True,text=True)
  log.write(json.dumps(dict(action='rm',path=r['path'],rc=q.returncode,stderr=q.stderr))+'\n');log.flush();assert q.returncode==0
 for p in sorted([pathlib.Path(r['path']) for r in dirs]+[S],key=lambda p:len(p.parts),reverse=True):
  assert p.resolve()==p and (p==S or p.is_relative_to(S))
  q=subprocess.run(['rmdir','--',str(p)],capture_output=True,text=True)
  log.write(json.dumps(dict(action='rmdir',path=str(p),rc=q.returncode,stderr=q.stderr))+'\n');log.flush();assert q.returncode==0
result=dict(status='PASS',files=len(files),directories=len(dirs)+1,bytes=sum(r['bytes'] for r in files),manifest_sha256=sha(manifest),source=str(S),destination=D,free_before=before,free_after=shutil.disk_usage('/mnt/evo').free)
(L/'archive_result.json').write_text(json.dumps(result,indent=2));print(json.dumps(result),flush=True)
