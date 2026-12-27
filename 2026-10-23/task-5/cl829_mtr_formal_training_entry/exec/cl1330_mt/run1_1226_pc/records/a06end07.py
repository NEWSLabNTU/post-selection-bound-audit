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
assertion='106d0ae25416dd3a3ce7a769106cc55a855f3882c206e983d05ace30594112ff'
dis=root/'cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_WOMD_AFTER06_20261226.md'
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

# Only same-seed watch and closure from the bound carrier, administrative fields for a passed exit.
def closed_state(seed,watch_no,watch_key,watch_tag,close_no,close_key):
    ck('seed/closing script',(seed,close_key) in [('20261007','C114'),('20261008','C115')],True)
    ck('look',watch_key in ('C110','C111'),True)
    s=take(watch_no,watch_key,watch_tag)
    u=take(close_no,close_key,'0001')
    x=json.loads(u.splitlines()[-1])
    ck('closing',(x['release'],x['seed'],x['exit_rc'],x['points'],x['opened']),(rp,seed,0,[True]*4,True))
    ck('last exit','step '+seed+'_01 ended '+x['at']+' rc 0 after ' in s,True)
    lines=[l for l in s.splitlines() if l.startswith('seed '+seed+': ')]
    ck('last check','gate passed", last "F ACCEPTED, C accepted"' in '\n'.join(lines),True)
    ck('all four','EXIT rc 0 yes; gate passed yes; F ACCEPTED, C accepted yes; HANDED acceptance 0, judged none, open empty yes' in '\n'.join(lines),True)
    opened=[l for l in lines if l.startswith('seed '+seed+': label opened ')]
    ck('opening lines',len(opened),1)
    say('admin opened',opened[0].split(';')[0].split()[-1])
    arms=opened[0].split('; sealed: ')[1].split(', ')
    ck('F_product',any(k.split('_')[:2]==['F','product'] for k in arms),True)
    say('sealed names',arms)
    say('administrative alerts only',[l.split(' <- ')[0] for l in lines if 'TELL THE OWNER' in l])
    ck('repeated count','seed '+seed+': label files read; asked for again %d times'%x['read_again'] in lines,True)
    off=re.findall(r'^seed '+seed+r': windows whose later times are off the grid of 0\.1 s by more than 50 ms: (\d+) of (\d+)$',s,re.M)
    ck('off-grid line present',len(off),1)
    log=root/v['access_log']['path'][3:]
    ck('path',log==root/'cl250_womd_eval_ledger_forward/WOMD_EVAL_TRUTH_ACCESS_LOG.md',True)
    ck('normal file',(log.is_file(),log.resolve()==log,log.stat().st_nlink),(True,True,1))
    data=log.read_bytes()
    ll=data.splitlines(keepends=True)
    ck('06 prefix through L161',sha(b''.join(ll[:161])),'dd7427b5b120bbf283cbfc80b643640cbea935a0d68205719bd37a769506f9fb')
    line=ll[159].rstrip(b'\r\n')
    start=json.loads(line)
    ck('start line 160',sha(line),'41cc2ebd49ce54e8f44811db75e555415fa8aefc2aaf4281852c85f8491eb7b3')
    ck('log ends LF',data.endswith(b'\n'),True)
    def endrow(t):
        return dict(kind='end',time=t,purpose=start['purpose'],start_line_sha256=sha(line),start_line_hash_includes_lf=False,host=v['host'],run_root=v['root'],seed=int(x['seed']),exit_code=x['exit_rc'],outcome='交接了',stage=seed+'_01',ended_at=x['at'],label_openings=len(opened),read_again=x['read_again'],future_off_the_grid=int(off[0][0]),scenarios=int(off[0][1]),access_record_sha256=x['access'],handed_sha256=x['handed'],release_sha256=rp,watch_receipt=watch_no,close_receipt=close_no)
    return data,endrow

seed="20261007"
data,endrow=closed_state(seed,12728,"C111","0008",12730,"C114")

matches=[(i+1,json.loads(line).get('seed')) for i,line in enumerate(data.splitlines()) if rp.encode() in line and i>=160]
say('previous end lines',matches)
ck('previous same-run seeds',[a[1] for a in matches],list(range(20261006,int(seed))))
t=datetime.now().astimezone().isoformat(timespec='seconds')
ck('after exit',datetime.fromisoformat(t)>=last,True)
plan=json.dumps(dict(length=len(data),sha256=sha(data),line_no=len(data.splitlines())+1,row=endrow(t)),ensure_ascii=False,allow_nan=False,separators=(',',':')).encode()
with (rec/('a06end_'+seed+'_fields.json')).open('xb') as fh:fh.write(plan)
say('plan hash',sha(plan),'preimage',sha(data),'bytes',len(data),'append line',len(data.splitlines())+1,'at',t)
ck('after',sha(src.read_bytes()),sys.argv[1])
