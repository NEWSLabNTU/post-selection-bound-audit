from pathlib import Path
import hashlib,json,ast,base64
C=Path(__file__).resolve().parent;O=C.parent/'amendment04_revision09_cl579_n_r2b';R=C/'records';R.mkdir()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,b):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(b)
def save(p,v):put(p,json.dumps(v,indent=2).encode())
brief=C.parent.parent/'cl579a_cl286_n_r2b_ruling/RULING_CL286_N_R2B_JOURNAL_DIAGNOSTIC.md'
assert sha(brief)=='998923ac42ae5e37a9322ef96a251a5800b0f0a8e75549eb80d485527add6b2d'
save(R/'OLD.json',{str(p):sha(p) for p in O.rglob('*') if p.is_file()})
replacement='''    def __init__(self,root):
        self.root=Path(root);self.root.mkdir(parents=True,exist_ok=True);self.events=[];self.broken=[]
        paths=sorted(self.root.glob('*.json'));numbered=[];observed=[];invalid=[]
        for p in paths:
            match=re.fullmatch(r'([0-9]{6})_([A-Za-z0-9_]+)\\.json',p.name)
            if not match:invalid.append(p)
            else:numbered.append((int(match[1]),p));observed.append(int(match[1]))
        def stop(category,involved):
            files=[dict(path=str(p),bytes=p.stat().st_size,sha256=sha(p)) for p in involved]
            write_new(self.root.parent/('incomplete_records_'+uuid.uuid4().hex+'.json'),dict(category=category,files=files,observed_sequences=observed,decision='stop; originals preserved'))
            raise StopResume(category)
        if invalid:stop('invalid_filename',invalid)
        numbered.sort(key=lambda row:row[0])
        if [n for n,p in numbered]!=list(range(1,len(numbered)+1)):stop('sequence_gap_or_duplicate',paths)
        for number,p in numbered:
            try:
                row=json.loads(p.read_bytes())
                if set(row)!={'event','data','at','previous'}:raise ValueError('incomplete stage record')
            except (ValueError,UnicodeError):stop('incomplete_json',[p])
            expected=self.events[-1][1] if self.events else None
            if row['previous']!=expected:stop('chain_conflict',[p])
            self.events.append((row,sha(p)))
'''
skip={'build.py','deliver.py','test_resume_cl579.py','LOCAL_HELPERS.json','REVIEW_IDENTITIES.json','p14_upload_n.py'}
for p in O.rglob('*'):
 if not p.is_file() or p.is_relative_to(O/'records') or (p.parent==O and p.name in skip):continue
 rel=p.relative_to(O);data=p.read_bytes()
 if rel.as_posix()=='n_payload/PAYLOAD_MANIFEST.json':continue
 if rel.as_posix()=='p14_resume_state.py':
  s=data.decode();a=s.index('    def __init__');b=s.index('    def get',a);data=(s[:a]+replacement+s[b:]).encode()
 if rel.as_posix()=='p14_native_driver.py':data=data.replace(b'n_resume_records_cl579',b'n_resume_records_cl579a')
 if rel.as_posix() in ('PLAN.json','n_payload/PLAN.json'):
  data=data.replace(b'cl579_p14_n_r2b_01',b'cl579a_p14_n_r2c_01').replace(b'p14nc579_r2b_01',b'p14nc579a_r2c_01')
 put(C/rel,data)
P=C/'n_payload';save(P/'PAYLOAD_MANIFEST.json',{p.relative_to(P).as_posix():sha(p) for p in P.rglob('*') if p.is_file()})
members={p.relative_to(P).as_posix():base64.b64encode(p.read_bytes()).decode() for p in P.rglob('*') if p.is_file()}
s=(O/'p14_upload_n.py').read_text(encoding='utf-8');lines=s.splitlines(True)
for node in reversed(ast.parse(s).body):
 if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name) and node.targets[0].id in ('ROOT','MEMBERS'):
  n=node.targets[0].id;lines[node.lineno-1:node.end_lineno]=[n+'='+(repr(members) if n=='MEMBERS' else "Path('/home/thsxw/cl131/cl286_noise_controls_execution/cl579a_p14_n_r2c_01')")+'\n']
put(C/'p14_upload_n.py',''.join(lines).encode())
save(C/'LOCAL_HELPERS.json',{n:sha(C/n) for n in json.loads((O/'LOCAL_HELPERS.json').read_bytes())})
save(C/'REVIEW_IDENTITIES.json',{n:sha(C/n) for n in json.loads((O/'REVIEW_IDENTITIES.json').read_bytes())})
s=(O/'test_resume_cl579.py').read_text(encoding='utf-8')
s=s.replace("        stopped=False\n        try:Journal(folder)","        fixture_hashes={str(p):sha(p) for p in folder.glob('*.json')}\n        prior_diagnostics=set(R.glob('incomplete_records_*.json'))\n        stopped=False\n        try:Journal(folder)")
s=s.replace("        assert stopped\n        results.append(dict(case=name,expected='stop before action'", "        assert stopped\n        assert {str(p):sha(p) for p in folder.glob('*.json')}==fixture_hashes\n        assert len(set(R.glob('incomplete_records_*.json'))-prior_diagnostics)==1\n        results.append(dict(case=name,expected='stop before action'")
extra='''    folder=R/'n';folder.mkdir();stages=folder/'stages';stages.mkdir()
    bad=stages/'000001_local_ready.json';bad.write_bytes(b'{"event":');original_hash=sha(bad);stopped=False
    try:Journal(stages)
    except StopResume:stopped=True
    diagnostics=list(folder.glob('incomplete_records_*.json'))
    assert stopped and sha(bad)==original_hash and len(diagnostics)==1
    diagnostic=json.loads(diagnostics[0].read_bytes());assert diagnostic['category']=='incomplete_json'
    results.append(dict(case='n',expected='stop; unchanged bytes; one incomplete_json diagnostic',observed=diagnostic))
'''
s=s.replace("    write_new(R/'RESULT.json'",extra+"    write_new(R/'RESULT.json'")
put(C/'test_resume_cl579a.py',s.encode())
for p in C.rglob('*.py'):compile(p.read_bytes(),str(p),'exec')
save(R/'BUILD.json',dict(passed=True,brief_sha256=sha(brief),scripts={str(p):sha(p) for p in C.rglob('*.py')}));print('BUILD_OK')
