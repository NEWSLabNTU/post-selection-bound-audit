from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

import os,stat,ast,time
folder=root/'cl131_post_seed2_tools/phase_b/ssh_log'
def logdata(n,p,pin):
    q=folder/(str(n)+'_10.4.42.241')
    m=json.loads((q/'meta.json').read_bytes())
    say(q,m)
    ck('identity',(m['host'],m['n'],m['rc'],m['request_sha256']),('10.4.42.241',n,0,pin))
    ck('source',sha(p.read_bytes()),pin)
    for k in ('request','stdout','stderr'):
        b=(q/(k+'.txt')).read_bytes()
        say(k,'lines',len(b.splitlines()),'raw',sha(b),'CRLF',b.count(b'\r\n'))
        if k=='request':
            b=b.replace(b'\r\n',b'\n')
            ck('lf',b==p.read_bytes(),True)
        ck(k,sha(b),m[k+'_sha256'])
        if k=='stdout':s=b.decode()
        if k=='stderr':ck('stderr empty',len(b),0)
    return s
r=home/'RELEASE.json'
rp='c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9'
ck('release',sha(r.read_bytes()),rp)
v=json.loads(r.read_bytes())

from datetime import datetime
assertion='fbed8c453aa7704d7d8204250d61e199d454aa90b2d14fbcafd1e60e0a632f76'
dis=root/'cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_WOMD_SINGLE06_20261226_r2.md'
ck('dispatch',sha(dis.read_bytes()),assertion)
pins={}
for row in dis.read_text('utf-8-sig').splitlines():
    a=row.split(' | ')
    if len(a)==4 and a[1]=='exec':pins[a[0]]=(root/a[2][3:],a[3])
last=None
def take(n,k,tag):
    global last
    p,hash_=pins[k]
    s=logdata(n,p,hash_)
    d=folder/(str(n)+'_10.4.42.241')
    m=json.loads((d/'meta.json').read_bytes())
    t,u=[datetime.fromisoformat(m[name]) for name in ['start','end']]
    if last is not None:
        say(n,'operator handoff, seconds at PC clock resolution',(t-last).total_seconds())
        ck('non-overlap',t>=last,True)
    ck('clock order',u>=t,True)
    last=u
    if tag:
        q=rec/('wire_'+p.name+'_'+tag+'.txt')
        say('carrier receipt',q,sha(q.read_bytes()))
        ck('same request',str(d) in q.read_text(encoding='utf-8'),True)
    return s

last=datetime.fromisoformat(json.loads((folder/'12713_10.4.42.241/meta.json').read_bytes())['end'])
s=take(12714,'C11','0009')
u=take(12715,'C76','0001')
ck('look0 stdout',sha(s.encode()),'72cd61d9eed3440cb8c1c64146716edd45943cd294642505d05c97c68447eb25')
ck('close06 stdout',sha(u.encode()),'be5d9df9400429be81a65ad51130fa0c132e5d0d9fb222dbaf93c6646332383f')
x=json.loads(u.splitlines()[-1])
ck('closing',(x['release'],x['seed'],x['exit_rc'],x['points'],x['opened']),(rp,'20261006',0,[True]*4,True))
ck('last exit','step 20261006_01 ended '+x['at']+' rc 0 after ' in s,True)
ck('parent not there','the parent: not there' in s.splitlines(),True)
ck('check gate', 'gate passed", last "F ACCEPTED, C accepted"' in s,True)
ck('all four','EXIT rc 0 yes; gate passed yes; F ACCEPTED, C accepted yes; HANDED acceptance 0, judged none, open empty yes' in s,True)
opened=[y for y in s.splitlines() if y.startswith('seed 20261006: label opened ')]
ck('same opening count',len(opened),1)
ck('same opening time',opened[0].split(';')[0].split()[-1],'2026-12-26T20:32:27+0800')
arms=opened[0].split('; sealed: ')[1].split(', ')
for k in ('F_product','F_decision','F_gain','F_pick'):
    ck('sealed '+k,arms.count(k),1)
say('administrative alerts only',[v.split(' <- ')[0] for v in s.splitlines() if 'TELL THE OWNER' in v])
ck('repeated count','seed 20261006: label files read; asked for again %d times'%x['read_again'] in s.splitlines(),True)
off=re.findall(r'^seed 20261006: windows whose later times are off the grid of 0\.1 s by more than 50 ms: (\d+) of (\d+)$',s,re.M)
say('off-grid input lines',len(off),'expected one after scan')
log=root/v['access_log']['path'][3:]
ck('path',log==root/'cl250_womd_eval_ledger_forward/WOMD_EVAL_TRUTH_ACCESS_LOG.md',True)
ck('normal file',(log.is_file(),log.resolve()==log,log.stat().st_nlink),(True,True,1))
data=log.read_bytes()
base='9e84fe9d0ded3f5b963503cd87b8c2792c9ba11b565bf9574eef943bf14b2abf'
line=data.splitlines()[159]
start=json.loads(line)
ck('start line 160',sha(line),'41cc2ebd49ce54e8f44811db75e555415fa8aefc2aaf4281852c85f8491eb7b3')
ck('prefix',sha(data[:21454]+line+b'\n'),base)
def endrow(t):
    return dict(kind='end', time=t,purpose=start['purpose'],start_line_sha256=sha(line),start_line_hash_includes_lf=False,host=v['host'],run_root=v['root'],seed=int(x['seed']),exit_code=x['exit_rc'],outcome='交接了',stage='20261006_01',ended_at=x['at'],label_openings=len(opened),read_again=x['read_again'],future_off_the_grid=int(off[0][0]),scenarios=int(off[0][1]),access_record_sha256=x['access'],handed_sha256=x['handed'],release_sha256=rp,watch_receipt=12714,close_receipt=12715)

say('log size,sha',len(data),sha(data),'expected original+start',base)
ck('same line count',len(data.splitlines()),160)
ck('no other change',sha(data),base)
if len(off)==1:
    ck('scope',int(off[0][1]),v['counts'][0])
    ck('valid admin count',0<=int(off[0][0])<=v['counts'][0],True)
    proposal=json.dumps(endrow('CLOCK_AT_APPEND'),ensure_ascii=False,separators=(',',':')).encode()
    say('draft for approved shared log only',sha(proposal))
    with (rec/'s06end_fields.json').open('xb') as fd:fd.write(proposal)
ck('after',sha(src.read_bytes()),sys.argv[1])
