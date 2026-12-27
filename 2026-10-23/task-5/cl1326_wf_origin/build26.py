"""Static repack of authenticated program bytes. No workload imports."""
import ast,hashlib,io,json,zipfile,difflib,sys
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parent
A=T/'cl1314_wfo'
B=T/'cl1323_wf_origin'
C=T/'cl1324_wf_origin'
R=D/'stage'
def sha(b):return hashlib.sha256(b).hexdigest()
def need(x):
    if not x:raise ValueError('preserve')
def wire(x):return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
def get(p,h):
    b=p.read_bytes()
    need(sha(b)==h)
    return b
def save(p,b):
    if p.exists():need(p.read_bytes()==b)
    else:
        p.parent.mkdir(exist_ok=True,parents=True)
        with p.open('xb') as f:f.write(b)
def pack(x):
    z=io.BytesIO()
    with zipfile.ZipFile(z,'w') as q:
        for n,b in sorted(x.items()):q.writestr(zipfile.ZipInfo(n),b)
    return z.getvalue()
def splice(s,a,b,repl):
    i=s.index(a)
    return s[:i]+repl+s[s.index(b,i):]
def edit(s,a,b):
    need(s.count(a)==1)
    return s.replace(a,b)
delta=[]
def diff(n,a,b):
    delta.extend(difflib.unified_diff(a.splitlines(True),b.splitlines(True),'old/'+n,'new/'+n))
manifest=json.loads(get(C/'MANIFEST.json','ada8ae62927a476b2893e9330c3920c449c2e9fe515e4c707ada18cf4e240976'))
with zipfile.ZipFile(io.BytesIO(get(A/'WF_O_ENTRY.zip',manifest['WF_O_ENTRY.zip']))) as z:
    old={k:z.read(k) for k in z.namelist()}
orig=old.pop('FILES.json')
oldmh=sha(orig)
need(oldmh=='1b34aed14ec80fe887a1ed63cb9af2860e5c0913ed2cf07f66c6963004422b5f')
need(len(old)==18 and json.loads(orig)=={k:sha(v) for k,v in old.items()})
entry=old.copy()
def change(n,s):
    diff(n,old[n].decode(),s)
    ast.parse(s)
    entry[n]=s.encode()
    save(D/'changed'/n,entry[n])
seq="""def verify_sequence(g,ok):
    q=g['sequence']
    ok(g['rule']==RULE and g['rule_claims']==RULE_CLAIMS)
    ok(q['run']==g['run']==RUN and q['gpu']==g['gpu'] and q['rule']==RULE)
    ok(q['site_receipt']==g['site_receipt'] and q['shared']==g['shared'])
    ok(q['priority']==g['priority']=='SHARED_O')
    ok(q['amendment']=='04c3c07a98faf65ed54323183f77b3aeed9a528babd7ce99a7372b5d06c012f8')
    ok(q['claims']=='60ef3d8e97a1d93d95f6a097e6976714b288f17bb2dab1859654fa62fe239660')
    ok(all(q[k] is True for k in ('sole_issuer','no_hp_delay','mtr_science_preserved','wf_o_ready')))
    ok(set(q['vram'])=={'wf_mib','growth_mib','reserve_mib'})
    ok(all(type(x) is int and x>0 for x in q['vram'].values()))
    ok(type(q['until_ns']) is int and q['until_ns']>q['from_ns']>0)
    ok(set(q['seconds'])=={'load','forward','io','readback','handover','gap'})
    ok(all(type(x) is int and x>0 for x in q['seconds'].values()))
    ok(sum(q['seconds'].values())<=2*q['seconds']['gap'])

"""
s=splice(old['run.py'].decode(),'def verify_sequence','def verify(mh',seq).replace('mtr06_release','shared')
s=edit(s,'    verify_sequence(g,need)','    verify_sequence(g,need)\n    need(g["sequence"]["from_ns"]<=__import__("time").time_ns()<g["sequence"]["until_ns"])')
s=edit(s,'def gpu_idle():','def gpu_room(gh,ended=()):')
s=edit(s,"    need(row[:3]==['0',GPU,NAME] and int(row[4])>0 and not query('--query-compute-apps=pid'))",
"""    q=read(GRANT,gh)['sequence']
    need(row[:4]==['0',GPU,NAME,'610.57.04'] and int(row[4])>=sum(q['vram'].values()))
    active={int(v) for v in query('--query-compute-apps=pid').split()}
    need(not active.intersection(ended) and __import__('time').time_ns()<q['until_ns'])""")
s=edit(s,'gpu=gpu_idle()','gpu=gpu_room(gh)')
s=edit(s,'    for i,(seed,job) in enumerate(PLAN):','    ended=set()\n    for i,(seed,job) in enumerate(PLAN):')
s=edit(s,'device=gpu_idle()','device=gpu_room(gh,ended)')
s=edit(s,"        need(rc==0)\n        c=receipt", """        need(rc==0 and p.pid not in ended)
        ended.add(p.pid)
        if job=='ORDER':
            active=sp.check_output(['/usr/bin/nvidia-smi','-i','0','--query-compute-apps=pid',
                 '--format=csv,noheader,nounits'],timeout=30,stderr=sp.DEVNULL).split()
            need(not ended.intersection(map(int,active)))
        c=receipt""")
change('run.py',s)
s=edit(old['parent.py'].decode(),"        need(active==[str(os.getpid())])","""        uuid=sp.check_output(['/usr/bin/nvidia-smi','-i','0','--query-gpu=uuid',
                             '--format=csv,noheader,nounits'],timeout=30).decode().strip()
        need(uuid==GPU and active.count(str(os.getpid()))==1 and all(x.isdigit() for x in active))
        need(os.getpid()==self.key['pid'] and torch.cuda.current_device()==0)
        self.gpu_proof=dict(uuid=uuid,own_pid=os.getpid(),others=len(active)-1)""")
s=edit(s,'        self.refs=self.rows=0',"""        self.refs=self.rows=0
        self.summary=dict(references=0,top_changed=0,max30_mm=0.,max60_mm=0.,max_probability=0.,max_top_ade_between_mm=0.)""")
s=edit(s,'        need(ref[\'F_origin\']',"""        a=self.summary
        a['references']+=1
        a['top_changed']+=int(ref['top_changed'])
        for k in ('max30_mm','max60_mm','max_probability'):
            a[k]=max(a[k],ref[k])
        a['max_top_ade_between_mm']=max(a['max_top_ade_between_mm'],ref['top_ade_between_mm'])
        need(ref['F_origin']""")
s=edit(s,'            ev.update(model=self.model','            ev.update(gpu_proof=self.gpu_proof,model=self.model')
s=edit(s,'        else:need(not torch.cuda.is_initialized())',"""        else:
            need(not torch.cuda.is_initialized() and self.summary['references']==self.refs)
            ev['same_input']=self.summary""")
change('parent.py',s)
mb=(json.dumps({n:sha(b) for n,b in entry.items()},sort_keys=True,indent=1)+'\n').encode()
mh=sha(mb)
z=pack(dict(entry,**{'FILES.json':mb}))
zh=sha(z)
save(R/'FILES.json',mb)
save(R/'WF_O_ENTRY.zip',z)
s=get(A/'dispatch.sh',manifest['dispatch.sh']).decode()
stage=splice(s,'gpu_clear()','/usr/bin/python3',"""gpu_shared() {
  local uuid
  uuid=$(/usr/bin/nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)
  test "$uuid" = GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
}
gpu_shared
""").replace('gpu_clear','gpu_shared').replace(oldmh,mh).replace(manifest['WF_O_ENTRY.zip'],zh)
# Use only the authenticated staging part; keep the historical split token for server23.
stage=stage.split('/usr/bin/tmux -L')[0]
stage=stage.replace('test ! -e "/tmp/tmux-$(id -u)/WFO1307a01"\n','')
diff('dispatch.sh',s,stage)
save(R/'dispatch.sh',stage.encode())
s=get(T/'cl1315_wf_first/receipts.py',manifest['receipts.py']).decode()
r=s.replace(oldmh,mh).replace('mtr06_release','shared')
r=edit(r,"    need(auth.verify_original_release_and_priority(g)", """    need(g['priority']==g['sequence']['priority']=='SHARED_O')
    need(g['sequence']['amendment']=='04c3c07a98faf65ed54323183f77b3aeed9a528babd7ce99a7372b5d06c012f8')
    need(auth.verify_original_release_and_priority(g)""")
r=edit(r,"            by_seed[s]=NS", """            proof=c['gpu_proof']
            need(proof['own_pid']==pid and proof['uuid']==GPU and proof['others']>=0)
            need(c['reserved']>=c['peak']>0)
            by_seed[s]=NS""")
r=edit(r,'            z.reread=c',"""            need(c['same_input']['references']==t['references'])
            z.reread=c""")
diff('receipts.py',s,r)
save(R/'receipts.py',r.encode())
binder="RUN='WF-O-CL1307-a01'\nMH="+repr(mh)+"\nRULE="+repr('0d5a15541a8bedce5739d30757863549fe503123f07791b5d398e7d02dc204be')+"\nRULE_CLAIMS="+repr('b23601382495c2b6cf6492740991358c6b87d994a5060a88ae320f52b124dc4e')+"\n"+seq
save(R/'bind_pc.py',binder.encode())
s=get(B/'server23.py',manifest['wf24/server23.py']).decode()
q=s.replace(oldmh,mh).replace(manifest['WF_O_ENTRY.zip'],zh).replace(manifest['dispatch.sh'],sha(stage.encode())).replace(manifest['receipts.py'],sha(r.encode())).replace(manifest['bind_pc.py'],sha(binder.encode())).replace('mtr06_release','shared')
q=splice(q,'def no_device_users','def held','')
q=q.replace('==RUN.encode()', "==(RUN+'-coord').encode()")
q=splice(q,'    # Same deployment','    records=dict',"""    stage=dispatch
    need(stage.count(b'@ZIP_BYTES@')==1 and stage.count(b'@GRANT_BYTES@')==1 and stage.count(b'@GRANT_SHA@')==1)
""")
q=q.replace('    no_device_users()\n    v=', '    auth.event.room()\n    v=').replace('        no_device_users()','        auth.event.room()')
q=edit(q,'    return dict(o_wait=dict(wait',"""    return dict(o_wait=dict(wait""")
diff('server26.py',s,q)
save(R/'server26.py',q.encode())
s=get(B/'event23.py',manifest['wf24/event23.py']).decode()
q=splice(s,"        for key in ('both_original","'continuous_interval'", "        for key in ('shared_schedule',")
q=q.replace('from .server23 import','from .server26 import')
diff('event26.py',s,q)
save(R/'event26.py',q.encode())
save(D/'entry.diff',''.join(delta).encode())
for f in R.glob('*.py'):ast.parse(f.read_bytes(),str(f))
print('entry',mh,'zip',zh)
