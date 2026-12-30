"""PC incremental acceptance. No worker, no attempt to use a site, target or credential."""
import ast,hashlib,sys,subprocess,io,zipfile,inspect
from types import SimpleNamespace as Obj
from pathlib import Path
D=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def need(v):
    if not v:raise ValueError('structure')
def refused(f):
    try:f()
    except ValueError:return
    raise ValueError('accepted')
def bound(name,h):
    data=(D/name).read_bytes()
    need(sha(data)==h)
    return data
load={}
exec(compile(bound('boot_j.py','8c80ee9ea59d9481ed09f6355aa64104d0b788d94fd184308ee07e384e002f07'),'boot_j.py','exec'),load)
pin='57db86c51bcdf92c9586bb910e1d5d6effb46909bdd83bde0f0e98e502e9bb45'
b=bound('holder_j.zip',pin)
refused(lambda:load['load'](b+b'!',pin))
h,a=load['load'](b,pin)
refused(lambda:load['load'](b,pin))
s=h.unpack(b,pin,'S3')
w=h.unpack(b,pin,'HELD')
need(set(s)=={'w06.pyz','seed_h.sh','launch_h.sh'} and set(w)==set(s)-{'launch_h.sh'})
need(sha(s['w06.pyz'])==h.s3.order_h.PROGRAM and h.wf.PROGRAM!=h.s3.order_h.PROGRAM)
need(h.s3.ROLE=='06' and h.ROLES==('06','07','08'))
need('verified_disposition' in inspect.signature(h.s3.keeper06).parameters)
need(set(inspect.signature(a.s3_stage).parameters)=={'role','keeper_bytes','order_bytes','approved_sha256'})
refused(lambda:h.unpack(b,pin,'BOTH'))
refused(lambda:h.wf.origin(s['w06.pyz']))
root,release=h.wf.origin(w['w06.pyz'])
need(type(root) is str and root.startswith('/') and h.pin(release))
print('PASS exact cold bundle, original S3 bridge, held archive origin, wrong bytes, duplicate module and branch isolation')
pj=h.pj
fake='/example'
rows=tuple(Obj(i=i,sid='t'+str(i),ego='fake',path=fake+'/d/'+str(i)+'.pkl',
    digest=sha(str(i).encode()),excluded=i%700==0) for i in range(5867))
ident=[(v.i,v.sid,v.ego,v.excluded) for v in rows]
raw=pj.payload(rows)
live,binding=pj.bind(raw,fake,'MEMORY_ONLY',ident)
expected=hashlib.sha256()
for v in rows:
    expected.update(('['+str(v.i)+',"'+v.sid+'","fake",'+('true' if v.excluded else 'false')+',"'+v.digest+'"]\n').encode())
need(len(live)==5858 and live[0][0]==rows[1].path and binding['order']==expected.hexdigest()
     and binding['projection']==sha(raw))
for k,bad in (('i',0),('sid','t0'),('ego','bad'),('path',rows[0].path),('excluded',True),('digest','?')):
    y=vars(rows[1]).copy()
    y[k]=bad
    raw2=pj.payload((rows[0],Obj(**y))+rows[2:])
    refused(lambda:pj.bind(raw2,fake,'MEMORY_ONLY',ident))
refused(lambda:pj.payload(rows[:-1]))
refused(lambda:pj.bind(raw,fake+'/else','MEMORY_ONLY',ident))
print('PASS fictitious full ordered cursor, exclusion, source-order wire and single-field negatives')
order=sha(b'example')
outer=b'START 06 22\n'
ok=outer+b'OUTER 06 0\n'
claim=dict(role='06',order=order,downstream_release=False,pid=23,born='9',start_ns=1)
ex=dict(role='06',order=order,downstream_release=False,child=24,rc=0,wait=0,commit=sha(b'example-commit'),time_ns=2)
def state(o=ok,c=claim,before=True,hold=False,d=ex):return a.disposition('06',order,o,c,before,hold,d)
need(state(None,None,False,False,None)=='UNCONFIRMED' and state(outer,None,False,False,None)=='START_ONLY')
need(state(outer,before=False,d=None)=='CLAIM_RECORDED' and state(outer,d=None)=='PRETARGET_RECORDED')
need(state(outer)=='WAITED_ONLY' and state()=='EXIT_CHAIN_OK')
for changes in [dict(d=None),dict(o=ok[:-2]+b'1\n'),dict(before=False),dict(hold=True),dict(c=dict(claim,role='07')),
                dict(d=dict(ex,order=sha(b'other'))),dict(d=dict(ex,child=23)),dict(d=dict(ex,wait=9))]:
    refused(lambda:state(**changes))
print('PASS administrative states, genuine-exit requirements, conflict, nonzero and failure hold')
with zipfile.ZipFile(io.BytesIO(w['w06.pyz'])) as f:
    src=f.read('seed_h.py')
    access=f.read('access_h.py')
    need(b'==RELEASE' in src and b'anchor_h' not in src and b'lock.' not in src)
    need(b'sys.stdin.buffer.read' in access and b'stat.S_ISFIFO' in access)
    need(b'</dev/null' not in w['seed_h.sh'] and h.wf.PROGRAM.encode() in w['seed_h.sh'])
    need(b'RELEASE.json' not in f.read('source_h.py') and b'take_payload()' in f.read('source_h.py'))
    with zipfile.ZipFile(io.BytesIO(s['w06.pyz'])) as original:
        for name in ('prepare','targets','one','score_once'):
            def body(data):return [ast.dump(x) for x in ast.parse(data).body if isinstance(x,ast.FunctionDef) and x.name==name]
            need(len(body(src))==1 and body(src)==body(original.read('seed_h.py')))
for sh in (w['seed_h.sh'],bound('pool_h.sh','024a9548e3635611fcce0a32e7a728e752edfd5dcd252a8f8da65f37c4109e94')):
    r=subprocess.run([sys.argv[1],'--noprofile','--norc','-n'],input=sh,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    need(r.returncode==0 and not r.stdout and not r.stderr)
print('PASS one-way pipe, original prediction / target / score bodies unchanged, two new shell syntax checks only')
