"""PC proposal only. One compare after a separately confirmed build.
This module never contacts a station or authorizes an operation. Caller must
check signed scope, approved exact bytes, live timing and custody externally.
"""
import base64,datetime,hashlib,json,os,re,shlex,sys,types
from pathlib import Path
D=Path(__file__).resolve().parent
P=D.parent
I=D/'issue_WF7B241_COMPARE_A01'
L='119a8056d6e1ce924eb9d7a78173b08a1e760b6d7ae0ae19c72f28a16c69bfaa'
FINISH='d5c36fe67840b87fcb15d2b9e8dada0fd62afe9b1fc46f87f2bb9f50214a6dac'
PRE='d68da0568b4162c120f647404441f1e78bc8e38ceaf07b4998d3359b43ca8cde'
GRANT='4cd02008691ef2d46a1876ef294adbe225c770734daad3a790a0df12ef6ae642'
START='55abf5c9cb1c2813cd92fb9b71f13c6ec9b9461de310d4bbe0907f88347d2ad0'
META='8580eee5f21dfec1c1c14f374abc4398f6a8ab96e3b4f73042528e872c7fc9f4'
def need(v):
    if not v:raise ValueError('HOLD')
def H(b):return hashlib.sha256(b).hexdigest()
def build():
    p=P/'build01/build_desk.py'
    b=p.read_bytes()
    need(H(b)==PRE)
    m=types.ModuleType('previous')
    m.__file__=str(p)
    exec(compile(b,str(p),'exec'),vars(m))
    return m
old=build()
O=old.O
pack,exact,obj,pin,put=old.pack,old.exact,old.obj,old.pin,old.put
ns,prompt,response=old.ns,old.prompt,old.response
def constants():
    import ast
    z=ast.parse(exact(D/'launch_compare.py',L))
    return types.SimpleNamespace(**{n.targets[0].id:ast.literal_eval(n.value) for n in z.body
          if isinstance(n,ast.Assign) and isinstance(n.value,ast.Constant)})
c=constants()
def basis():
    files=old.basis()
    old.authorized_document(O/'WF7B241_BUILD_A01.md',GRANT)
    first=old.derive(files,GRANT,'2026-12-22T12:41:02+08:00','Mainline-01a278fd-delegated-WF7B241')
    need(H(first['authority/build01.order'])==c.FIRST_ORDER)
    need(c.PREVIOUS==old.L and c.PREVIOUS_FINISH==old.FINISH)
    for name in ('PAIR','PY','METER','ITEM','SEAL','INST','ACC','PARENT'):
        need(getattr(c,name)==getattr(old.c,name))
    exact(O/'WF7B_JOINT_SEAL_20261222.json',c.JOINT)
    for op in ('start','status'):
        need((old.I/(op+'.sh')).read_bytes()==old.render(first,op,c.FIRST_ORDER))
    return first,{'launch_compare.py':exact(D/'launch_compare.py',L),
                  'finish_compare.py':exact(old.SITE/'finish_compare_pc01/finish_compare.py',FINISH)}
def prior(first,h):
    raw=exact(old.I/'accepted.json',pin(h))
    x=obj(raw)
    need(raw==pack(x) and x['order']==c.FIRST_ORDER and x['compare_permit'] is False and x['truth_join'] is False)
    b,r,t=x['begin'],x['ready'],x['terminal']
    need(b['n']==10448 and b['stdout']==START and b['meta']==META and 10449<r['n']<t['n'])
    (begin,bm),(ready,rm)=old.verify_ready(first,c.FIRST_ORDER,10448,START,r['n'],r['stdout'])
    need((b,r)==(bm,rm) and (old.I/'ready.json').read_bytes()==pack(dict(begin=bm,ready=rm)))
    script=old.render(first,'collect',c.FIRST_ORDER,begin['placement'])
    need(script==(old.I/'collect.sh').read_bytes())
    end,em=old.response(script,t['n'],t['stdout'])
    need(t==em and x['receipt']==end)
    closed=old.checked_end(end,begin,ready)
    need((old.I/'accept.reserved').read_bytes()==pack(dict(order=c.FIRST_ORDER,receipt=closed,n=t['n'])))
    return raw

def require_document(path,h,fields):
    p=Path(path).resolve(strict=True)
    need(p.parent==O and p.suffix=='.md')
    text=exact(p,pin(h)).decode('utf8')
    lines=p.with_name('CLAIMS_'+p.stem+'.txt').read_text('utf8').splitlines()
    need('draft sha256 after fill: '+h in lines and lines[-1]=='RESULT: PASS')
    need(all(x in text for x in fields))

def derive(first,software,prior_bytes,grant_sha,review_sha,signed_at,owner):
    need(grant_sha!=GRANT and owner.strip() and len(owner)<=128)
    start=ns(signed_at)
    previous=obj(prior_bytes)
    y=previous['receipt']
    need(start>y['ended_ns'] and y['status']=='COMPLETE' and y['wait_rc']==0)
    g=obj(first['authority/build01.order'])
    permit=obj(first['authority/build.json'])
    # Proposed 64 MiB and 64 inodes, includes outer records. Re-evaluate with actual
    # obligations at authorization. The old build estimate is not carried forward.
    budget=dict(stage='compare',dev=2065,interval_ms=10000,limit_bytes=137438953472,
                added_bytes=67108864,added_inodes=64,unreflected_bytes=0,unreflected_inodes=0)
    common=dict(phase='compare',signed_at=signed_at,owner=owner,
        required_free_bytes=budget['added_bytes']+budget['unreflected_bytes'],
        required_inodes=budget['added_inodes']+budget['unreflected_inodes'])
    permit.update(common,prior={'build':pin(y['done'])})
    g.update(common,issue=c.ISSUE,not_before_ns=start,expires_ns=start+7200*10**9,
       grant_sha256=pin(grant_sha),review_sha256=pin(review_sha),log_sha256=H(prior_bytes),
       permit=H(pack(permit)),launcher=L,finish=FINISH,s05_sha256=H(pack(budget)),
       screen_bytes=common['required_free_bytes']+35*1024**3,screen_inodes=common['required_inodes']+104118,
       build_accepted_sha256=H(prior_bytes),build_exit_sha256=pin(y['exit_sha256']),
       build_done_sha256=y['done'],build_receipt_sha256=pin(y['receipt_sha256']),
       build_order=c.FIRST_ORDER,prior_launcher=c.PREVIOUS,prior_finish=c.PREVIOUS_FINISH,
       joint_seal_sha256=c.JOINT)
    return dict(software,**{'authority/compare.json':pack(permit),'authority/compare01.order':pack(g),
       'authority/compare01.s05':pack(budget),'authority/compare01.build':prior_bytes})

def render(files,op,order_pin,placement=None):
    need(H(files['authority/compare01.order'])==pin(order_pin))
    main=files['launch_compare.py']
    need(H(main)==L)
    intro=['import hashlib,base64,sys,json','try:','    b='+repr(main),
      '    if hashlib.sha256(b).hexdigest()!='+repr(L)+':raise ValueError()',
      '    m={}','    exec(compile(b,"launch_compare.py","exec"),m)']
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
    need(y['access']==H(pack(dict(inventory=c.PAIR,phase='compare',permit=g['permit']))+b'\n'))
    pin(y['spent'])
def checked_end(y,begin,ready):
    digest=pin(y['receipt_sha256'])
    need(digest==ready['receipt_sha256'] and H(pack({k:v for k,v in y.items() if k!='receipt_sha256'}))==digest)
    need(all(y[k]==begin[k]==ready[k] for k in ('began','access','spent','order','issue')))
    need(y['status']=='COMPLETE' and type(y['wait_rc']) is int and y['wait_rc']==0 and y['samples']>=2)
    need(y['ended_ns']>=y['began']['began_ns'] and y['pid']>1)
    for k in ('exit_sha256','done','pending','summary_sha256','trace_sha256'):pin(y[k])
    gate=y['checked']
    need(set(gate)=={'comparison_sha256','pass','windows','bits_checked','coverage_sha256'})
    need(gate['pass'] is True and gate['windows']==4817 and gate['bits_checked']==144510)
    pin(gate['comparison_sha256'])
    pin(gate['coverage_sha256'])
    return digest
def prepare(files,order):
    import time
    g=obj(files['authority/compare01.order'])
    need(g['not_before_ns']<=time.time_ns()<g['expires_ns'] and not os.path.lexists(I))
    start=render(files,'start',order)
    status=render(files,'status',order)
    I.mkdir()
    put(I/'order.json',files['authority/compare01.order'])
    put(I/'permit.json',files['authority/compare.json'])
    put(I/'budget.json',files['authority/compare01.s05'])
    put(I/'status.sh',status)
    put(I/'start.sh',start)
    print('PREPARED, transmit start once',H(start),'read-only status',H(status))
def verify_ready(files,order,start_n,start_h,ready_n,ready_h):
    need(I.resolve(strict=True)==I and (I/'order.json').read_bytes()==files['authority/compare01.order'])
    need((I/'permit.json').read_bytes()==files['authority/compare.json'] and (I/'budget.json').read_bytes()==files['authority/compare01.s05'])
    g=obj(files['authority/compare01.order'])
    out=[]
    need(obj(files['authority/compare01.build'])['terminal']['n']<int(start_n)<int(ready_n))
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
    first,software=basis()
    print('PC software and build start only',c.ISSUE,'unused',not os.path.lexists(I))
    if a==['verify']:return
    op,accepted_sha,review,review_sha,grant,sha,at,owner,*rest=a
    raw=prior(first,accepted_sha)
    require_document(review,review_sha,[accepted_sha,c.FIRST_ORDER])
    require_document(grant,sha,[accepted_sha,review_sha,c.ISSUE,H(Path(__file__).read_bytes()),L,FINISH,
                                c.METER,c.PAIR,c.ITEM,c.SEAL,c.JOINT])
    job=derive(first,software,raw,sha,review_sha,at,owner)
    order=H(job['authority/compare01.order'])
    print('order',order,'permit',H(job['authority/compare.json']),'budget',H(job['authority/compare01.s05']))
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
    put(I/'accept.reserved',pack(dict(order=order,receipt=closed,n=em['n'])))
    out=pack(dict(begin=bm,ready=rm,terminal=em,order=order,receipt=end,project_permit=False,truth_join=False))
    put(I/'accepted.json',out)
    print('administrative 241 compare accepted',H(out))
if __name__=='__main__':main(sys.argv[1:])
