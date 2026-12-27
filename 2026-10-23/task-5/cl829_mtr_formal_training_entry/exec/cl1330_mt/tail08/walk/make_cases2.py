from pathlib import Path
W=Path(__file__).resolve().parent
s=(W/'cases_ocert.py').read_text(encoding='utf-8')
head=s[:s.index("def fail08(c")]
def once(a,b):
    global head;assert head.count(a)==1,(head.count(a),a[:80]);head=head.replace(a,b)
once('''"""Test only. Refusal, waiting and release cases of the two new order numbers. cases_ocert.py ROOT GROUP
GROUP a|b|c: 08 number on a host where it has not run; d|e: 07 number, 08 runs first."""''',
'''"""Test only. Refusal, waiting and sharing cases of the two order numbers after the ruling of 2026-12-22. cases_ocert2.py ROOT GROUP [NAME]
GROUP a|b|c: the 08 number. d|e: the 07 number on a host where 08B was never sent. f: 07 after 08B. g: both on one card."""''')
once("SUP=H/'MT139-CL1311-08-a01.CL1330_08B/SUPPLEMENT'","SUP=H/'MT139-CL1311-08-a01.CL1330_08B/SUPPLEMENT';JOB=H/'MT_CL1330_08B';only=('08','07')")
once("before={str(p):K.tree(p) for p in (RUN8,OLD['08'],OLD['07'],SUP.parent)}","before={str(p):K.tree(p) for p in (RUN8,OLD['08'],OLD['07'],SUP.parent,JOB)}")
once("return [json.loads(l)['proof']['c_phase'] for l in f.read_bytes().splitlines()][-1]","return json.loads(f.read_bytes().splitlines()[-1])['proof']['other']")
once("lambda z:z.update(free=12288));return","lambda z:z.update(free=8192));return")
body='''
def later(k,**change):
    """Wait until the program has refused twice, see that nothing began, then change the host."""
    def f(c,s,g):
        seen=waits(s);started=(NEW[s]/'certificate').exists()
        if 'free' in change:c.edit(root/'host.json',lambda z:z.update(change))
        if 'files' in change:
            for p,b in change['files'].items():c.write(p,b)
        if 'gone' in change:
            for p in change['gone']:c.away(p)
        return dict(waited=seen,bad_started=started,bad_reason=seen!=k)
    return f
def both(name,free,check):
    """The two numbers are started together on a card whose free memory follows what they take."""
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
        host_case('08 C has a closing file after all','08',lambda c:c.write(RUN8/'CLOSED.json',b'{}\\n'),EARLY)
        host_case('08 C stop mark changed','08',lambda c:c.edit(RUN8/'HOLD',lambda z:z.update(category='RuntimeError')),EARLY)
        host_case('common stop at 08 C','08',lambda c:c.write(RUN8/'COMMON_STOP',b'x'),EARLY)
        host_case('08B did not pass','08',lambda c:c.write(JOB/'EXIT',b'1\\n'),EARLY)
    if group=='b':
        host_case('08 C parent alive','08',proc(pids[4021607],stat=stat(pids[4021607],1141562446)),EARLY)
        host_case('an old order program alive','08',proc(4242,cmdline=b'/usr/bin/python3\\0-IBS\\0'+str(OLD['07']).encode()+b'_code'+os.sep.encode()+b'supervisor.py\\0'),EARLY)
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
        host_case('main C ledger changed','08',tail(BOX/'cold/certificate/LEDGER.jsonl'),want('1',True,'certificate_produce','ValueError',True))
        host_case('main C answer changed','08',tail(shard(BOX/'cold/certificate',3)),want('1',True,'certificate_produce','ValueError',True))
        host_case('old formal answer changed','08',tail(shard(old/'formal/ledger',3)),want('1',True,'certificate_verify','ValueError',True))
        host_case('model file changed','08',tail(root/'vt/thsxw_mtr_womd08_139_20261212/production_s08.py'),adm())
        host_case('07 is loading','08',together(other('07',START=LIVE),card(free=16383)),DONE,during=later('07_loading',free=16384))
        host_case('07 has loaded, one place left','08',together(other('07',START=LIVE,RECEIPT=b'{}'),card(free=8192)),DONE)
        host_case('07 failed','08',together(other('07',START=LIVE,HOLD=b'{}',EXIT=b'1\\n'),card(free=8192)),DONE)
        host_case('common stop at the 07 number','08',other('07',STOP=b'x'),adm())
if group=='d':
    old=OLD['07'];alone=G('07');assert alone['s08_expected'] is False and not JOB.exists();wait=G('07',s08_expected=True)
    host_case('08B will not be used, exactly one place','07',card(free=8192),DONE,alone)
    host_case('08B will not be used, one MiB short','07',card(free=8191),DONE,alone,during=later('08_not_expected',free=8192))
    host_case('08B still open, one place, then two','07',card(free=16383),DONE,wait,during=later('08B_open',free=16384))
    host_case('08B still open, one place, then 08B fails','07',card(free=8192),DONE,wait,during=later('08B_open',files={JOB/'EXIT':b'1\\n'}))
    host_case('08B still open, one place, then 08B does not apply','07',card(free=8192),DONE,wait,during=later('08B_open',files={JOB/'EXIT':b'3\\n'}))
    host_case('08 C stopped for another reason','07',lambda c:(c.edit(RUN8/'HOLD',lambda z:z.update(category='RuntimeError')),c.away(RUN8/'certificate.json')),DONE,alone)
if group=='e':
    old=OLD['07'];alone=G('07')
    sender_case('sender: 08 C has not ended','07',lambda c:c.away(RUN8/'EXIT'))
    sender_case('sender: old certificate folder exists','07',mk(old/'certificate'))
    sender_case('sender: old program has not ended','07',lambda c:c.away(old/'EXIT'))
    sender_case('sender: memory added to the ruling','07',nothing,G('07',other_gpu_mib=4096))
    sender_case('sender: grant without the 08 field','07',nothing,G('07',s08_expected=None))
    host_case('08 C launcher end missing','07',lambda c:c.away(RUN8/'EXIT'),EARLY)
    host_case('08 C parent alive','07',proc(pids[4021607],stat=stat(pids[4021607],1141562446)),EARLY)
    host_case('08 C producer alive','07',proc(pids[3217429],stat=stat(pids[3217429],1142361740)),EARLY)
    host_case('another program of 08 C alive','07',proc(4243,cmdline=b'python\\0-B\\0'+str(RUN8/'code').encode()+os.sep.encode()+b'worker.py\\0'),EARLY)
    host_case('the old 08 program alive','07',proc(4242,cmdline=b'/usr/bin/python3\\0-IBS\\0'+str(OLD['08']).encode()+b'_code'+os.sep.encode()+b'supervisor.py\\0'),EARLY)
    host_case('the old 08 program has not ended','07',lambda c:c.away(OLD['08']/'EXIT'),EARLY)
    host_case('old 08 certificate folder exists','07',mk(OLD['08']/'certificate'),EARLY)
    host_case('old 07 certificate folder exists','07',mk(old/'certificate'),EARLY)
    host_case('wrong old stop digest','07',nothing,EARLY,G('07',old_hold='1'*64))
    host_case('common stop at 08 C','07',lambda c:c.write(RUN8/'COMMON_STOP',b'x'),adm())
    host_case('07B record changed','07',tail(H/'MT139-CL1311-07-a01.CL1330_07B/START'),EARLY)
    host_case('old formal answer changed','07',tail(shard(old/'formal/ledger',3)),want('1',True,'certificate_verify','ValueError',True))
    host_case('kept 07 C ledger changed','07',tail(H/'MT139-CL1311-07-a01/cold/certificate/LEDGER.jsonl'),want('1',True,'certificate_produce','ValueError',True))
    host_case('host name library changed','07',tail(root/'usr/lib/x86_64-linux-gnu/libnss_sss.so.2'),want('1',True,'certificate_produce','ValueError',True))
if group=='f':
    assert G('07')['s08_expected'] is True
    host_case('08B passed, 08 not started, one place, then 08 has loaded','07',card(free=8192),DONE,during=lambda c,s,g:(lambda r:(other('08',START=LIVE,RECEIPT=b'{}')(c),r)[1])(later('08B_passed')(c,s,g)))
    host_case('08 is loading','07',together(other('08',START=LIVE),card(free=16383)),DONE,during=later('08_loading',free=16384))
    host_case('08 died while loading','07',together(other('08',START=DEAD),card(free=8192)),DONE)
    host_case('08 failed on its own','07',together(other('08',START=LIVE,HOLD=b'{}',EXIT=b'1\\n'),card(free=8192)),DONE)
    host_case('supplement missing','07',lambda c:c.away(SUP),DONE,G('07'))
    host_case('08B stopped, its mark is not a stop for 07','07',lambda c:(c.write(SUP.parent/'HOLD',b'{}'),c.write(JOB/'EXIT',b'1\\n')),DONE,G('07'))
    host_case('common stop at 08B','07',lambda c:c.write(JOB/'COMMON_STOP',b'x'),adm(),G('07'))
    host_case('common stop at the 08 number','07',other('08',STOP=b'x'),adm())
if group=='g':
    both('two places: both run',16384,lambda t:max(t['07'][0],t['08'][0])<min(t['07'][1],t['08'][1]))
    both('one place: 08 first, then 07',12000,lambda t:t['08'][1]<=t['07'][0])
    both('one place left once 08 has loaded',14636,lambda t:t['08'][0]<t['07'][0]<t['08'][1])
print('group',group,'cases',n+0,'failures',bad);sys.exit(bool(bad))
'''
(W/'cases_ocert2.py').write_bytes((head+body).encode());compile(head+body,'cases_ocert2.py','exec');print('ok')
