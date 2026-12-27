"""Test only. Refusal, waiting and sharing cases of the two order numbers after the ruling of 2026-12-22. cases_ocert2.py ROOT GROUP [NAME]
GROUP a|b|c: the 08 number. d|e: the 07 number on a host where 08B was never sent. f: 07 after 08B. g: both on one card."""
import sys,os,json,time,subprocess
rootname,group=sys.argv[1:3];pick=sys.argv[3] if len(sys.argv)>3 else ''
sys.argv=['x',rootname,'0','1']
import cases08b as C
sys.argv=['x',rootname]
import run_ocert as R
from common import *
K=C.K;root=C.root;H=root/'h';Change=C.Change
RUN8=H/'MT139-CL1311-08-a01';SUP=H/'MT139-CL1311-08-a01.CL1330_08B/SUPPLEMENT';JOB=H/'MT_CL1330_08B';only=('08','07');BOX=root/'wd/thsxw/MT139-CL1311-08-a01'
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
        if f.exists() and f.read_bytes().count(b'\n')>=n:return json.loads(f.read_bytes().splitlines()[-1])['proof']['other']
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
    before={str(p):K.tree(p) for p in (RUN8,OLD['08'],OLD['07'],SUP.parent,JOB)};c=Change();extra={}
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
    report(name,(rc==code if code is not None else rc not in (0,)) and not got[1] and not got[2],rc=rc,reservation=got[1],code_folder=got[2])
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
    seen=waits(s);started=(NEW[s]/'certificate').exists();c.edit(root/'host.json',lambda z:z.update(free=8192));return dict(waited=seen,bad_started=started)
def stop_now(c,s,g):
    seen=waits(s);c.write(CODE[s]/'COMMON_STOP',b'x');return dict(waited=seen)

def later(k,**change):
    """Wait until the program has refused twice, see that nothing began, then change the host."""
    def f(c,s,g):
        seen=waits(s);started=(NEW[s]/'certificate').exists()
        if 'free' in change or 'blocks' in change:c.edit(root/'host.json',lambda z:z.update(change))
        if 'files' in change:
            for p,b in change['files'].items():c.write(p,b)
        if 'gone' in change:
            for p in change['gone']:c.away(p)
        return dict(waited=seen,bad_started=started,bad_reason=seen!=k)
    return f
def both(name,free,check):
    """The two numbers are started together on a card whose free memory follows what they take."""
    if pick not in name:return
    before={str(p):K.tree(p) for p in (RUN8,OLD['08'],OLD['07'],SUP.parent,JOB)};c=Change();t={};first={}
    try:
        for s in ('07','08'):
            rc,out,err=install(s,R.grant(s));assert rc==0,err
        c.edit(root/'host.json',lambda z:z.update(free=free,dynamic=1));ps=[job('07'),job('08')]
        for p in ps:p.communicate(timeout=100)
        for s in ('07','08'):
            a=NEW[s]/'certificate'
            if (a/'produce.exit').exists():
                e=json.loads((a/'produce.exit').read_bytes());q=json.loads((a/'START').read_bytes())['proof'];t[s]=(e['start'],e['end']);first[s]=[q['other'],q['room_for'],q['free']]
        got={s:state(s) for s in ('07','08')}
    finally:c.back();aside(name)
    same=all(K.tree(Path(k))==v for k,v in before.items())
    ok=got=={'07':DONE,'08':DONE} and same and check(t)
    report(name,ok,got=None if ok else got,start_proof=first,seconds_08_before_07=round((t['07'][0]-t['08'][0])/1e9,1) if len(t)==2 else None,overlap=len(t)==2 and max(t['07'][0],t['08'][0])<min(t['07'][1],t['08'][1]),restored=same)
def other(s,**files):
    """The other number as another state shows it."""
    def f(c):
        for d in (NEW[s],CODE[s]):d.mkdir()
        for n,b in files.items():
            p=dict(START=NEW[s]/'certificate/START',RECEIPT=NEW[s]/'certificate/HOST_CHECK_RECEIPT.json',HOLD=NEW[s]/'HOLD',EXIT=CODE[s]/'EXIT',STOP=NEW[s]/'COMMON_STOP')[n];p.parent.mkdir(exist_ok=True);p.write_bytes(b)
    return f
def together(*fs):
    def f(c):
        for x in fs:x(c)
    return f
LIVE=enc(dict(parent=os.getpid()));DEAD=enc(dict(parent=99999998))
def G(s,**k):return R.grant(s,**k)
if group in 'abc':
    old=OLD['08']
    if group=='a':
        sender_case('sender: old certificate folder exists','08',mk(old/'certificate'))
        sender_case('sender: supplement missing','08',lambda c:c.away(SUP),G('08'))
        sender_case('sender: old program has not ended','08',lambda c:c.away(old/'EXIT'))
        sender_case('sender: the other old program has not ended','08',lambda c:c.away(OLD['07']/'EXIT'))
        sender_case('sender: the other old launcher has not ended','08',lambda c:c.away(Path(str(OLD['07'])+'_code')/'EXIT'))
        sender_case('sender: the other old certificate folder exists','08',mk(OLD['07']/'certificate'))
        sender_case('sender: misspelled key','08',nothing,{('authorty' if k=='authority' else k):v for k,v in G('08').items()})
        sender_case('sender: a digest that is none','08',nothing,G('08',old_hold='x'))
        sender_case('sender: first number of 08 exists','08',mk(H/'MT_CL1330_ORDER_HIGH_08'),code=47)
        sender_case('sender: ruling differs','08',nothing,G('08',ruling='1'*64))
        sender_case('sender: grant without the delegation','08',nothing,G('08',delegated=None))
        sender_case('sender: K6 active','08',nothing,G('08',k6_active=True))
        sender_case('sender: memory added to the ruling','08',nothing,G('08',other_gpu_mib=1))
        sender_case('sender: another package','08',nothing,G('08',package='2'*64))
        host_case('wrong old stop digest','08',nothing,EARLY,G('08',old_hold='1'*64))
        host_case('wrong supplement digest','08',nothing,EARLY,G('08',supplement='1'*64))
        host_case('wrong 08B ticket digest','08',nothing,EARLY,G('08',authority='1'*64))
        host_case('supplement changed','08',tail(SUP),EARLY)
        host_case('08 C has a closing file after all','08',lambda c:c.write(RUN8/'CLOSED.json',b'{}\n'),EARLY)
        host_case('08 C stop mark changed','08',lambda c:c.edit(RUN8/'HOLD',lambda z:z.update(category='RuntimeError')),EARLY)
        host_case('common stop at 08 C','08',lambda c:c.write(RUN8/'COMMON_STOP',b'x'),EARLY)
        host_case('08B did not pass','08',lambda c:c.write(JOB/'EXIT',b'1\n'),EARLY)
    if group=='b':
        host_case('08 C parent alive','08',proc(pids[4021607],stat=stat(pids[4021607],1141562446)),EARLY)
        host_case('an old order program alive','08',proc(4242,cmdline=b'/usr/bin/python3\0-IBS\0'+str(OLD['07']).encode()+b'_code'+os.sep.encode()+b'supervisor.py\0'),EARLY)
        def phase(c):c.edit(old/'HOLD',lambda z:z.update(phase='certificate_produce'))
        c=Change();phase(c);gg=G('08');c.back()
        host_case('old number stopped in another phase, digest granted','08',phase,EARLY,gg)
        host_case('old formal closing record changed','08',tail(old/'formal/CLOSED'),EARLY)
        host_case('old formal ledger changed','08',tail(old/'formal/ledger/LEDGER.jsonl'),EARLY)
        host_case('old certificate folder appears later','08',mk(old/'certificate'),EARLY)
        host_case('old 07 certificate folder appears later','08',mk(OLD['07']/'certificate'),EARLY)
        host_case('another driver','08',card(driver='999.1'),adm())
        host_case('card one MiB short, then exactly enough','08',card(free=8191),DONE,during=release_card)
        host_case('common stop while waiting','08',card(free=8191),adm(),during=stop_now)
    if group=='c':
        host_case('end of the permitted window','08',card(free=8191,ahead=1798473540000000000-time.time_ns()-60*10**9),want('75',True))
        host_case('room, but the run would pass the end of the window','08',card(ahead=1798473540000000000-time.time_ns()-3*3600*10**9),want('75',True))
        host_case('disk: 7 GiB, then 8','08',card(free=8192,blocks=7),DONE,during=later('07_absent',blocks=8))
        def slow(c):c.edit(old/'HOLD',lambda z:z.update(error='TimeoutExpired'))
        c=Change();slow(c);gg=G('08');c.back()
        host_case('old number ended while waiting for another reason, digest granted','08',slow,DONE,gg)
        host_case('main C ledger changed','08',tail(BOX/'cold/certificate/LEDGER.jsonl'),want('1',True,'certificate_produce','ValueError',True))
        host_case('main C answer changed','08',tail(shard(BOX/'cold/certificate',3)),want('1',True,'certificate_produce','ValueError',True))
        host_case('old formal answer changed','08',tail(shard(old/'formal/ledger',3)),want('1',True,'certificate_verify','ValueError',True))
        host_case('model file changed','08',tail(root/'vt/thsxw_mtr_womd08_139_20261212/production_s08.py'),adm())
        host_case('07 is loading','08',together(other('07',START=LIVE),card(free=16383)),DONE,during=later('07_loading',free=16384))
        host_case('07 has loaded, one place left','08',together(other('07',START=LIVE,RECEIPT=b'{}'),card(free=8192)),DONE)
        host_case('07 failed','08',together(other('07',START=LIVE,HOLD=b'{}',EXIT=b'1\n'),card(free=8192)),DONE)
        host_case('common stop at the 07 number','08',other('07',STOP=b'x'),adm())
if group=='d':
    old=OLD['07'];alone=G('07');assert alone['s08_expected'] is False and not JOB.exists();wait=G('07',s08_expected=True)
    host_case('08B will not be used, exactly one place','07',card(free=8192),DONE,alone)
    host_case('08B will not be used, one MiB short','07',card(free=8191),DONE,alone,during=later('08_not_expected',free=8192))
    host_case('08B still open, one place, then two','07',card(free=16383),DONE,wait,during=later('08B_open',free=16384))
    host_case('08B still open, one place, then 08B fails','07',card(free=8192),DONE,wait,during=later('08B_open',files={JOB/'EXIT':b'1\n'}))
    host_case('08B still open, one place, then 08B does not apply','07',card(free=8192),DONE,wait,during=later('08B_open',files={JOB/'EXIT':b'3\n'}))
    host_case('08 C stopped for another reason','07',lambda c:(c.edit(RUN8/'HOLD',lambda z:z.update(category='RuntimeError')),c.away(RUN8/'certificate.json')),DONE,alone)
if group=='e':
    old=OLD['07'];alone=G('07')
    sender_case('sender: 08 C has not ended','07',lambda c:c.away(RUN8/'EXIT'))
    sender_case('sender: old certificate folder exists','07',mk(old/'certificate'))
    sender_case('sender: old program has not ended','07',lambda c:c.away(old/'EXIT'))
    sender_case('sender: the other old program has not ended','07',lambda c:c.away(OLD['08']/'EXIT'))
    sender_case('sender: the other old launcher has not ended','07',lambda c:c.away(Path(str(OLD['08'])+'_code')/'EXIT'))
    sender_case('sender: the other old certificate folder exists','07',mk(OLD['08']/'certificate'))
    sender_case('sender: misspelled key','07',nothing,{('old_hld' if k=='old_hold' else k):v for k,v in G('07').items()})
    sender_case('sender: memory added to the ruling','07',nothing,G('07',other_gpu_mib=4096))
    sender_case('sender: grant without the 08 field','07',nothing,G('07',s08_expected=None))
    host_case('08 C launcher end missing','07',lambda c:c.away(RUN8/'EXIT'),EARLY)
    host_case('08 C parent alive','07',proc(pids[4021607],stat=stat(pids[4021607],1141562446)),EARLY)
    host_case('08 C producer alive','07',proc(pids[3217429],stat=stat(pids[3217429],1142361740)),EARLY)
    host_case('another program of 08 C alive','07',proc(4243,cmdline=b'python\0-B\0'+str(RUN8/'code').encode()+os.sep.encode()+b'worker.py\0'),EARLY)
    host_case('08 C launcher alive under its relative name','07',proc(4244,cmdline=b'/x/runtime/bin/python\0-Bsu\0code'+os.sep.encode()+b'caller.py\0'+b'08\0',cwd=str(RUN8).encode()),EARLY)
    host_case('tmux server and a viewer still name old programs','07',together(proc(4245,cmdline=b'tmux\0new-session\0-d\0/bin/bash\0'+str(OLD['07']).encode()+b'_code'+os.sep.encode()+b'job.sh\0'),
        proc(4246,cmdline=b'less\0'+str(RUN8/'code').encode()+os.sep.encode()+b'worker.py\0'),proc(4247,cmdline=b'-bash\0',cwd=str(RUN8/'code').encode())),DONE)
    host_case('the old 08 program alive','07',proc(4242,cmdline=b'/usr/bin/python3\0-IBS\0'+str(OLD['08']).encode()+b'_code'+os.sep.encode()+b'supervisor.py\0'),EARLY)
    host_case('the old 08 program has not ended','07',lambda c:c.away(OLD['08']/'EXIT'),EARLY)
    host_case('old 08 certificate folder exists','07',mk(OLD['08']/'certificate'),EARLY)
    host_case('old 07 certificate folder exists','07',mk(old/'certificate'),EARLY)
    host_case('wrong old stop digest','07',nothing,EARLY,G('07',old_hold='1'*64))
    host_case('common stop at 08 C','07',lambda c:c.write(RUN8/'COMMON_STOP',b'x'),adm())
    host_case('07B record changed','07',tail(H/'MT139-CL1311-07-a01.CL1330_07B/START'),EARLY)
    host_case('old formal answer changed','07',tail(shard(old/'formal/ledger',3)),want('1',True,'certificate_verify','ValueError',True))
    host_case('kept 07 C ledger changed','07',tail(H/'MT139-CL1311-07-a01/cold/certificate/LEDGER.jsonl'),want('1',True,'certificate_produce','ValueError',True))
    host_case('host name library changed','07',tail(root/'usr/lib/x86_64-linux-gnu/libnss_sss.so.2'),want('1',True,'certificate_produce','ValueError',True))
def broken(age,cmdline=None):
    """The folder of 08 that a broken-off delivery leaves behind."""
    def f(c):
        CODE['08'].mkdir();t=time.time()-age;os.utime(CODE['08'],(t,t))
        if cmdline:proc(4248,cmdline=b'/bin/bash\0'+str(CODE['08']).encode()+os.sep.encode()+b'job.sh\0')(c)
    return f
if group=='f':
    host_case('delivery of 08 broke off long ago','07',together(broken(700),card(free=8192)),DONE)
    host_case('delivery of 08 is under way','07',together(broken(0),card(free=16383)),DONE,during=later('08B_passed',free=16384))
    host_case('08 waits in its folder for long','07',together(broken(700,True),card(free=16383)),DONE,during=later('08B_passed',free=16384))
    host_case('two places need 16 GiB of disk','07',card(free=16384,blocks=15),DONE,during=later('08B_passed',blocks=16))
    assert G('07')['s08_expected'] is True
    host_case('08B passed, 08 not started, one place, then 08 has loaded','07',card(free=8192),DONE,during=lambda c,s,g:(lambda r:(other('08',START=LIVE,RECEIPT=b'{}')(c),r)[1])(later('08B_passed')(c,s,g)))
    host_case('08 is loading','07',together(other('08',START=LIVE),card(free=16383)),DONE,during=later('08_loading',free=16384))
    host_case('08 died while loading','07',together(other('08',START=DEAD),card(free=8192)),DONE)
    host_case('08 failed on its own','07',together(other('08',START=LIVE,HOLD=b'{}',EXIT=b'1\n'),card(free=8192)),DONE)
    host_case('supplement missing','07',lambda c:c.away(SUP),DONE,G('07'))
    host_case('08B stopped, its mark is not a stop for 07','07',lambda c:(c.write(SUP.parent/'HOLD',b'{}'),c.write(JOB/'EXIT',b'1\n')),DONE,G('07'))
    host_case('common stop at 08B','07',lambda c:c.write(JOB/'COMMON_STOP',b'x'),adm(),G('07'))
    host_case('common stop at the 08 number','07',other('08',STOP=b'x'),adm())
if group=='g':
    both('two places: both run',16384,lambda t:max(t['07'][0],t['08'][0])<min(t['07'][1],t['08'][1]))
    both('one place: 08 first, then 07',12000,lambda t:t['08'][1]<=t['07'][0])
    both('one place left once 08 has loaded',14636,lambda t:t['08'][0]<t['07'][0]<t['08'][1])
print('group',group,'cases',n+0,'failures',bad);sys.exit(bool(bad))
