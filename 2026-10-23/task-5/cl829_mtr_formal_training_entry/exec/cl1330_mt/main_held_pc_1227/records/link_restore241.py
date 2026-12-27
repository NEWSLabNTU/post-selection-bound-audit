from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
base=root/'cl_mainline_coord_resume_20261226/takeover'
name='DISPATCH_MTR_MAIN_AFTER_RESTORE_20261227'
doc=base/(name+'.md')
claims=base/('CLAIMS_'+name+'.txt')
dp='05d3dbb169471eb3abbff85e245c2414996c687bf017aafd8eed63d5ec70f35a'
cp='bc2800cf6e430f069de3a15c92a31457be244bfeec94a7c0a7b3c3534c68baab'
import types,datetime
sid='01a2747b-2e5c-7e52-aacc-9b289c34a491'
ck('original session',os.environ.get('CODEX_THREAD_ID'),sid)
ck('claims',sha(claims.read_bytes()),cp)
d=doc.read_bytes()
ck('dispatch',sha(d),dp)
lines=d.decode('utf-8-sig').splitlines()
def stamp():return datetime.datetime.now().astimezone().isoformat()
refs={}
for v in lines[67:123]:
    k,role,path,h=v.split(' | ')
    if role not in ('sha','exec') or not path.startswith('T5\\') or '..' in Path(path).parts or Path(path[3:]).is_absolute():raise SystemExit('unknown path')
    refs[k]=(role,root/path[3:],h)
def known(k):
    role,f,h=refs[k]
    x=f.read_bytes()
    ck(k+' '+str(f),sha(x),h)
    return x
def rxmod(raw):
    rx=types.ModuleType('custody_read_only')
    rx.__file__=str(refs['C1013'][1])
    exec(compile(raw,rx.__file__,'exec'),rx.__dict__)
    return rx
def status(rx):
    ck('exact host',rx.HOST,'10.4.42.241')
    ck('owner root',rx.ROOT,root)
    ck('paths',(rx.WRAPPER,rx.SCRIPT,rx.REF),tuple(refs[x][1] for x in ('C920','C952','C301')))
    ck('pins',(rx.WP,rx.SP,rx.RP),tuple(refs[x][2] for x in ('C920','C952','C301')))
    ck('private location',rx.TARGET,root/'cl_mainline_private_20261226/mtr_womd_main_held_1227')
    ck('current owner and protected ACLs',rx.inspect(rx.PRIVATE,rx.TARGET),2)
    ck('unused including dangling link handoff02',os.path.lexists(rx.TARGET/'handoff02'),False)
    ck('wrapper registry',rx.PUBLIC.is_dir(),True)
    count=sum(p.is_dir() for p in rx.PUBLIC.iterdir())
    say('numbering only, not reserved',count)
    ck('next ordinal unoccupied on this host',os.path.lexists(rx.PUBLIC/('%04d_%s'%(count+1,rx.HOST))),False)
    say('local observation',stamp())

stage=src.stem
before=(rec/'before_restore241.txt').read_bytes()
ck('before',sha(before),'4592ee6d6dff70cdc307e63210cb89e9565d7e7fde678ff4cf058f785f32b0c6')
outer=(rec/(stage+'_outer.json')).read_bytes()
ck('outer bytes',sha(outer),sys.argv[2])
result=json.loads(outer)
say('outer exit observed',result['exit_code'],'expected 0')
rx=rxmod(known('C1013'))
known('C920')
request=known('C952')
def number(b):return int(re.search(rb'numbering only, not reserved (\d+)',b).group(1))
def proof(n,payload):
    folder=rx.PUBLIC/('%04d_%s'%(n,rx.HOST))
    say('ticket',folder)
    v=(folder/'request.txt').read_bytes()
    m=(folder/'meta.json').read_bytes()
    say('request.txt file SHA',sha(v),'lines',len(v.splitlines()))
    ck('normalized request',sha(v.replace(b'\r\n',b'\n')),sha(payload))
    say('meta.json SHA',sha(m),'lines',len(m.splitlines()))
    obj=json.loads(m)
    ck('identity',(obj['n'],obj['host'],obj['request_sha256']),(n,rx.HOST,sha(payload)))
    say('observed time',obj['start'],obj['end'])
    ck('chronology',datetime.datetime.fromisoformat(obj['start'])<=datetime.datetime.fromisoformat(obj['end']),True)
    say('true exit observed',obj['rc'],'expected 0')
    return folder,obj

ids=re.findall(r'\[ssh_log\] #(\d+) host=10\.4\.42\.241 rc=(\S+)',result['output'])
ck('one local receipt',len(ids),1)
n=int(ids[0][0])
ck('new number',n>number(before),True)
ticket,m=proof(n,b'nvidia-smi --help >/dev/null 2>&1')
ck('wrapper rc identity',ids[0][1],str(m['rc']))
empty=[]
for k in ['stdout','stderr']:
    b=(ticket/(k+'.txt')).read_bytes()
    ck(k+' SHA256',sha(b),m[k+'_sha256'])
    say(k,'empty observed',b==b'','expected True','lines',len(b.splitlines()))
    empty.append(b==b'')
ck('outer and real and empty',(result['exit_code'],m['rc'],*empty),(0,0,True,True))
ck('pure administrative response',result['output'].strip(),'[ssh_log] #%d host=10.4.42.241 rc=0'%n)
status(rx)
say('confirmed link',n)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
