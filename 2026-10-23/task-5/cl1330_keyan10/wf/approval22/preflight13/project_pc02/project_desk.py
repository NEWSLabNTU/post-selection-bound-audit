"""PC-only proposal. Does not grant authorization or transmit requests.
A signed comparison acceptance, review and new project grant must come first.
"""
import base64,hashlib,os,shlex,sys,types,zipfile,io
from pathlib import Path
D=Path(__file__).resolve().parent
P=D.parent
I=D/'issue_WF7B241_PROJECT_A01'
L='20be8fee82ad2414ec430f876d6e4aaf0d3b57954a18eb0259cbaddc0ca3a83c'
PRE='d13ecd3472099ce087bd070b3796280f6a0efd1ddf8715e678901bd87b697c33'
FINISH='18c717010ed2d21dc20129fddd6644879100d1a8a76784b779cd55ff646bd726'
METER='b01b6ede4c1d2bee688dbdd99134999a75bd3e7885552ef0d4bf13d94fae25ca'
def need(ok):
    if not ok:raise ValueError('HOLD')
def H(b):return hashlib.sha256(b).hexdigest()
def compare():
    path=P/'compare01/compare_desk.py'
    raw=path.read_bytes()
    need(H(raw)==PRE)
    mod=types.ModuleType('previous')
    mod.__file__=str(path)
    exec(compile(raw,str(path),'exec'),vars(mod))
    return mod
old=compare()
O=old.O
pack,exact,obj,pin,put=old.pack,old.exact,old.obj,old.pin,old.put
ns,prompt,response=old.ns,old.prompt,old.response
require_document=old.require_document
def constants():
    import ast
    z=ast.parse(exact(D/'launch_project.py',L))
    return types.SimpleNamespace(**{n.targets[0].id:ast.literal_eval(n.value) for n in z.body
        if isinstance(n,ast.Assign) and isinstance(n.value,(ast.Constant,ast.Dict))})
c=constants()
def basis():
    first,prev=old.basis()
    for name in ('PAIR','PY','ITEM','SEAL','INST','ACC','PARENT','FIRST_ORDER','PREVIOUS','PREVIOUS_FINISH','JOINT'):
        need(getattr(c,name)==getattr(old.c,name))
    need(c.BUILD_METER==old.c.METER and c.FINISH==FINISH and c.METER==METER)
    p=old.old.SITE/'project_pc01'
    sw={'launch_project.py':exact(D/'launch_project.py',L),
        'project_parent.py':exact(old.old.SITE/'project_pc02/project_parent.py',FINISH),
        'meter_project.py':exact(p/'meter_project.py',METER)}
    archive=exact(p.parents[1]/'first22_r2/PROJECT_ONLY.zip',c.CL131)
    with zipfile.ZipFile(io.BytesIO(archive)) as z:
        need(sorted(z.namelist())==sorted('cl131/'+k for k in c.THREE) and len(c.THREE)==3)
        for name,h in c.THREE.items():
            b=z.read('cl131/'+name)
            need(H(b)==h)
            sw['project_lib/cl131/'+name]=b
    return first,prev,sw
def prior(first,prev,accepted_sha):
    raw=exact(old.I/'accepted.json',pin(accepted_sha))
    x=obj(raw)
    order=pin(x['order'])
    need(raw==pack(x) and x['project_permit'] is False and x['truth_join'] is False)
    g=obj(exact(old.I/'order.json',order))
    need(g['phase']=='compare' and g['issue']==old.c.ISSUE)
    b=old.prior(first,g['build_accepted_sha256'])
    job=old.derive(first,prev,b,g['grant_sha256'],g['review_sha256'],g['signed_at'],g['owner'])
    need(H(job['authority/compare01.order'])==order and g['log_sha256']==H(b))
    o,r,t=(x[k] for k in ('begin','ready','terminal'))
    need(o['n']<r['n']<t['n'])
    (begin,bm),(ready,rm)=old.verify_ready(job,order,o['n'],o['stdout'],r['n'],r['stdout'])
    need((o,r)==(bm,rm) and (old.I/'ready.json').read_bytes()==pack(dict(begin=bm,ready=rm)))
    script=old.render(job,'collect',order,begin['placement'])
    need(script==(old.I/'collect.sh').read_bytes())
    end,em=old.response(script,t['n'],t['stdout'])
    need(t==em and x['receipt']==end)
    closed=old.checked_end(end,begin,ready)
    need((old.I/'accept.reserved').read_bytes()==pack(dict(order=order,receipt=closed,n=t['n'])))
    return job,raw
def budget_fields(raw):
    # Proposed numbers must be set and authenticated in the later grant.
    # A screen is a sufficient check, never a new promise or a preallocation.
    fields=obj(raw)
    need(set(fields)=={'budget','screen_bytes','screen_inodes'} and pack(fields)==raw)
    b=fields['budget']
    need(set(b)=={'stage','dev','interval_ms','limit_bytes','added_bytes','added_inodes',
                  'unreflected_bytes','unreflected_inodes'})
    need(b['stage']=='project' and b['dev']==2065 and b['interval_ms']==10000 and b['limit_bytes']==137438953472)
    need(all(type(v) is int and v>=0 for k,v in b.items() if k!='stage'))
    need(b['added_bytes']>0 and b['added_inodes']>=4833)
    for dim in ('bytes','inodes'):
        val=fields['screen_'+dim]
        need(type(val) is int and val>=b['added_'+dim]+b['unreflected_'+dim])
    return fields
def derive(job,software,prior_bytes,grant_sha,review_sha,signed_at,owner,allocation):
    start=ns(signed_at)
    need(owner.strip() and len(owner)<=128)
    v=budget_fields(allocation)
    budget=v['budget']
    prev=obj(prior_bytes)
    y=prev['receipt']
    need(start>y['ended_ns'] and y['status']=='COMPLETE' and y['wait_rc']==0)
    checked=y['checked']
    need(checked['pass'] is True and checked['windows']==4817 and checked['bits_checked']==144510)
    g=obj(job['authority/compare01.order'])
    need(prev['order']==H(job['authority/compare01.order']) and g['issue']==old.c.ISSUE)
    need(grant_sha not in (old.GRANT,g['grant_sha256']))
    permit=obj(job['authority/compare.json'])
    common=dict(phase='project',signed_at=signed_at,owner=owner,
        required_free_bytes=budget['added_bytes']+budget['unreflected_bytes'],
        required_inodes=budget['added_inodes']+budget['unreflected_inodes'],
        accepted_comparison=pin(checked['comparison_sha256']))
    permit.update(common,prior={'build':pin(g['build_done_sha256']),'compare':pin(y['done'])})
    g.update(common,issue=c.ISSUE,not_before_ns=start,expires_ns=start+7200*10**9,
        grant_sha256=pin(grant_sha),review_sha256=pin(review_sha),log_sha256=H(prior_bytes),
        permit=H(pack(permit)),launcher=L,finish=FINISH,s05_sha256=H(pack(budget)),
        screen_bytes=v['screen_bytes'],screen_inodes=v['screen_inodes'],
        project_parent_sha256=FINISH,meter_sha256=METER,project_only_sha256=c.CL131,
        compare_order=prev['order'],compare_accepted_sha256=H(prior_bytes),
        compare_done_sha256=pin(y['done']),compare_exit_sha256=pin(y['exit_sha256']),
        compare_receipt_sha256=pin(y['receipt_sha256']))
    return dict(software,**{'authority/project.json':pack(permit),'authority/project01.order':pack(g),
        'authority/project01.s05':pack(budget),'authority/project01.compare':prior_bytes})
def render(files,op,order_pin,placement=None):
    need(H(files['authority/project01.order'])==pin(order_pin))
    main=files['launch_project.py']
    need(H(main)==L)
    intro=['import hashlib,base64,sys,json','try:','    b='+repr(main),
      '    if hashlib.sha256(b).hexdigest()!='+repr(L)+':raise ValueError()',
      '    m={}','    exec(compile(b,"launch_project.py","exec"),m)']
    data=b''
    if op=='start':
        data=pack({k:base64.b64encode(v).decode('ascii') for k,v in files.items()})
        call='m["place"](json.loads(base64.b64decode(sys.stdin.buffer.read(),validate=True)),'+repr(order_pin)+')'
    elif op=='status':call='m["state"]('+repr(order_pin)+')'
    elif op=='collect':call='m["collect"]('+repr(order_pin)+','+repr(pin(placement))+')'
    else:raise ValueError()
    code='\n'.join(intro+['    out='+call,'    sys.stdout.buffer.write(m["pack"](out)+b"\\n")',
                         'except BaseException:','    print("HOLD",flush=True)','    sys.exit(1)'])
    return prompt(code,data)
def checked_start(y,g,order):
    need(y['issue']==c.ISSUE and y['order']==order and y['status'] in ('STARTED','READY'))
    a=y['began']
    need(a['order']==order and a['placement']==pin(y['placement']) and a['session']==c.ISSUE)
    need(type(a['pid']) is int and a['pid']>1 and g['not_before_ns']<=a['began_ns']<g['expires_ns'])
    need(y['access']==H(pack(dict(inventory=c.PAIR,phase='project',permit=g['permit']))+b'\n'))
    pin(y['spent'])
def checked_end(y,begin,ready):
    digest=pin(y['receipt_sha256'])
    need(digest==ready['receipt_sha256'] and H(pack({k:v for k,v in y.items() if k!='receipt_sha256'}))==digest)
    need(all(y[k]==begin[k]==ready[k] for k in ('began','access','spent','order','issue')))
    need(y['status']=='COMPLETE' and type(y['wait_rc']) is int and y['wait_rc']==0 and y['samples']>=2)
    need(y['ended_ns']>=y['began']['began_ns'] and y['pid']>1)
    for k in ('exit_sha256','done','pending','summary_sha256','trace_sha256'):pin(y[k])
    gate=y['checked']
    need(set(gate)=={'project_pin','pass','batch_sha256','manifest_sha256'} and gate['pass'] is True)
    z=gate['project_pin']
    need(set(z)=={'windows','actions','cache_sha256','projection_sha256','common_sha256',
                  'comparison_sha256','preflight_sha256'})
    need(z['windows']==4817 and type(z['actions']) is int and z['actions']>=4817)
    for k,v in z.items():
        if k.endswith('sha256'):pin(v)
    pin(gate['batch_sha256'])
    need(pin(gate['manifest_sha256'])!=z['cache_sha256'])
    return digest
def prepare(files,order):
    import time
    g=obj(files['authority/project01.order'])
    need(g['not_before_ns']<=time.time_ns()<g['expires_ns'] and not os.path.lexists(I))
    start=render(files,'start',order)
    status=render(files,'status',order)
    I.mkdir()
    put(I/'order.json',files['authority/project01.order'])
    put(I/'permit.json',files['authority/project.json'])
    put(I/'budget.json',files['authority/project01.s05'])
    put(I/'status.sh',status)
    put(I/'start.sh',start)
    print('PREPARED, transmit start once',H(start),'read-only status',H(status))
def verify_ready(files,order,start_n,start_h,ready_n,ready_h):
    need(I.resolve(strict=True)==I and (I/'order.json').read_bytes()==files['authority/project01.order'])
    need((I/'permit.json').read_bytes()==files['authority/project.json'] and (I/'budget.json').read_bytes()==files['authority/project01.s05'])
    g=obj(files['authority/project01.order'])
    out=[]
    need(obj(files['authority/project01.compare'])['terminal']['n']<int(start_n)<int(ready_n))
    for op,n,h,status in [('start',start_n,start_h,'STARTED'),('status',ready_n,ready_h,'READY')]:
        script=render(files,op,order)
        need(script==(I/(op+'.sh')).read_bytes())
        y,meta=response(script,n,h)
        checked_start(y,g,order)
        need(y['status']==status)
        out.append((y,meta))
    need(all(out[0][0][k]==out[1][0][k] for k in ('order','began','placement','spent','access')))
    return out
def main(a):
    need(sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode and not sys.flags.optimize)
    first,prev,software=basis()
    print('PC software only, no accepted comparison or grant asserted',c.ISSUE,'unused',not os.path.lexists(I))
    if a==['verify']:return
    op,accepted_sha,review,review_sha,grant,sha,at,owner,allocation_path,alloc_sha,*rest=a
    previous,raw=prior(first,prev,accepted_sha)
    comparison=pin(obj(raw)['receipt']['checked']['comparison_sha256'])
    require_document(review,review_sha,[accepted_sha,obj(raw)['order'],comparison])
    require_document(grant,sha,[accepted_sha,review_sha,c.ISSUE,H(Path(__file__).read_bytes()),L,FINISH,
                                METER,c.PAIR,c.ITEM,c.SEAL,c.JOINT,c.CL131,pin(alloc_sha),comparison])
    p=Path(allocation_path).resolve(strict=True)
    need(p.parent in (D,O))
    job=derive(previous,software,raw,sha,review_sha,at,owner,exact(p,alloc_sha))
    order=H(job['authority/project01.order'])
    print('order',order,'permit',H(job['authority/project.json']),'budget',H(job['authority/project01.s05']))
    if op=='review' and not rest:return
    need(rest and pin(rest[0])==order)
    if op=='prepare' and len(rest)==1:return prepare(job,order)
    need((op=='terminal' and len(rest)==5) or (op=='accept' and len(rest)==7))
    (begin,bm),(ready,rm)=verify_ready(job,order,*rest[1:5])
    script=render(job,'collect',order,begin['placement'])
    if op=='terminal':
        put(I/'ready.json',pack(dict(begin=bm,ready=rm)))
        put(I/'collect.sh',script)
        print('READY, administrative terminal only',H(script))
        return
    need((I/'ready.json').read_bytes()==pack(dict(begin=bm,ready=rm)) and (I/'collect.sh').read_bytes()==script)
    end,em=response(script,*rest[5:])
    need(em['n']>rm['n'])
    closed=checked_end(end,begin,ready)
    need(end['checked']['project_pin']['comparison_sha256']==comparison)
    put(I/'accept.reserved',pack(dict(order=order,receipt=closed,n=em['n'])))
    out=pack(dict(begin=bm,ready=rm,terminal=em,order=order,receipt=end,send_history_permit=False,truth_join=False))
    put(I/'accepted.json',out)
    print('administrative 241 project accepted',H(out))
if __name__=='__main__':main(sys.argv[1:])
