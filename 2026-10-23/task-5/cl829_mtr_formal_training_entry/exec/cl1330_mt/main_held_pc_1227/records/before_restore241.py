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

ck('step0',sha((rec/'step0_restore241.txt').read_bytes()),'53405090d76d77b8a449b8b8ffa2b306af6ebf6fdc50b6f09ab023e237ffeb6e')
ck('total refs',len(refs),56)
ck('executable roles',sorted(k for k,u in refs.items() if u[0]=='exec'),['C1013','C920','C952'])
raw={k:known(k) for k in refs}
for c,a in [('C927','C928'),('C942','C943'),('C960','C961'),('C967','C968'),('C998','C999'),('C1011','C1012'),('C1014','C1015'),('C1101','C1102')]:
    z=raw[a].decode('utf-8-sig').splitlines()
    ck(a+' last',z[-1],'RESULT: PASS')
    ck(a+' bound',[q for q in z if q.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+refs[c][2]])
for k in ['C963','C1019']:ck('previous checks '+k,raw[k].decode('utf-8-sig').splitlines()[-1],'RESULT: PASS')
for k,msg in [('C910','请先把 MTR WOMD 主表和保留项名单按原权限交出来，取速度的接口排在它后面，两件不要并成一次。'),('C1100','SSH恢复了，先把 MTR WOMD 主表和保留项名单交出来，速度接口另单办理。')]:
    obj=json.loads(raw[k])
    ck(k+' authority',(obj['thread'],obj['original']['type'],obj['original']['content'][0]['text'].splitlines()[0]),('01a278fd-4f4d-72d1-9018-7cd1f5bd5826','userMessage',msg))
for k,num in [('C975',12742),('C1024',12743)]:
    x=raw['C1028'].decode('utf-8-sig')
    ck('prior ticket '+k,(k+" original observed ("+str(num)+", '10.4.42.241')" in x,k+" terminal observed (255, b'', b'ssh: connect to host 10.4.42.241 port 22: Connection timed out')" in x),(True,True))
ck('only retargeted',raw['C1013'].replace(b"TARGET/'handoff02'",b"TARGET/'once'")==raw['C959'],True)
ck('three positions',raw['C1013'].count(b"TARGET/'handoff02'"),3)
ck('first command',lines[11],r'python -IB -X utf8 cl131_post_seed2_tools\phase_b\ssh_log.py 10.4.42.241 --cmd "nvidia-smi --help >/dev/null 2>&1" --timeout 60')
ck('second command',lines[17].split('#')[0].strip(),r'python -IB -X utf8 cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\receive_after_timeout.py --approved-once e9216a77a8872ebbbc7f246c76c9cccf9215c3d7eb8402ff37460201531b4e89 72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3')
ck('request first line',raw['C952'].splitlines()[0],b'nvidia-smi --help >/dev/null 2>&1 || exit 70')
ck('same account and strict checks',all(x in raw['C920'] for x in [b"StrictHostKeyChecking=yes",b"BatchMode=yes",b"'thsxw@' + a.host",b"DENY.search(checked)"]),True)
rx=rxmod(raw['C1013'])
status(rx)
say('Independent local checks only. Exclusive slot, no withdrawal and no concurrent request per current assignment and original session.')
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
