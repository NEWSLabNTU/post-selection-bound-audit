"""Test only. Refusal, waiting and release cases of the two new order numbers. cases_ocert.py ROOT GROUP
GROUP a|b|c: 08 number on a host where it has not run; d|e: 07 number, 08 runs first."""
import sys,os,json,time,subprocess
rootname,group=sys.argv[1:3];pick=sys.argv[3] if len(sys.argv)>3 else ''
sys.argv=['x',rootname,'0','1']
import cases08b as C
sys.argv=['x',rootname]
import run_ocert as R
from common import *
K=C.K;root=C.root;H=root/'h';Change=C.Change
RUN8=H/'MT139-CL1311-08-a01';SUP=H/'MT139-CL1311-08-a01.CL1330_08B/SUPPLEMENT';BOX=root/'wd/thsxw/MT139-CL1311-08-a01'
OLD={s:H/('MT_CL1330_ORDER_HIGH_S'+s+'_'+s) for s in ('08','07')}
NEW={s:H/('MT_CL1330_ORDER_CERT_'+s) for s in ('08','07')}
CODE={s:H/('MT_CL1330_ORDER_CERT_'+s+'_code') for s in ('08','07')}
def job(s):
    e={k:v for k,v in os.environ.items() if k not in ('PATH','Path')};e['PATH']=str(root/'bin')+';C:\\Program Files\\Git\\usr\\bin'
    return subprocess.Popen([BASH,'--noprofile','--norc','-c','PATH='+posix(root/'bin')+':/usr/bin:/bin; cd '+posix(CODE[s])+' && exec bash --noprofile --norc ./job.sh'],env=e,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
def state(s):
    b=NEW[s];h=json.loads((b/'HOLD').read_bytes()) if (b/'HOLD').exists() else {}
    return dict(exit=(CODE[s]/'EXIT').read_text().strip() if (CODE[s]/'EXIT').exists() else None,base=b.exists(),phase=h.get('phase'),error=h.get('error'),
        started=(b/'certificate').exists(),closed=(b/'CLOSED').exists())
def want(exit=None,base=False,phase=None,error=None,started=False,closed=False):return dict(exit=exit,base=base,phase=phase,error=error,started=started,closed=closed)
EARLY=want('1');DONE=want('0',True,started=True,closed=True)
def adm(e='ValueError'):return want('1',True,'certificate_admission',e)
def waits(s,n=2,limit=40):
    t=time.time();f=NEW[s]/'resource_wait'
    while time.time()-t<limit:
        if f.exists() and f.read_bytes().count(b'\n')>=n:return [json.loads(l)['proof']['c_phase'] for l in f.read_bytes().splitlines()][-1]
        time.sleep(.2)
    return 'never waited'
def install(s,g):
    (root/'no_job').write_bytes(b'')
    try:rc,out,err=R.issue(s,g)
    finally:os.remove(root/'no_job')
    return rc,out,err
n=0;bad=0
def aside(name):
    global n;n+=1
    q=root/'done_order'/f'{group}{n:02}_{time.time_ns()}';q.mkdir(parents=True)
    for s in only:
        for p in (NEW[s],CODE[s]):
            if p.exists():os.rename(p,q/p.name)
def report(name,ok,**k):
    global bad;bad+=not ok;print('PASS' if ok else 'FAIL',group,name,'|',json.dumps(k,sort_keys=True),flush=True)
def host_case(name,s,change,expect,g=None,during=None):
    """Install, change one thing, start, compare, put back."""
    if pick not in name:return
    before={str(p):K.tree(p) for p in (RUN8,OLD['08'],OLD['07'],SUP.parent)};c=Change();extra={}
    try:
        g=g or R.grant(s);rc,out,err=install(s,g)
        if rc:report(name,False,install=rc,err=err[-300:]);return
        change(c);p=job(s)
        if during:
            try:extra=during(c,s,g)
            except Exception as e:
                import traceback;extra=dict(bad_harness=traceback.format_exc()[-700:]);(CODE[s]/'COMMON_STOP').write_bytes(b'x')
        try:out,_=p.communicate(timeout=30)
        except subprocess.TimeoutExpired:(CODE[s]/'COMMON_STOP').write_bytes(b'x');out,_=p.communicate(timeout=60);extra['bad_timeout']=True
        got=state(s);log=(CODE[s]/'controller.log').read_text() if (CODE[s]/'controller.log').exists() else out.decode()
        if (NEW[s]/'certificate/produce.log').exists() and got['exit']!='0':
            for x in ('verify.log','produce.log'):
                q=NEW[s]/'certificate'/x
                if q.exists():log=q.read_text();break
    finally:c.back();aside(name)
    same={Path(k).name:K.tree(Path(k))==v for k,v in before.items()}
    where=[l.strip() for l in log.splitlines() if l.strip().startswith('File ') and 'supervisor.py' not in l.split(',')[0]]
    report(name,got==expect and all(same.values()) and not any(v for k,v in extra.items() if k.startswith('bad')),got=got,**({} if got==expect else dict(want=expect,log=log[-500:])),at=where[-1].split('\\')[-1] if where else None,extra=extra,restored=all(same.values()))
def sender_case(name,s,change,g=None,code=None):
    if pick not in name:return
    c=Change()
    try:
        change(c)
        try:rc,out,err=R.issue(s,g or R.grant(s))
        except (ValueError,KeyError) as e:rc,out,err='PC '+type(e).__name__,'',''
        got=(rc,NEW[s].exists(),CODE[s].exists() and code!=47)
    finally:c.back()
    report(name,(rc==code if code is not None else rc not in (0,)) and not got[1 if code!=47 else 2],rc=rc,reservation=got[1],code_folder=got[2])
nothing=lambda c:None
def card(**k):return lambda c:c.edit(root/'host.json',lambda z:z.update(k))
def mk(p):
    def f(c):p.mkdir();c.undo.append(lambda:os.rmdir(p))
    return f
def tail(p):return lambda c:c.write(p,p.read_bytes()+b'\n')
def shard(folder,k):
    row=json.loads((folder/'LEDGER.jsonl').read_bytes().splitlines()[k]);return folder/row['file']
def proc(pid,**files):
    def f(c):
        for n,b in files.items():c.write(root/f'proc/{pid}/{n}',b)
    return f
z=json.loads((root/'subst.json').read_bytes());pids=dict(z['numbers'])
def stat(pid,tick):return ('%d (python) S '%pid+' '.join(['1']*18)+' %d 1 1\n'%tick).encode()
def release_card(c,s,g):
    seen=waits(s);started=(NEW[s]/'certificate').exists();c.edit(root/'host.json',lambda z:z.update(free=12288));return dict(waited=seen,bad_started=started)
def stop_now(c,s,g):
    seen=waits(s);c.write(CODE[s]/'COMMON_STOP',b'x');return dict(waited=seen)
def fail08(c,code=b'1\n'):
    """The end of 08 as it looks after its own failure."""
    c.write(CODE['08']/'EXIT',code);c.write(NEW['08']/'EXIT',code);c.away(NEW['08']/'CLOSED');c.write(NEW['08']/'HOLD',enc(dict(phase='certificate_produce',error='ValueError',ns=1)))
def end08():
    files=(CODE['08']/'EXIT',NEW['08']/'EXIT',NEW['08']/'HOLD',NEW['08']/'DEFERRED')
    return sha(enc({p.relative_to(H).as_posix():sha(p.read_bytes()) for p in files if p.exists()}))
def note(end):return enc(dict(attempt='ORDERCERT139_08',decision='OWN_FAILURE_08_ONLY',end=end,ruling='5'*64))
def judge(c,s,g):
    seen=waits(s);started=(NEW[s]/'certificate').exists();m=R.module(s,'wire')
    wrong,_,why=K.shell(m.judged(g['package'],sha(enc(g)),note('6'*64)));left=(CODE[s]/'PEER_JUDGED').exists();left=left or 'ValueError: hold' not in why
    rc,out,err=K.shell(m.judged(g['package'],sha(enc(g)),note(end08())))
    return dict(waited=seen,bad_started=started,wrong_rc=wrong,right_rc=rc,**({} if wrong and not left and rc==0 else dict(bad_sender=[wrong,left,rc,err[-300:]])))
def back08(c,s,g):
    seen=waits(s);started=(NEW[s]/'certificate').exists();c.undo.pop()();return dict(waited=seen,bad_started=started)
if group in 'abc':
    only=('08',);old=OLD['08'];g=R.grant('08')
    if group=='a':
        sender_case('sender: old certificate folder exists','08',mk(old/'certificate'))
        sender_case('sender: supplement missing','08',lambda c:c.away(SUP))
        sender_case('sender: old program has not ended','08',lambda c:c.away(old/'EXIT'))
        sender_case('sender: first number of 08 exists','08',mk(H/'MT_CL1330_ORDER_HIGH_08'),code=47)
        sender_case('sender: ruling differs','08',nothing,R.grant('08',ruling='1'*64))
        sender_case('sender: grant without the delegation','08',nothing,R.grant('08',delegated=None))
        sender_case('sender: K6 active','08',nothing,R.grant('08',k6_active=True))
        sender_case('sender: another package','08',nothing,R.grant('08',package='2'*64))
        host_case('wrong old stop digest','08',nothing,EARLY,R.grant('08',old_hold='1'*64))
        host_case('wrong supplement digest','08',nothing,EARLY,R.grant('08',supplement='1'*64))
        host_case('wrong 08B ticket digest','08',nothing,EARLY,R.grant('08',authority='1'*64))
        host_case('supplement changed','08',tail(SUP),EARLY)
        host_case('08 C has a closing file after all','08',lambda c:c.write(RUN8/'CLOSED.json',b'{}\n'),EARLY)
        host_case('08 C stop mark changed','08',lambda c:c.edit(RUN8/'HOLD',lambda z:z.update(category='RuntimeError')),EARLY)
        host_case('common stop at 08 C','08',lambda c:c.write(RUN8/'COMMON_STOP',b'x'),EARLY)
    if group=='b':
        host_case('08 C parent alive','08',proc(pids[4021607],stat=stat(pids[4021607],1141562446)),EARLY)
        host_case('an old order program alive','08',proc(4242,cmdline=b'/usr/bin/python3\0-IBS\0'+str(OLD['07']).encode()+b'_code'+os.sep.encode()+b'supervisor.py\0'),EARLY)
        def phase(c):c.edit(old/'HOLD',lambda z:z.update(phase='certificate_produce'))
        c=Change();phase(c);gg=R.grant('08');c.back()
        host_case('old number stopped in another phase, digest granted','08',phase,EARLY,gg)
        host_case('old formal closing record changed','08',tail(old/'formal/CLOSED'),EARLY)
        host_case('old formal ledger changed','08',tail(old/'formal/ledger/LEDGER.jsonl'),EARLY)
        host_case('old certificate folder appears later','08',mk(old/'certificate'),EARLY)
        host_case('another driver','08',card(driver='999.1'),adm())
        host_case('card one MiB short, then exactly enough','08',card(free=12287),DONE,during=release_card)
        host_case('common stop while waiting','08',card(free=12287),adm(),during=stop_now)
    if group=='c':
        host_case('end of the permitted window','08',card(free=12287,ahead=1798473540000000000-time.time_ns()-60*10**9),want('75',True))
        host_case('main C ledger changed','08',tail(BOX/'cold/certificate/LEDGER.jsonl'),want('1',True,'certificate_produce','ValueError',True))
        host_case('main C answer changed','08',tail(shard(BOX/'cold/certificate',3)),want('1',True,'certificate_produce','ValueError',True))
        host_case('old formal answer changed','08',tail(shard(old/'formal/ledger',3)),want('1',True,'certificate_verify','ValueError',True))
        host_case('model file changed','08',tail(root/'vt/thsxw_mtr_womd08_139_20261212/production_s08.py'),adm())
        host_case('nothing changed','08',nothing,DONE)
else:
    only=('07',);g8=R.grant('08');err=''
    if not CODE['08'].exists():rc,out,err=R.issue('08',g8)
    report('08 number first',state('08')==DONE,got=state('08'),err=err[-300:])
    sup7=H/'MT139-CL1311-07-a01/cold/certificate'
    if group=='d':
        host_case('08 closed','07',nothing,DONE)
        def closed_judge(c,s,g):
            m=R.module(s,'wire');seen=waits(s,1);rc,_,why=K.shell(m.judged(g['package'],sha(enc(g)),note(end08())));c.edit(root/'host.json',lambda z:z.update(free=40000))
            return dict(waited=seen,rc=rc,bad_placed=(CODE[s]/'PEER_JUDGED').exists() or rc==0 or 'ValueError: hold' not in why)
        host_case('08 closed, a judgement is sent all the same','07',card(free=12287),DONE,during=closed_judge)
        host_case('08 still running, then closed','07',lambda c:c.away(CODE['08']/'EXIT'),DONE,during=back08)
        host_case('08 failed, judged as its own','07',fail08,DONE,during=judge)
        def other(c):fail08(c);c.write(CODE['07']/'PEER_JUDGED',note('7'*64))
        host_case('judgement names another end','07',other,adm())
        def two(c):fail08(c);c.write(CODE['07']/'PEER_JUDGED',enc(dict(json.loads(note(end08())),decision='COMMON')))
        host_case('judgement is not for its own failure','07',two,adm())
    else:
        host_case('common stop at 08','07',lambda c:c.write(NEW['08']/'COMMON_STOP',b'x'),adm())
        host_case('08 closing record changed','07',lambda c:c.edit(NEW['08']/'CLOSED',lambda z:z.update(release=True)),adm())
        host_case('grant names another 08 grant','07',nothing,adm(),R.grant('07',peer_grant='1'*64))
        host_case('wrong old stop digest','07',nothing,EARLY,R.grant('07',old_hold='1'*64))
        host_case('kept 07 C ledger changed','07',tail(sup7/'LEDGER.jsonl'),want('1',True,'certificate_produce','ValueError',True))
        host_case('host name library changed','07',tail(root/'usr/lib/x86_64-linux-gnu/libnss_sss.so.2'),want('1',True,'certificate_produce','ValueError',True))
        sender_case('sender: old certificate folder exists','07',mk(OLD['07']/'certificate'))
        g7=R.grant('07');sender_case('sender: 08 number was never sent','07',lambda c:c.away(CODE['08']),g7)
        only=('08',);kept={k:K.tree(p) for k,p in dict(NEW=NEW['08'],CODE=CODE['08']).items()}
        rc,_,_=R.issue('08',g8);p=job('08');p.communicate(timeout=60)
        report('08 number sent and started again',rc==47 and p.returncode!=0 and kept==dict(NEW=K.tree(NEW['08']),CODE={k:v for k,v in K.tree(CODE['08']).items()}) ,sender=rc,second_start=p.returncode,
            changed=[Path(k).name for k,p in ((k,p) for q in (NEW['08'],CODE['08']) for k,p in K.tree(q).items()) if {**kept['NEW'],**kept['CODE']}.get(k)!=p])
print('group',group,'failures',bad);sys.exit(bool(bad))
