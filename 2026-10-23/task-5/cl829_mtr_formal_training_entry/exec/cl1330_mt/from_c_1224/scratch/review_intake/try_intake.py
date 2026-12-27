"""Scratch only. Real collectors (paths, uid and host name substituted) -> real contact08.deliver (ssh stubbed) -> receive_tail.main."""
import sys,os,json,hashlib,types,io,contextlib,shutil,socket,traceback
from pathlib import Path
S=Path(__file__).resolve().parent
M=S/'task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt';TAIL=M/'tail08';L=M/'link08prod'
H=S/'home'
if H.exists():shutil.rmtree(H)
H.mkdir()
for p in L.glob('*.status'):p.unlink()
def sha(b):return hashlib.sha256(b).hexdigest()
def enc(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def load(p):
    m=types.ModuleType(p.stem);m.__file__=str(p);exec(compile(p.read_bytes(),str(p),'exec'),m.__dict__);return m
os.getuid=os.geteuid=lambda:0
socket.gethostname=lambda:'newslab-server139'
STAMP='2026-12-23T12:00:00+08:00'
def run(src,args):
    src=src.decode().replace('1000090','0').replace("'/home/thsxw","'"+H.as_posix())
    out=io.StringIO();err='';rc=0;old=sys.argv;sys.argv=['-',*args]
    try:
        with contextlib.redirect_stdout(out):exec(compile(src,'<stdin>','exec'),{'__name__':'__main__'})
    except SystemExit as e:rc=e.code or 0
    except BaseException:rc=1;err=traceback.format_exc()
    finally:sys.argv=old
    return STAMP+'\n'+out.getvalue()+(STAMP+'\n' if rc==0 else ''),err,rc
def transport(tag,sent,res):
    c=load(L/'contact08.py');text,err,rc=res
    c.subprocess=types.SimpleNamespace(run=lambda *a,**k:types.SimpleNamespace(stdout=text.encode(),stderr=err.encode(),returncode=rc))
    for x in ('cmd','input.sha256','out','err','status'):
        if (L/(tag+'.'+x)).exists():(L/(tag+'.'+x)).unlink()
    with contextlib.redirect_stdout(io.StringIO()):
        try:c.deliver(tag,'bash --noprofile --norc -s',sent)
        except SystemExit:pass
    return sha((L/(tag+'.out')).read_bytes()),sha((L/(tag+'.status')).read_bytes())
I=load(TAIL/'intake/receive_tail.py')
def show(name,f):
    try:r=f();print('OK   ',name,json.dumps(r,sort_keys=True)[:700])
    except BaseException as e:
        tb=traceback.extract_tb(e.__traceback__);print('RAISE',name,type(e).__name__,e,[t.lineno for t in tb if 'receive_tail' in t.filename])
# ---------- certificates
def put(p,b):p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
OLDF={}
for s,n in (('08','order139s08_collect08_handover_0704'),('07','order139s07_collect07_handover_0704')):
    for l in (L/(n+'.out')).read_text().splitlines():
        if l.startswith('formal CLOSED '):OLDF[s]=(l.split(' ',3)[3]+'\n').encode()
    assert sha(OLDF[s])==I.OLD[s]
def cert(s,mode):
    base=H/('MT_CL1330_ORDER_CERT_'+s);code=H/(base.name+'_code')
    for p in (base,code):
        if p.exists():shutil.rmtree(p)
    P=TAIL/('ocert'+s+'_r3');files=(P/'FILES').read_bytes()
    g=dict(attempt='ORDERCERT139_'+s,seed=s,verdict='PASS',package=sha(files),from_ns=1797784341835774059,until_ns=1798473540000000000)
    grant=enc(g);pin=sha(grant);gp=S/('grant'+s+'.json');gp.write_bytes(grant)
    put(code/'FILES',files);put(code/'grant.json',grant);put(code/'controller.log',b'')
    put(H/f'MT_CL1330_ORDER_HIGH_S{s}_{s}/formal/CLOSED',OLDF[s])
    proof=dict(ready=True,free=20000,net=10**11,room_for=1,other='07_waiting',time_ns=1797990000000000000)
    wait=enc(dict(phase='certificate_admission',proof=dict(proof,ready=False,free=8000)))
    a=base/'certificate'
    def arm(upto):
        start=enc(dict(grant=pin,proof=proof,role='certificate',seed=s,parent=1,ns=1797990000000000001));put(a/'START',start)
        if upto=='start':return
        nss=enc(dict(path_sha='1'*64,original='2'*64,current='3'*64,category='mapped_validated',changed=True))
        host=dict(verdict='pass',actions=11603,windows=32)
        if s=='07':host['nss']=sha(nss);put(a/'NSS',nss)
        put(a/'HOST_CHECK_RECEIPT.json',enc(host))
        put(a/'PRODUCED',enc(dict(windows=5858,actions=148468,host=sha(enc(host)))))
        st=[dict(pid=10,phase='produce',rc=0,start=1,end=2),dict(pid=11,phase='verify',rc=0,start=3,end=4)]
        put(a/'produce.exit',enc(st[0]));put(a/'verify.exit',enc(st[1]))
        t=dict(json.loads(OLDF[s])['tail']['all'])
        z=dict(role='certificate',start=sha(start),stages=st,verification='4'*64,manifest='5'*64,totals=I.TOTALS,
               pins={k:'6'*64 for k in ('RUN_IDENTITY.json','HEADER.json','LEDGER.jsonl','READBACK.json')},host=sha(enc(host)),tail={'all':t,'1_vs_1':t},release=False)
        if s=='07':z['nss']=sha(nss)
        put(a/'CLOSED',enc(z));return z
    if mode=='waiting':put(base/'resource_wait',wait)
    if mode in ('closed','race'):
        z=arm('all');put(base/'CLOSED',enc(dict(grant=pin,formal_closed=I.OLD[s],arms=dict(certificate=z),seed=s,release=False)))
        if mode=='closed':put(base/'EXIT',b'0\n')
        put(code/'EXIT',b'0\n')
    if mode=='held_wait':
        put(base/'resource_wait',wait);put(base/'HOLD',enc(dict(phase='certificate_admission',error='ValueError',ns=5)));put(base/'EXIT',b'1\n');put(code/'EXIT',b'1\n')
    if mode=='held_lib':
        arm('start');put(a/'produce.exit',enc(dict(pid=10,phase='produce',rc=1,start=1,end=2)))
        n=dict(expected=3,actual=3,common_same=3,common_different=0,absent_unlisted=0,absent_pin=0,absent_kind=0,absent_stdlib=0,extra_stdlib=0,extra_other=0)
        put(a/'LIB_STOP',enc(dict(reason='unexpected',line=0,counts=n)));put(base/'HOLD',enc(dict(phase='certificate_produce',error='ValueError',ns=5)));put(base/'EXIT',b'1\n');put(code/'EXIT',b'1\n')
    if mode=='deferred':
        put(base/'resource_wait',wait);put(base/'DEFERRED',wait);put(base/'EXIT',b'75\n');put(code/'EXIT',b'75\n')
    if mode=='killed_after_start':put(base/'resource_wait',wait);arm('start');put(code/'EXIT',b'137\n')
    if mode=='killed_waiting':put(base/'resource_wait',wait);put(code/'EXIT',b'137\n')
    if mode=='refused_before':put(code/'EXIT',b'1\n')
    src=(P/'collect.py').read_bytes();tag=mode
    sent=f"set -eu\ndate -Is\n/usr/bin/python3 -IBS - {s} {g['package']} {pin} <<'END'\n".encode()+src+b"\nEND\ndate -Is\n"
    res=run(src,[s,g['package'],pin])
    if res[1]:print('collector stderr',res[1][-300:])
    out,status=transport(f'ordercert{s}_collect{s}_{tag}',sent,res)
    show(f'{s} {mode} (collector rc {res[2]})',lambda:I.main('cert',s,tag,out,status,str(gp),pin))
for s in ('08','07'):
    for m in ('waiting','closed','held_wait','held_lib','deferred','refused_before','killed_waiting','killed_after_start','race'):cert(s,m)
# ---------- 08B
W=load(TAIL/'b08_r2/wire08b.py');R=load(TAIL/'b08_r2/receive08b.py')
names=W.listing();ticket=enc(dict(attempt='08B'));tk=sha(ticket);J=H/'MT_CL1330_08B';O=H/'MT139-CL1311-08-a01.CL1330_08B'
N,Wn=3150786,5858
one=[N,0.0001,0,0];ex={'formal':dict(receipt=R.F,pins={},runtime='7'*64,exits=[0,0]),'certificate':dict(receipt='8'*64,pins={},runtime='7'*64,exits=[0,0])}
sup=dict.fromkeys(R.KEYS)
sup.update(attempt='08B',run='MT139-CL1311-08-a01',authority=tk,start='4dbec96c9242c625f652c0002c60dd5d6c5bc5b371f27e04dbaccc48c1f24f27',
 package='420fcf5c676b9a23cabc12ef25c2a980b8e1d0509a1f025d186d9952b7658e92',release_sha='1f340a2439735e9e20aeab8c2b31e211f93349a957fd9cdefda49bf7892d4699',
 issue='8cf7b14a80564bf96f09443c68cb69ee30629acb707691d7be18f4d6edc3d463',prior07='654a5d13c017fb32d12a0d526986242200c3f680ff3a9c4a6f9adc31db67cc46',
 scientific_release=False,release=False,production_only=True,science07='NOT_ACCEPTED',common='UNRESOLVED',prior07_C_exit=1,prior07_C_end='UNKNOWN',
 original=dict(exit=1,closed=False,frames=R.FRAMES,error='ValueError',exit_sha=sha(b'1\n'),hold_sha=sha(enc(dict(category='ValueError',parent=4021607))),log_sha='9'*64,cause='RESOURCE_MARGIN_GPU_OR_RAM_NOT_SEPARATED'),
 arms=ex,summary=dict(windows=Wn,actions=N,winner=one,ordered=one,all64=one,winner_changes=0,order_changes=0,set_changes=0),
 census=dict(windows=Wn,actions=N,hold_N4=False,S0_replaceable_outside=0,outside_unique_max=0,replaceable_windows=3247),counts=dict(all=[N]+[0]*13),
 ordered='a'*64,census_sha='b'*64,union=0,gap_count=0,gap_bound_checked=True)
def b08(mode):
    for p in (J,O):
        if p.exists():shutil.rmtree(p)
    if mode!='not_sent':put(J/'FILES',names);put(J/'authority.json',ticket);put(J/'errors',b'');put(J/'receipt',b'2026\n')
    if mode=='sealed':
        raw=enc(sup);put(O/'START',ticket);put(O/'SUPPLEMENT',raw);put(J/'receipt',('x\nSEALED 08B '+sha(raw)+'\n').encode());put(J/'EXIT',b'0\n')
    if mode=='held':put(O/'START',ticket);put(O/'HOLD',enc(dict(phase='census',category='ValueError',trace=[],release=False)));put(J/'receipt',b'x\nHELD RuntimeError\n');put(J/'EXIT',b'1\n')
    if mode=='not_applicable':put(J/'receipt',b'x\nNOT_APPLICABLE CLOSED\n');put(J/'EXIT',b'3\n')
    src=(TAIL/'b08_r2/receive08b.py').read_bytes();res=run(src,[sha(names),tk]);sent=W.ask(src,sha(names),tk)
    out,status=transport('tail08b_collect_'+mode,sent,res)
    show(f'08b {mode} (collector rc {res[2]})',lambda:I.main('08b',mode,out,status,sha(names),tk))
    raw=(L/f'tail08b_collect_{mode}.out').read_bytes()
    show(f'08b {mode} receive08b() alone',lambda:I.receive08b(raw,tk,R.check))
for m in ('not_sent','running','sealed','held','not_applicable'):b08(m)
