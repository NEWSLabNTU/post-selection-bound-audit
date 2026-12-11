import pathlib,json,hashlib,subprocess,sys,re,datetime,base64
O=pathlib.Path(__file__).resolve().parent;T=O.parents[1];R=O/'p6_original_runlog';R.mkdir();(R/'records').mkdir()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
 with (R/n).open('x',encoding='utf-8') as f:f.write(v if isinstance(v,str) else json.dumps(v,indent=2))
d=T/'DRAFT_CL286_AFTER_SSH_P6_RUN_LOG.md';receipt=(T/'CLAIMS_DRAFT_CL286_AFTER_SSH_P6_RUN_LOG.txt').read_text(encoding='utf-8');assert sha(d)=='55a29ce6ccfa3728fc74c7eebbb6c29f1b39cfdc0c17a396d3582b6548d67bee' and sha(d) in receipt and receipt.strip().endswith('RESULT: PASS')
checks=[]
for l in d.read_text(encoding='utf-8').splitlines():
 if re.match(r'C\d+ \| sha \|',l):
  c,_,p,h=[s.strip() for s in l.split('|')];got=sha(T/p);checks.append(dict(claim=c,path=p,expected=h,observed=got));assert got==h
save('records/step0.json',checks)
remote='''set -e
nvidia-smi
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
import os,stat,json,hashlib,base64,datetime
p='/home/thsxw/cl131/cl286_noise_controls_execution/cl579a_p14_n_r2c_01/cases/N/truth_run_01/run.log'
assert os.path.realpath(p)==p,'unexpected path redirection'
def ident(s):return dict(dev=s.st_dev,ino=s.st_ino,mode=s.st_mode,size=s.st_size,mtime_ns=s.st_mtime_ns,ctime_ns=s.st_ctime_ns)
before=os.lstat(p);assert stat.S_ISREG(before.st_mode)
fd=os.open(p,os.O_RDONLY|os.O_NOFOLLOW)
try:
 opened=os.fstat(fd);assert ident(opened)==ident(before)
 assert opened.st_size<=16777216,'file exceeds predeclared 16 MiB bound'
 with os.fdopen(fd,'rb',closefd=False) as f:raw=f.read(opened.st_size+1)
 after=os.fstat(fd);path_after=os.lstat(p)
 value=dict(path=p,observed_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),before=ident(before),after=ident(after),path_after=ident(path_after),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),stable=ident(before)==ident(after)==ident(path_after) and len(raw)==before.st_size,payload_base64=base64.b64encode(raw).decode(),disposition='single read completed')
 print('CL286_ORIGINAL_LOG '+json.dumps(value),flush=True)
finally:os.close(fd)
PY
'''
save('request.sh',remote)
save('records/plan.json',dict(script_sha256=sha(pathlib.Path(__file__)),request_sha256=sha(R/'request.sh'),time=datetime.datetime.now(datetime.timezone.utc).isoformat(),checks=['exact regular non-symlink resolved path','stable dev/ino/mode/size/mtime/ctime','decoded bytes equals source size','local SHA equals source SHA'],counterexamples=['symlink','changed inode','short payload','one-byte mutation'],limit_bytes=16777216,attempts=1,scope='one run.log only; nvidia-smi first; no remote writes'))
wrapper=T/'cl131_post_seed2_tools/phase_b/ssh_log.py';args=[sys.executable,'-B',str(wrapper),'10.4.42.241','--script',str(R/'request.sh'),'--timeout','90']
save('records/invocation.json',dict(argv=args,wrapper_sha256=sha(wrapper)))
with (R/'records/wrapper.stdout.txt').open('xb') as out,(R/'records/wrapper.stderr.txt').open('xb') as err:q=subprocess.run(args,stdout=out,stderr=err,timeout=110)
save('records/wrapper_exit.json',dict(rc=q.returncode))
text=(R/'records/wrapper.stdout.txt').read_text(encoding='utf-8',errors='replace');match=re.search(r'\[ssh_log\] #(\d+) host=10.4.42.241 rc=(\S+)',text)
if not match:print('UNKNOWN: no wrapper disposition; no retry');raise SystemExit(1)
record=wrapper.parent/'ssh_log'/('%04d_10.4.42.241'%int(match[1]));meta=json.loads((record/'meta.json').read_bytes());save('records/wrapper_record.json',dict(path=str(record),meta=meta))
if meta['rc']!=0:print(json.dumps(dict(transfer='failed',wrapper_record=str(record),meta=meta)));raise SystemExit(1)
rows=[json.loads(l[len('CL286_ORIGINAL_LOG '):]) for l in text.splitlines() if l.startswith('CL286_ORIGINAL_LOG ')];assert len(rows)==1
v=rows[0];raw=base64.b64decode(v.pop('payload_base64'),validate=True)
with (R/'original_run.log').open('xb') as f:f.write(raw)
save('records/source_identity.json',v)
valid=v['stable'] and len(raw)==v['bytes']==v['before']['size'] and sha(R/'original_run.log')==v['sha256']
save('records/validation.json',dict(expected=True,observed=valid,local_sha256=sha(R/'original_run.log'),bytes=len(raw),script_after_sha256=sha(pathlib.Path(__file__))))
assert valid
print(json.dumps(dict(transfer='verified',bytes=len(raw),sha256=sha(R/'original_run.log'),wrapper_record=str(record))))
