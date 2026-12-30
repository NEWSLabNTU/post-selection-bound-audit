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

# Historical administrative cover only. No judgement or substitution of the old document.
pair=mt/'first_read_pre06'/'CLAIMS_DELIVERY_PRE06_RUN_MTR_WOMD_20261226.txt'
ck('ordinary confirmation cover at original path',pair.is_file() and pair.absolute()==pair.resolve() and pair.stat().st_nlink==1,True)
raw=pair.read_bytes();v=raw.decode('utf-8-sig').splitlines()
say('archived prior administrative cover',pair.name,'observed',sha(raw),'expected inventory only, never eligibility')
say('historical title count observed',len(v),'expected no conditions on previous status')
for needle in ['DESIGN_ORDER','FILL_LOCK','b02','b01','planted','blank','run.sh','originator','issuer','执行位置','脚本摘要','原口','签发','部署','令号','发出']+["b6e06b456a60048b7abf836c4c6aea3eed58a63ef5553f140ec3d2b58f500f79","3da66a097a78263f0bf1b46577a07a22889031acc66318c9d884dbec292f6318","3d995f880abe7baeb1935adbb6b535ce76bc46a6c7b6bf05718c880621882c79"]:
    ix=[i for i,t in enumerate(v,1) if needle.lower() in t.lower()]
    say('cover key',needle if len(needle)<40 else needle[:8], 'observed',ix,'expected direct evidence of issuance to use, no output opened')
for k,pair in {"3420":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/admin_source28.txt","5a417d03e31bc17cff85b9f7fba2bedf562cffabef14d24146b842a478856437"],"3424":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/context_dir28.txt","e4c9ac875922c160288b6d91562b21f665c0434e34a25324f44951f6047bf165"],"3426":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/authority_scope28.txt","317e792c31a5bc9c313aee79a51e3491756770c2016610b8cf511640b1d72cc3"],"3427":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_pc_1228/records/scope_front28.txt","866f417fbf46f7a04ed478e0709f5871d160fe5d3a195e6d107df4da1eebf57f"]}.items():
    f,h=pair
    b=(root/f).read_bytes()
    ck('earlier title source '+k,sha(b),h)
    for i,line in enumerate(b.decode('utf-8-sig').splitlines(),1):
        if not re.search(r'(?i)\bC(?:3017|332|324|2818)\b|1346|pre06',line):continue
        if re.search(r'(?i)private|sealed|\.npz|restricted|真值|标签',line):continue
        tags=re.findall(r'(?i)\bC(?:3017|332|324|2818)\b|\bCL1346\b|b02|[a-z0-9_]*pre06[a-z_0-9]*\.(?:md|py|txt)|原发出者|原保管岗|原发件人|原签发者|发件人|发出端|派发人|原执行人|统筹|签发人|发起人|授权人|原岗|签发号',line)
        if tags:say('earlier holder locator',k,i,tags[:6])
ck('after',sha(src.read_bytes()),sys.argv[1])
