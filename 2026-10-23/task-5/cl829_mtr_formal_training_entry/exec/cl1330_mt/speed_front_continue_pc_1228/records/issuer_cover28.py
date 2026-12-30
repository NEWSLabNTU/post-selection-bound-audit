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


o=["MT241_ISSUANCE_AND_CHECKPOINT_PC_20261228","029141929ed4619c60b17e59a42274c6a8c8a79ddd25872e3d2ec50a9c28ed7b","d7de77cfd9a31ef12b6f6c04e20b250982cb9887c81fe6648c4dcd9998230945"]
ds=order(*o)
tab={p[0]:(root/p[2][3:],p[3]) for p in (l.split(' | ') for l in ds) if len(p)==4 and p[1]=='sha' and p[2].startswith('T5'+chr(92))}
def known(k):
    f,h=tab[k]
    raw=f.read_bytes()
    ck(k+' '+f.name,sha(raw),h)
    return raw

base=mt/'first_read_pre06'
source_files={"3434":"site241/make_sign.py","3435":"site241/follow.py","3436":"CLAIMS_DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.txt"}
pinned=["b6e06b456a60048b7abf836c4c6aea3eed58a63ef5553f140ec3d2b58f500f79","3da66a097a78263f0bf1b46577a07a22889031acc66318c9d884dbec292f6318","3d995f880abe7baeb1935adbb6b535ce76bc46a6c7b6bf05718c880621882c79"]
def read_original_text(f):
    ck(f.name+' plain file at original location',f.is_file() and f.resolve()==f.absolute() and f.stat().st_nlink==1,True)
    b=f.read_bytes()
    say('new source',f.name,sha(b),'observed local identity expected inventory, no original launch proof')
    return b.decode('utf-8-sig').splitlines()
def title(t):
    x=re.sub(r"(?:[A-Za-z]:)?[/\\][^\s\x27\x22]*","[path]",t)
    return re.sub(r'\b[0-9a-fA-F]{24,}\b','[pin]',x[:360])
for k,rel in source_files.items():
    f=base/rel
    v=read_original_text(f)
    say('lines',k,len(v))
    for token in ('DESIGN_ORDER_2','FILL_LOCK_20261225','DESIGN_ORDER','FILL_LOCK','b02','b01','planted','blank','ssh_log','/run','run.sh','cwd','部署','签发','令号','脚本摘要'):
        ix=[i for i,w in enumerate(v,1) if token.lower() in w.lower()]
        say('keyword',k,token,'observed',ix,'expected administrative cross-reference, inventory only')
    for name,h in zip(('45301','45302','9602'),pinned):
        say('full request identity',k,name,'observed',[i for i,w in enumerate(v,1) if h in w.lower()],'expected exact full request and usage together to prove issuance')
    if k!='3436':
        for i,t in enumerate(v,1):
            if re.search(r'(?i)def |^class |sys\.argv|argparse|write_text|write_bytes|design|lock|b02|b01|planted|blank|ssh_log|follow\.|subprocess|^#',t) and not re.search(r'(?i)password|private|restricted|token|sealed|kept|secret',t):
                say('source',k,i,title(t))
    else:
        ck('receipt last',v[-1],'RESULT: PASS')
        ck('receipt for C3017',[w.split()[-1] for w in v if w.lower().startswith('draft sha256 after fill:')],[tab['C3017'][1]])
        for i,w in enumerate(v,1):
            if re.search('(?i)DESIGN_ORDER|FILL_LOCK|b02|b01|site241',w):
                say('receipt role titles',i,re.findall(r'[\w.-]+\.(?:sh|txt|ps1|part|py|md)\b',w))
ck('after',sha(src.read_bytes()),sys.argv[1])
