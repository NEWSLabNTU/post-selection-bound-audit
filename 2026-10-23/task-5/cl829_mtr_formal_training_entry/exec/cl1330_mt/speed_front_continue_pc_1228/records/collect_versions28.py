from pathlib import Path
import sys,hashlib,json,re,os,traceback
src=Path(__file__).resolve()
home=src.parent.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
rec=home/'records'
tc=root/'cl_mainline_coord_resume_20261226/takeover'
d='RESOURCE_RULE_PARALLEL_20261228'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
from datetime import datetime,timezone,timedelta
say('PC',datetime.now(timezone(timedelta(hours=8))).isoformat())
mt=home.parent
def bind(f,h,r,rh):
    ck(str(r),r.is_file(),True)
    b=r.read_bytes();ck('claims sha',sha(b),rh)
    v=b.decode('utf-8-sig').splitlines()
    ck('last',v[-1],'RESULT: PASS')
    ck('bound',[x.split()[-1] for x in v if x.lower().startswith('draft sha256 after fill:')],[h])
    ck(str(f),f.is_file(),True)
    a=f.read_bytes();ck('body sha',sha(a),h)
    return a.decode('utf-8-sig').splitlines()
def order(k,h,rh):return bind(tc/(k+'.md'),h,tc/('CLAIMS_'+k+'.txt'),rh)


o=["CUSTODY_AND_ROOT_CONTINUE_20261228","20903b89976057f91d6c5cc86db8cf6fef8232454b449584f9aa8c998645445b","8662f4611b4c3bcaf02066d7928cbd2234a63e5f5022b16bdc1587f1179557ce"]
ds=order(*o)
tab={p[0]:(root/p[2][3:],p[3]) for p in (l.split(' | ') for l in ds) if len(p)==4 and p[1]=='sha' and p[2].startswith('T5'+chr(92))}
def known(k):
    f,h=tab[k]
    raw=f.read_bytes()
    ck(k+' '+f.name,sha(raw),h)
    return raw

base=mt/'first_read_pre06'
t=known('C3182').decode('utf8')
c=known('C3183').decode('utf8')
seen={"9602":["3d995f880abe7baeb1935adbb6b535ce76bc46a6c7b6bf05718c880621882c79","07e149c5c1709713fae71cd8b2558c7e798b22e2a79497d1f3c9640353b4e547"],"45301":["b6e06b456a60048b7abf836c4c6aea3eed58a63ef5553f140ec3d2b58f500f79","ddcc89d593fa273bda4cb85d6976b43015811bc665787b7a21d490ba0bba2743"],"45302":["3da66a097a78263f0bf1b46577a07a22889031acc66318c9d884dbec292f6318","c5cd2d81ca3035e4027aa5981bf3dcedc9f1e5924d05d3735764fe8d4c679d26"]}
work=c.splitlines()[1].split(' ',1)[1]
active=(base/'ACCEPTANCE_PLAN_PRE06_20261225_r2.md').read_bytes()
say('PC original administrative plan (scope only), observed',sha(active),'expected design evidence only')
for name,k in [('C3103','earlier assignment'),('C3120','custodian stop'),('C3096','authority scope')]:
    doc=known(name)
    say(k,'PC-issued request SHA mentions observed',[n for n,(h,b) in seen.items() if h.encode() in doc],'expected inventory only, direct deployment evidence required for actual use')
for n,(h,b) in seen.items():
    fn='b02_run_'+n+'.sh'
    script_bytes=(base/'site241'/fn).read_bytes()
    a=(base/'site241'/('b02_'+n+'.part')).read_bytes()
    ck('PC request '+n,sha(script_bytes),h)
    ck('PC filled template '+n,sha(a),b)
    text=script_bytes.decode('utf8').splitlines()
    ck('static D '+n,text[3],'D='+work)
    ck('same template and cwd handoff '+n,(script_bytes.endswith(a),text[8],text[6376],
        'bash run.sh $D' in text[6390]),(True,'cd "$D"','cd "$1"',True))
    ck('static operands '+n,[text[j-1] for j in (6385,6386,6388)],[t.splitlines()[j-1] for j in (20,21,23)])
    say('earlier plan mention of script and digest',n,'observed',fn.encode() in active,h.encode() in active,'expected administrative coverage only')
ck('acceptance output',sha((rec/'check_run_root28.txt').read_bytes()),'b2a180f0ee316632aecec69d64d1715a2b668596769e98dd0f5785c15ed5b012')
v=(rec/'check_run_root28.txt').read_text(encoding='utf8').splitlines()
say('acceptance rows',len(v),'observed/expected lines',sum('observed' in l and 'expected' in l for l in v))
for tag in ['administration','member routing']:
    ix=[i for i,l in enumerate(v,1) if ' '+tag+' observed ' in l]
    say('locator',tag,ix)
    ck(tag+' original outcomes',sum('observed accepted expected accepted' in v[i-1] for i in ix),2)
    ck(tag+' expected stage rejections',sum('observed stage expected stage' in v[i-1] for i in ix),12)
ck('E edited JS after use',sha((rec/'root_editor_first/fixed.js').read_bytes()),'b8d885b0fe997007648414d2903d9beaf9568140b25e314fa61e6fc4f74763d0')
ck('after',sha(src.read_bytes()),sys.argv[1])
