from pathlib import Path
import hashlib
d=Path(__file__).resolve().parent
count=0
def check(name,want,got):
    global count
    count+=1
    print(count,name,'expected',want,'observed',got,file=o,flush=True)
    if type(want)!=type(got) or want!=got:raise SystemExit(2)
def rejects(fn):
    try:fn()
    except g['Hold']:return 'HOLD'
    except g['Missing']:return 'MISSING'
    return 'ACCEPT'
def inspect_wire(reply,allow):
    def verify(n=123456,rc=0,wrapper=0,packet=reply,err=b'',pin=jobpin,act=None,m_ix=None):
        meta=wire(dict(host='10.4.42.241',n=n,rc=rc,start='2026-12-01T00:00:00+08:00',end='2026-12-01T00:01:00+08:00',
                       request_sha256=jobpin,stdout_sha256=sha(packet if act is None else act),stderr_sha256=sha(err)))
        return inspect_once(123456,pin,wrapper,g['MODE'],request,meta,packet,err,g['validate'])
    check('receipt only',allow,verify())
    for k,kw in [('wrong number',{'n':123455}),('effective rc',{'rc':41}),('timeout',{'rc':'timeout'}),
                 ('wrong issuer pin',{'pin':hashof(7)}),('wrapper exit',{'wrapper':1}),('wrong stream',{'act':b'other'}),
                 ('warning',{'err':b'warning'}),('extra text',{'packet':reply+b'X'})]:
        check(k,'HOLD',verify(**kw))
    doc=json.loads(reply)
    doc['rows'][0]='forbidden'
    check('out-of-contract row','HOLD',verify(packet=wire(doc)))
    doc=json.loads(reply)
    doc['downstream_release']=True
    check('false release mandatory','HOLD',verify(packet=wire(doc)))
def init(job,pin):
    global jobpin,g,request,inspect_once
    jobpin=pin
    b=(d/'fake.py').read_bytes()
    check('fixture','32e16073309dbd5dbf750e9303b394a5ceb03027258d6a819edb6de8be13225f',hashlib.sha256(b).hexdigest())
    exec(compile(b,'<fixture>','exec'),globals())
    g,request,inspect_once=parsejob(job,pin,check)

with (d/'records/admin_test.txt').open('x',encoding='utf8',newline='\n') as o:
    init('admin','600d584fde48b2378b70ff16a5f892e81bebf3a963129b0ad21a7376866f3622')
    r=Fake(g)
    packet=g['emit'](r)
    rows=json.loads(packet)['rows']
    check('exact record scope',True,r.seen==set(r.scope) and len(r.seen)==29)
    check('no aggregate member access',False,any('/private/' in k for k in r.seen))
    check('no raw identifier or pin',False,bool(re.search(rb'[a-f0-9]{16}|[0-9]|[/\\]',packet)))
    check('installed + full wait',True,len(rows)==3 and all(x['five_steps']==x['install']==x['parent_wait']=='LINKED' for x in rows))
    check('independent missing not inferred',True,all(x['overall']==x['independent_history']==x['loaded_receiver']=='UNPROVEN' for x in rows))
    for k in ('seed','parent','rc','internal','operator','handler'):
        check(k,'HOLD',rejects(lambda:g['emit'](Fake(g,k))))
    rr=json.loads(g['emit'](Fake(g,'member')))['rows']
    check('one recorded member missing',['LINKED','LINKED','MISSING'],rr[1]['recorded_members'])
    rr=json.loads(g['emit'](Fake(g,'gap')))['rows']
    check('one seed missing',['LINKED','MISSING','LINKED'],[x['seed_commit'] for x in rr])
    check('no chain upgrade',True,all(x['five_steps']=='MISSING' for x in rr))
    rr=json.loads(g['emit'](Fake(g,'noreg')))['rows']
    check('other eligible checks survive',True,all(x['install']=='MISSING' and x['parent_wait']=='LINKED' for x in rr))
    inspect_wire(packet,'IDENTITY_STATUS_ONLY')
    print('PASS synthetic only',count,file=o)
    print(count,'checks')
