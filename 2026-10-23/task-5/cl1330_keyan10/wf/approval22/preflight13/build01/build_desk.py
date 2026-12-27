"""Offline desk. The original reviewer authenticates the grant and exact order
from outside this program. It cannot grant permissions or invoke SSH. Never reuse
an issued start file after any interruption. Status and terminal are distinct.
"""
import base64,datetime,hashlib,json,os,re,shlex,sys,types
from pathlib import Path
D=Path(__file__).resolve().parent
P=D.parent
T=P.parents[3]
O=T/'cl_mainline_operations_20261222'
SITE=T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/split/pc22/sources/site241/parent241_pc02'
S=P/'install01'
I=D/'issue_WF7B241_BUILD_A01'
L='7d1c64d82a21978010efbd3d00cfc181077e5034358565207bcecac885017d98'
FINISH='bde3a2f0596d85d278faaaca0f44857c170cd07b2c3719b12ccd32b2c10039f3'
REVIEW='e94b724887a06e26b2dd6fde113d4d0e764d10e89155eca160d1be0d02606406'
LOG='dc8c4ff0d79f5163d6985af0b7c7936e3ac47c875c7a0aaae7e2eb7254818677'
AUTH='47acb96c516a5335e11548a9966cbc5a95ac6e1f8c0ed7e84b7917d6a72745d3'
def need(v):
    if not v:raise ValueError('HOLD')
def H(b):return hashlib.sha256(b).hexdigest()
def load(p,h):
    b=p.read_bytes()
    need(H(b)==h)
    m=types.ModuleType(p.stem)
    m.__file__=str(p)
    exec(compile(b,str(p),'exec'),vars(m))
    return m
x=load(S/'desk_install.py','8809de3726d2a5205749c1dffb56a029ce1b8033a262720fce73521f225a4d42')
d=x.desk
pack,exact,obj,pin,put=x.pack,d.exact,d.obj,d.pin,d.put
# Read the reviewed host module on PC without importing Linux-only libraries.
def constants():
    import ast
    z=ast.parse(exact(D/'launch241.py',L))
    vals={n.targets[0].id:ast.literal_eval(n.value) for n in z.body
          if isinstance(n,ast.Assign) and isinstance(n.value,ast.Constant)}
    return types.SimpleNamespace(**vals)
c=constants()
def basis():
    payload,own=x.verify()
    exact(O/'WF7B241_INSTALLED_20261222.md',REVIEW)
    install=exact(x.I/'accepted.json',LOG)
    a=obj(install)
    need(a['n']==10445 and a['exit_code']==0 and a['result']['ticket']['grant']==AUTH)
    raw,meta,_=d.admin(10445,a['request_sha256'],a['stdout_sha256'])
    need(meta==a['ssh_meta'] and x.checked(raw,x.ticket(AUTH),payload)==a['result'])
    need(H(own)==c.ACC and H(install)==c.INST)
    proposal=exact(S/'FUTURE_INVENTORY.proposal.json',c.PAIR)
    need(x.kit.check()==(own,proposal))
    item=exact(O/'WF7B_ITEM13_20261222_r2.md',c.ITEM)
    return {'launch241.py':exact(D/'launch241.py',L),'meter241.py':exact(SITE/'s05_pc01/meter241.py',c.METER),
            'finish_first.py':exact(SITE/'finish_pc01/finish_first.py',FINISH),
            'authority/build01.own':own,'authority/build01.install':install,'inventory.json':proposal,
            'authority/item13.md':item}
def authorized_document(path,sha):
    p=Path(path).resolve(strict=True)
    need(p.parent==O and p.suffix=='.md')
    text=exact(p,sha).decode('utf8')
    claims=p.with_name('CLAIMS_'+p.stem+'.txt').read_text('utf8').splitlines()
    need('draft sha256 after fill: '+sha in claims and claims[-1]=='RESULT: PASS')
    need(all(k in text for k in (c.ISSUE,H(Path(__file__).read_bytes()),L,c.METER,FINISH,c.PAIR,c.ITEM,c.SEAL,c.INST)))
def ns(when):
    t=datetime.datetime.fromisoformat(when)
    need(t.utcoffset()==datetime.timedelta(hours=8))
    return int(t.timestamp())*10**9+t.microsecond*1000
def derive(files,grant_sha,signed_at,owner):
    # Review and authentication of chronology and current custody are required externally.
    need(type(owner) is str and len(owner.strip())>0 and len(owner)<=128)
    b=ns(signed_at)
    need(b>1797913881119435511)
    cfg=obj(files['inventory.json'])['241']
    gib=1024**3
    budget=dict(stage='build',dev=2065,interval_ms=10000,limit_bytes=128*gib,
                added_bytes=110*gib,added_inodes=4096,unreflected_bytes=0,unreflected_inodes=0)
    # Only measured or firm, not-yet-reflected commitments enter the stage budget.
    # An outer sufficiency screen covers the uncertain T1 remainder once, small future
    # logs and one shared floor. If it fails there is no reservation, write or launch.
    shared=dict(phase='build',attempt=1,truth_join=False,owner=owner,signed_at=signed_at,item13_sha256=c.ITEM,
                required_free_bytes=budget['added_bytes'],required_inodes=budget['added_inodes'])
    permit=dict(shared,scope='Wayformer-nuPlan-7b',inventory_sha256=c.PAIR,prior={})
    order=dict(shared,issue=c.ISSUE,root=cfg['root'],not_before_ns=b,expires_ns=b+7200*10**9,grant_sha256=pin(grant_sha),
        inventory=c.PAIR,permit=H(pack(permit)),review_sha256=REVIEW,log_sha256=LOG,accepted=c.ACC,installation=LOG,
        parent_sha256=c.PARENT,entry_sha256='42a41923761c37c087e8a79e63b2dc8aa7fa3c93360c62409540f0d79decc300',
        analysis='b0e669393902eb22b7e594e64268143fc98ba5256ff7ed011cbea5bc84c403ef',
        analysis_seal_sha256=c.SEAL,analysis_sealed_ns=1797913055584047000,custody_chain_sha256=c.ACC,
        exclusive_continuity=True,precheck_before_authorization=True,models=cfg['models'],selected_csv=cfg['selected_csv'],
        input_roots=cfg['input_roots'],s05_limit_bytes=budget['limit_bytes'],s05_sha256=H(pack(budget)),
        meter_sha256=c.METER,launcher=L,finish=FINISH,screen_bytes=(110+32+1+2)*gib,screen_inodes=4096+22+4096+100000)
    return dict(files,**{'authority/build.json':pack(permit),'authority/build01.order':pack(order),
                        'authority/build01.s05':pack(budget)})
def prompt(code,data=b''):
    # Only reviewed programs, signed administrative bytes and configuration. No stream of research inputs.
    compile(code,'<controller>','exec')
    cmd=("builtin printf '%s' '"+base64.b64encode(data).decode('ascii')+"' | " if data else '')
    script=('set -euo pipefail\numask 077\nulimit -c 0\nexport CUDA_VISIBLE_DEVICES=""\n'+cmd+c.PY+' -IB -c '+shlex.quote(code)+'\n').encode('ascii')
    wrapper=load(x.SSH,d.SSH)
    need(not wrapper.DENY.search(script.decode()) and not wrapper.RM.findall(script.decode()))
    return script
def render(files,op,order_pin,placement=None):
    need(H(files['authority/build01.order'])==pin(order_pin))
    main=files['launch241.py']
    need(H(main)==L)
    intro=['import hashlib,base64,sys,json','try:','    b='+repr(main),
      '    if hashlib.sha256(b).hexdigest()!='+repr(L)+':raise ValueError()',
      '    m={}','    exec(compile(b,"launch241.py","exec"),m)']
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
    need(y['access']==H(pack(dict(inventory=c.PAIR,phase='build',permit=g['permit']))+b'\n'))
    pin(y['spent'])
def checked_end(y,begin,ready):
    digest=pin(y['receipt_sha256'])
    need(digest==ready['receipt_sha256'] and H(pack({k:v for k,v in y.items() if k!='receipt_sha256'}))==digest)
    need(all(y[k]==begin[k]==ready[k] for k in ('began','access','spent','order','issue')))
    need(y['status']=='COMPLETE' and type(y['wait_rc']) is int and y['wait_rc']==0 and y['samples']>=2)
    need(y['ended_ns']>=y['began']['began_ns'] and y['pid']>1)
    for k in ('exit_sha256','done','pending','summary_sha256','trace_sha256'):pin(y[k])
    gate=y['checked']
    need(gate['types'] is gate['visualization'] is True)
    pin(gate['gate_sha256'])
    return digest
def response(script,n,digest):
    raw,meta,m=d.admin(int(n),H(script),pin(digest))
    y=obj(raw)
    need(raw==pack(y)+b'\n')
    return y,dict(n=m['n'],meta=meta,stdout=digest,request=H(script),start=m['start'],end=m['end'],rc=m['rc'])
def prepare(files,order):
    import time
    g=obj(files['authority/build01.order'])
    need(g['not_before_ns']<=time.time_ns()<g['expires_ns'] and not os.path.lexists(I))
    start=render(files,'start',order)
    status=render(files,'status',order)
    I.mkdir()
    put(I/'order.json',files['authority/build01.order'])
    put(I/'permit.json',files['authority/build.json'])
    put(I/'budget.json',files['authority/build01.s05'])
    put(I/'status.sh',status)
    put(I/'start.sh',start)
    print('PREPARED, transmit start once',H(start),'read-only status',H(status))
def verify_ready(files,order,start_n,start_h,ready_n,ready_h):
    need(I.resolve(strict=True)==I and (I/'order.json').read_bytes()==files['authority/build01.order'])
    need((I/'permit.json').read_bytes()==files['authority/build.json'] and (I/'budget.json').read_bytes()==files['authority/build01.s05'])
    g=obj(files['authority/build01.order'])
    out=[]
    need(10445<int(start_n)<int(ready_n))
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
    files=basis()
    print('PC build basis',c.ISSUE,'unused',not os.path.lexists(I))
    if a==['verify']:return
    op,grant,sha,at,owner,*rest=a
    authorized_document(grant,sha)
    job=derive(files,sha,at,owner)
    order=H(job['authority/build01.order'])
    print('order',order,'permit',H(job['authority/build.json']),'budget',H(job['authority/build01.s05']))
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
    out=pack(dict(begin=bm,ready=rm,terminal=em,order=order,receipt=end,compare_permit=False,truth_join=False))
    put(I/'accepted.json',out)
    print('administrative 241 build accepted',H(out))
if __name__=='__main__':main(sys.argv[1:])
