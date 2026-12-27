"""PC only. Administrative pins and in-memory integration. No phase or host call."""
import hashlib,json,types
from pathlib import Path,PurePosixPath
from types import SimpleNamespace as NS
P=Path(__file__).resolve().parent.parent
T=P.parents[8]
S=P.parent/'first22_r3'
I=T/'cl1330_keyan10/wf/approval22/preflight13/issue_WF7B241_OWN33_A01'
L=T/'cl131_post_seed2_tools/phase_b/ssh_log/10444_10.4.42.241'
def need(v):
    if not v:raise RuntimeError('fixture mismatch')
def H(b):return hashlib.sha256(b).hexdigest()
def read(p,h):
    raw=p.read_bytes()
    need(H(raw)==h)
    return raw
def load(p,h):
    m=types.ModuleType('fixture_'+p.stem)
    exec(compile(read(p,h),p.name,'exec'),vars(m))
    return m
PIN='b4ddf7520d5e1427bcc016de0a8710e0d227b0f2a80dfef0fa2c4eedfbf9f6f5'
m=load(P/'r2/parent241.py',PIN)
hook=load(P.parent/'admin241_pc01/first_service241.py',m.HOOK)
accepted=read(I/'accepted.json',m.ACCEPTED)
m.ROOT=PurePosixPath('/home/thsxw/wf_nuplan_7b_241_a01')
y=m.accepted(accepted)
seal=m.parse(read(T/'cl_mainline_operations_20261222/WF7B_PREINPUT_SEAL_20261222.json',m.SEAL))
old=seal['own_base']
need(seal['analysis']==m.ANALYSIS and seal['item13']==m.ITEM and seal['stage_permit'] is False and seal['truth_join'] is False)
need(seal['analysis_sealed_at']=='2026-12-22T12:17:35.584047+08:00' and old['details']==y)
need(old['accepted']==m.ACCEPTED and old['meta']==m.META and old['stdout']==m.STDOUT and old['log']==10444)
need([old[k] for k in ('source_manifest','historical_selection_anchors','other_files_current','groups')]==[1,3,30,9])
need([(r['system'],r['first_log'],r['exit_log']) for r in seal['systems']]==[(20261006,10266,10267),(20261007,10272,10273),(20261008,10277,10278)])
reservation=m.parse(read(I/'accept.reserved','27d97675c02f11d59703d3c454ed6948b0c1236a5aae6fffef9793d185c29524'))
meta=m.parse(read(L/'meta.json',m.META))
out=read(L/'stdout.txt',m.STDOUT)
need(reservation==dict(n=10444,stdout_sha256=m.STDOUT,ticket_sha256=H(m.pack(y['ticket']))))
need(out==m.pack(y)+b'\n' and meta['rc']==0 and meta['n']==10444 and meta['host']=='10.4.42.241'
     and meta['stdout_sha256']==m.STDOUT and meta['stderr_sha256']==H(b'') and meta['end']==m.parse(accepted)['end'])
need(meta['request_sha256']==m.parse(accepted)['request_sha256']==H((I/'request.sh').read_bytes()))
need(y['root_id']==[2065,34294090,1000090,448] and y['custody_id']==[2065,34294091,1000090,448])
recipe=read(S/'RECIPE.json',m.RECIPE)
cfg=m.parse(recipe)
assets={n:h for h,n in (x.split('\t') for x in read(S/'COLD.tsv',
    'e1a8b04ed614d90db36fd7a383ac9d6b26063f495bbdff44ea31421bdf63ee4c').decode().splitlines())}
item=read(T/'cl_mainline_operations_20261222/WF7B_ITEM13_20261222_r2.md',m.ITEM)
models=read(T/'wayformer_posttraining_ports/policy31/cl1206_7b/supplement9/models.review.json',
            '002c5073e7a1b858f34be8bbdf193909068650d7e54722b9a945f0f270ad968c')
R=m.ROOT=hook.ROOT=PurePosixPath(cfg['root'])
m.Path=PurePosixPath
A=m.A=R/'authority'
sub=R/'custody_before'
def run(fault):
    events=[]
    store={R/'RECIPE.json':recipe,A/'item13.md':item,A/'models.review.json':models}
    def mem(p,h=None):
        b=store[p]
        return m.check(b,h) if h is not None else b
    def exclusive(p,x):
        if p in store:raise FileExistsError()
        store[p]=m.pack(x)
        events.append(p.name)
        return H(store[p])
    def directory(p):
        need(p in (R,sub))
        t=list(y['root_id' if p==R else 'custody_id'])
        if fault=='root' and p==R:t[1]+=1
        return t
    def simple(p):
        t=directory(p)
        return dict(st_dev=t[0],st_ino=t[1])
    def absent(p):
        if p in store:raise ValueError('occupied')
    if fault=='stop':store[sub/'STOP']=b''
    m.absent,m.read,m.put,m.directory=absent,mem,exclusive,directory
    hook.folder_id=simple
    m.os=NS(statvfs=lambda p:NS(f_bavail=0 if fault=='space' else 100,f_frsize=4096,
        f_favail=10,f_flag=0),ST_RDONLY=1)
    m.time=NS(time_ns=lambda:m.SEALED_NS+100)
    trust=NS(tree=lambda root,g:assets)
    peer=dict(cfg['peer'],models={str(n):{} for n in (20261006,20261007,20261008)},sources={'fixture':H(b'code')})
    model=dict(path=str(A/'models.review.json'),sha256=H(models))
    c=dict(cfg,state='BOUND',accepted_storage_contract='owner-approved-s05-accounting',models=model,
           peer=peer,writer_static=dict(cfg['writer_static'],limit_bytes=42))
    if fault=='path':c['invalid']=str(sub/'receipt.json')
    store[R/'inventory.json']=m.pack({'241':c,'142':dict(peer)})
    previous=None
    for stage in ('build','compare'):
        sha=H(stage.encode())
        g=dict(phase=stage,root=str(R),owner='fixture',signed_at='fixture',truth_join=False,
          issue='fixture-'+stage,attempt=1,entry_sha256=m.TRUST,accepted=m.ACCEPTED,analysis=m.ANALYSIS,
          analysis_sealed_ns=m.SEALED_NS,not_before_ns=1,expires_ns=99 if fault=='expired' else m.SEALED_NS+200,
          models=model,exclusive_continuity=fault!='continuity',precheck_before_authorization=True,
          inventory=H(mem(R/'inventory.json')),input_roots=cfg['input_roots'],selected_csv=cfg['selected_csv'],
          s05_limit_bytes=41 if fault=='s05' else 42,required_free_bytes=10,required_inodes=1,
          grant_sha256=sha,s05_sha256=sha,review_sha256=sha,log_sha256=sha,custody_chain_sha256=m.ACCEPTED,
          parent_sha256=PIN,item13_sha256=m.ITEM,analysis_seal_sha256=sha if fault=='seal' else m.SEAL)
        p={k:g[k] for k in ('phase','owner','signed_at','item13_sha256','required_free_bytes','required_inodes')}
        p.update(scope='Wayformer-nuPlan-7b',inventory_sha256=g['inventory'],truth_join=False,attempt=1,prior={})
        if previous:
            g.update(build_done_sha256=previous['done'],build_exit_sha256=sha if fault=='prior' else previous['exit_sha256'])
            p['prior']={'build':previous['done']}
            if fault=='prior_hold':store[m.record('build','hold')]=b''
        store[A/(stage+'.json')]=m.pack(p)
        g['permit']=H(m.pack(p))
        m.check_root(y)
        m.authorize(g,trust)
        m.prior_build(g,y)
        submit=m.put(m.record(stage,'submit'),dict(order=sha))
        if fault=='duplicate':m.put(m.record(stage,'submit'),dict(order=sha))
        s=hook.First241(m.Parent(g,y,hook,submit))
        need(s.verified_first_for_this_process()==g)
        if fault=='twice':s.verified_first_for_this_process()
        ac=dict(phase=stage,permit=g['permit'],inventory=g['inventory'])
        access=m.put(R/(stage+'.access.json'),ac)
        done=m.put(R/(stage+'.done.json'),dict(ac,status='PASS',item13=m.ITEM))
        if fault!='pending':s.commit_private(stage,access,done)
        if fault=='stopped':store[R/(stage+'.stop.json')]=b''
        previous=m.finalize(g,y,submit,1 if fault=='exit' else 0)
    return events
events=run('')
failures=[]
for f in ['seal','root','stop','path','space','s05','expired','duplicate','continuity','twice','pending','stopped','exit','prior','prior_hold']:
    try:run(f)
    except (ValueError,FileExistsError,KeyError):failures.append(f)
    else:raise RuntimeError(f)
try:m.accepted(accepted+b' ')
except ValueError:failures.append('changed_accept')
else:raise RuntimeError('accept')
print(json.dumps(dict(parent=PIN,accepted_sha=m.ACCEPTED,log=10444,events=events,refusals=failures,
     scope='PC administrative receipt plus fake filesystem, time, stages, tickets and resources. No live custody, fork or phase.'),indent=2))
