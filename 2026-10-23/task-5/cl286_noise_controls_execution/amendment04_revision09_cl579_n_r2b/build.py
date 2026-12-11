from pathlib import Path
import ast,base64,hashlib,json,difflib
C=Path(__file__).resolve().parent;O=C.parent/'amendment04_revision09_cl578_n_r2';R=C/'records';R.mkdir()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,b):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(b)
def save(p,v):put(p,json.dumps(v,indent=2).encode())
brief=C.parent.parent/'cl579_cl286_n_r2_ruling/RULING_CL286_N_R2_JOURNAL_ORDER_AND_ATTACH_CHECK.md'
assert sha(brief)=='7aac68fd07c5a4990759bc95ee5b3446f4acfde1895891cce8d113564928b26a'
save(R/'OLD.json',{str(p):sha(p) for p in O.rglob('*') if p.is_file()})
for p in O.rglob('*'):
 if p.is_file() and not p.is_relative_to(O/'records') and (p.parent!=O or p.name in ('p14_native_driver.py','p14_resume_state.py','p14_resume_transport.py','p14_retry.py','p14_stdin_ssh.py','p14_inventory_remote.py','p14_lock_holder.py','approve_n_r2.py','LOCAL_HELPERS.json','REVIEW_IDENTITIES.json','p14_upload_n.py','PLAN.json','run_saved_local.py')):
  data=p.read_bytes();name=p.relative_to(O).as_posix()
  if name=='p14_resume_state.py':
   s=data.decode().replace('import hashlib,json,os,time,uuid','import hashlib,json,os,time,uuid,re')
   s=s.replace("for p in sorted(self.root.glob('*.json')):","paths=list(self.root.glob('*.json'))\n        numbered=[]\n        for p in paths:\n            match=re.fullmatch(r'([0-9]{6})_([A-Za-z0-9_]+)\\.json',p.name)\n            if not match:raise StopResume('invalid stage filename: '+str(p))\n            numbered.append((int(match[1]),p))\n        numbered.sort(key=lambda row:row[0])\n        if [n for n,p in numbered]!=list(range(1,len(numbered)+1)):raise StopResume('stage sequence gap or duplicate')\n        for number,p in numbered:")
   s=s.replace("p=self.root/('%020d_%s.json'%(time.time_ns(),uuid.uuid4().hex))","p=self.root/('%06d_%s.json'%(len(self.events)+1,event))")
   data=s.encode()
  if name=='p14_native_driver.py':
   s=data.decode().replace("C/'n_resume_records'","C/'n_resume_records_cl579'")
   s=s.replace("        return rc\n    def rpc_snapshot", "        remote=self.remote_snapshot()\n        expected=(1,'ack_timeout') if action=='launch' or hold else (2,'completed')\n        observed=(remote.get('generation'),remote.get('terminal'))\n        write_new(self.rec/('controller_post_'+uuid.uuid4().hex+'.json'),dict(action=action,hold=hold,expected=expected,observed=observed))\n        if observed!=expected:raise StopResume('controller post-state differs: '+str(observed)+' expected '+str(expected))\n        return rc\n    def rpc_snapshot")
   data=s.encode()
  if name in ('PLAN.json','n_payload/PLAN.json'):
   data=data.replace(b'cl578_p14_n_r2_01',b'cl579_p14_n_r2b_01').replace(b'p14nc578_r2_01',b'p14nc579_r2b_01')
  if name not in ('LOCAL_HELPERS.json','REVIEW_IDENTITIES.json','n_payload/PAYLOAD_MANIFEST.json','p14_upload_n.py'):put(C/name,data)
P=C/'n_payload';save(P/'PAYLOAD_MANIFEST.json',{p.relative_to(P).as_posix():sha(p) for p in sorted(P.rglob('*')) if p.is_file()})
members={p.relative_to(P).as_posix():base64.b64encode(p.read_bytes()).decode() for p in P.rglob('*') if p.is_file()}
s=(O/'p14_upload_n.py').read_text(encoding='utf-8');lines=s.splitlines(True)
for node in reversed(ast.parse(s).body):
 if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name) and node.targets[0].id in ('ROOT','MEMBERS'):
  n=node.targets[0].id;lines[node.lineno-1:node.end_lineno]=[n+'='+(repr(members) if n=='MEMBERS' else "Path('/home/thsxw/cl131/cl286_noise_controls_execution/cl579_p14_n_r2b_01')")+'\n']
put(C/'p14_upload_n.py',''.join(lines).encode())
save(C/'LOCAL_HELPERS.json',{n:sha(C/n) for n in json.loads((O/'LOCAL_HELPERS.json').read_bytes())})
save(C/'REVIEW_IDENTITIES.json',{n:sha(C/n) for n in json.loads((O/'REVIEW_IDENTITIES.json').read_bytes())})
s=(O/'test_resume.py').read_text(encoding='utf-8')
s=s.replace("d.controller('attach',True);d.controller('attach',False)","d.remote_snapshot=lambda:dict(generation=1,terminal='ack_timeout')\n    d.controller('attach',True)\n    d.remote_snapshot=lambda:dict(generation=2,terminal='completed')\n    d.controller('attach',False)")
extra='''    # CL579 fixed additional expectations: constant clock, absent/failed attach, sequence negatives.
    import p14_resume_state as S
    saved_clock=S.time.time_ns;S.time.time_ns=lambda:7
    try:
        j=Journal(R/'constant_clock')
        for i in range(12):j.put('event_%02d'%i,dict(index=i))
        reopened=Journal(R/'constant_clock')
        assert [row['data']['index'] for row,h in reopened.events]==list(range(12))
    finally:S.time.time_ns=saved_clock
    results.append(dict(case='k',expected=list(range(12)),observed=[row['data']['index'] for row,h in reopened.events]))
    for name,remote in [('l',dict(generation=0,terminal=None)),('m',dict(generation=1,terminal='failed'))]:
        calls=[]
        fake.main=lambda args:(calls.append(args) or 1)
        d.remote_snapshot=lambda:remote
        stopped=False
        try:d.controller('attach',True)
        except StopResume:stopped=True
        assert stopped and len(calls)==1 and calls[0][-2:]==['--attach','truth_run_01']
        results.append(dict(case=name,expected='StopResume, one attach, zero launch/capture',observed=dict(stopped=stopped,attaches=len(calls))))
    for name,names in [('gap',['000001_a.json','000002_b.json','000004_c.json']),('duplicate',['000001_a.json','000001_b.json'])]:
        folder=R/name;folder.mkdir()
        for filename in names:write_new(folder/filename,dict(event='fixture',data={},at=0,previous=None))
        stopped=False
        try:Journal(folder)
        except StopResume:stopped=True
        assert stopped
        results.append(dict(case=name,expected='stop before action',observed=stopped))
'''
s=s.replace("    write_new(R/'RESULT.json'",extra+"    write_new(R/'RESULT.json'")
s=s.replace("C/'test_resume.py'","C/'test_resume_cl579.py'")
put(C/'test_resume_cl579.py',s.encode())
for p in C.rglob('*.py'):compile(p.read_bytes(),str(p),'exec')
save(R/'BUILD.json',dict(passed=True,brief_sha=sha(brief),scripts={str(p):sha(p) for p in C.rglob('*.py')}))
print('BUILD_OK')
