set -eu
umask 077
/usr/bin/python3 -IBS -  <<'WFCODE'
import os,sys,socket,hashlib,stat,json,time
from pathlib import Path as P
from types import SimpleNamespace as NS
def need(v):
    if not v:raise ValueError('HOLD')
def sha(b):return hashlib.sha256(b).hexdigest()
B=P('/home/thsxw/cl788/wf1302b')
R=B/'review'
O=B.with_name('wf1302b_exit')
def source(p,h):
    st=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==1000090 and stat.S_IMODE(st.st_mode)==0o400)
    b=p.read_bytes()
    need(sha(b)==h)
    return b
need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
need(sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode and not sys.flags.optimize)
os.umask(0o077)
entry=NS(__name__='wf_entry')
exec(compile(source(R/'entry_adm02.py','effd83fe46e0ef861cee53ca6123e0f784adc5b03b83bbab6b751d1272903fd4'),'entry.py','exec'),vars(entry))
# No live tickets, old receipts, site status, runs, processes or data. Virtual filesystem only.
import io,contextlib
arm=r'''for _ in range(150):
    need(entry.absent(O/(entry.stem(a)+'.done.json')))
    p=O/(entry.stem(a)+'.armed.json')
    if not entry.absent(p):
        time.sleep(.15)
        r=entry.decode(entry.read(p))
        need(r['attempt']==a and r['ticket_sha']==ticket_sha and r['seed']==seed)
        print('WF241 ARMED',a,ticket_sha)
        break
    time.sleep(.2)
else:raise ValueError('unconfirmed HOLD')
'''
status=r'''seed=int(sys.argv[1])
a=entry.attempt(seed)
ticket=entry.read(R/(entry.stem(a)+'.ticket.json'))
t=entry.decode(ticket)
r=entry.decode(entry.read(O/(entry.stem(a)+'.armed.json')))
need(t['attempt']==r['attempt']==a and r['ticket_sha']==sha(ticket) and t['seed']==r['seed']==seed)
p=entry.view(a,'child')
if entry.absent(p):
    need(entry.absent(O/(entry.stem(a)+'.done.json')) and time.time()<t['expires_s'])
    print('WF241 WAIT')
else:
    c=entry.decode(entry.read(p))
    need(c['state']=='SPAWNED' and c['attempt']==a and c['ticket_sha']==sha(ticket) and c['parent']==r['parent'])
    print('WF241 SPAWNED',a,c['utc_s'],c['parent'],c['pid'],c['ticket_sha'])
'''
def admin_test(seed):
    a=entry.attempt(seed)
    prefix=('adm02.' if seed==20261006 else '')+a
    need(entry.stem(a)==prefix)
    for key,suffix in (('terminal','.json'),('child','.child.json'),('first','.first.json'),
                       ('intent','.intent.json'),('consume','.consume.json'),('room','.room.json'),
                       ('admin','.admin.json'),('public','.public.json')):
        need(entry.view(a,key)==O/(prefix+suffix))
    # Test only the new administrative acknowledgments. All lookups below are against RAM.
    paths={R/(prefix+'.ticket.json'):entry.enc(dict(attempt=a,seed=seed,expires_s=200))}
    h=sha(paths[R/(prefix+'.ticket.json')])
    armed=O/(prefix+'.armed.json')
    child=O/(prefix+'.child.json')
    done=O/(prefix+'.done.json')
    paths[armed]=entry.enc(dict(attempt=a,seed=seed,parent=101,ticket_sha=h,armed_ns=100000000000))
    checked=set()
    def missing(p):
        need(p in (done,armed,child))
        checked.add(p)
        return p not in paths
    virtual=NS(attempt=entry.attempt,stem=entry.stem,decode=entry.decode,view=entry.view,
               read=lambda p:paths[p],absent=missing)
    def exercise(text,expected,now=105):
        result=io.StringIO()
        env=dict(a=a,O=O,R=R,entry=virtual,sha=sha,ticket_sha=h,seed=seed,need=need,
                 sys=NS(argv=['fixture',str(seed)]),time=NS(time=lambda:now,sleep=lambda n:None))
        try:
            with contextlib.redirect_stdout(result):
                exec(compile(text,'admin-frame','exec'),env)
        except ValueError as exc:
            need(str(exc)=='HOLD' and expected is None and not result.getvalue())
            return
        need(expected is not None and result.getvalue()==expected+'\n')
    exercise(arm,'WF241 ARMED '+a+' '+h)
    exercise(status,'WF241 WAIT')
    exercise(status,None,200)
    paths[done]=b'fixture'
    exercise(status,None)
    exercise(arm,None)
    paths.pop(done)
    def child_record(parent):
        return entry.enc(dict(attempt=a,state='SPAWNED',parent=parent,pid=102,utc_s=110,ticket_sha=h))
    paths[child]=child_record(999)
    exercise(status,None)
    paths[child]=child_record(101)
    exercise(status,'WF241 SPAWNED '+a+' 110 101 102 '+h)
    need(checked=={armed,child,done})
    print('ADMIN_DELTA',seed,'STEM',prefix,'VIRTUAL_FRAMES_OK','CONFLICT_HOLD_OK')
for seed in entry.SEEDS:admin_test(seed)
print('ADMIN_DELTA PASS NO_LAUNCH')
WFCODE
