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

import types, os, datetime
doc=root/r'cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_MAIN_HELD_241_20261227_r4.md'
receipt=root/r'cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_MAIN_HELD_241_20261227_r4.txt'
ck('current account thread',os.environ.get('CODEX_THREAD_ID'),'01a2747b-2e5c-7e52-aacc-9b289c34a491')
ck('adjacent claims',sha(receipt.read_bytes()),'97b96c47f3c124b648f96bf46ee58c6b128ff781bc0586944c7fe64a7c0168d0')
body=doc.read_bytes()
ck('dispatch',sha(body),'207a6bf70fabe15d4d3fe39292e9ab27f6eaa55433156a2191c81fa2001fc6a0')
lines=body.decode('utf-8-sig').splitlines()
refs={}
for v in lines[79:137]:
    tag,kind,name,pin=v.split(' | ')
    ck('binding '+tag,(kind in ('sha','exec'),name.startswith('T5\\'),'..' not in Path(name).parts), (True,True,True))
    fn=root/name[3:]
    raw=fn.read_bytes()
    ck(tag+' '+name,sha(raw),pin)
    refs[tag]=(kind,fn,raw,pin)
ck('total',len(refs),58)
ck('executable roles',sorted(k for k,u in refs.items() if u[0]=='exec'),['C920','C952','C959'])
for c,a in [('C927','C928'),('C942','C943'),('C960','C961'),('C967','C968')]:
    z=refs[a][2].decode('utf-8-sig').splitlines()
    ck(a+' last',z[-1],'RESULT: PASS')
    ck(a+' bound',[q for q in z if q.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+refs[c][3]])
ck('previous check only',refs['C963'][2].decode('utf-8-sig').splitlines()[-1],'RESULT: PASS')
ck('owner directive','请先把 MTR WOMD 主表和保留项名单按原权限交出来，取速度的接口排在它后面，两件不要并成一次。' in refs['C910'][2].decode('utf-8-sig'),True)
ck('exact command',lines[24].split('#')[0].strip(), 'python -IB -X utf8 '+str(refs['C959'][1].relative_to(root))+' --approved-once '+refs['C959'][3]+' '+refs['C952'][3])
ck('first command',refs['C952'][2].splitlines()[0],b'nvidia-smi --help >/dev/null 2>&1 || exit 70')
rx=types.ModuleType('receipt_boundary')
rx.__file__=str(refs['C959'][1])
exec(compile(refs['C959'][2],rx.__file__,'exec'),rx.__dict__)
ck('owner root',rx.ROOT,root)
ck('paths',(rx.WRAPPER,rx.SCRIPT,rx.REF),(refs['C920'][1],refs['C952'][1],refs['C301'][1]))
ck('pins',(rx.WP,rx.SP,rx.RP),(refs['C920'][3],refs['C952'][3],refs['C301'][3]))
ck('private location',rx.TARGET,root/'cl_mainline_private_20261226/mtr_womd_main_held_1227')
ck('current owner and protected ACLs',rx.inspect(rx.PRIVATE,rx.TARGET),2)
ck('unused named path including dangling link',os.path.lexists(rx.TARGET/'once'),False)
ck('wrapper registry',rx.PUBLIC.is_dir(),True)
count=sum(p.is_dir() for p in rx.PUBLIC.iterdir())
say('numbering directory count only, not reserved',count)
ck('next ordinal unoccupied on this host',os.path.lexists(rx.PUBLIC/('%04d_%s'%(count+1,rx.HOST))),False)
say('no prior access by this helper. Dispatcher handover and no withdrawal are checked in current messages by original operator.')
say('local at',datetime.datetime.now().astimezone().isoformat())
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
