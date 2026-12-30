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

# Only static definition/authorization locators from the accepted PC candidate.
# No request, no case, no import of project code, no validation rerun.
roles=[[3328,"cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_root_pc_1228/admission28.py","24e5523562707e714e17ab09f33a317a634ce36ed827894e0ce05b737ad62ae0"],[3327,"cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_root_pc_1228/front28.py","e27e167ddd843421d998cb9af0af08fa13330df17a91b499606db2aa519a929c"],[3321,"cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_root_pc_1228/office28.py","c60acf4c748a4835b95e4b062e8ce27beb94ba481d2987c9545b5df1c654c1f7"],[3322,"cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_root_pc_1228/peer28.py","64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d"],[3320,"cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_root_pc_1228/custody28.py","55ae2af573fa8d39379e0f16d5bbe347d0ef3ed57be7eea1a2972a40793b96e4"]]
for k,fn,h in roles:
    f=root/fn
    b=f.read_bytes()
    ck('PC interface '+f.name,sha(b),h)
    for i,ln in enumerate(b.decode('utf-8-sig').splitlines(),1):
        if re.search(r'(?i)^class |^\s*def |independent|reference|acknowledge|history|confirm|checkpoint|\.accept\(|\.review\(|\.advance\(|\.verify\(|\.proof\(|\.issue\(|\.sign\(|\.poll\(|next_batch|\.step\(|\.allow\(',ln) and not re.search(r'(?i)/mnt|private|sealed|restricted|^.{210}|[0-9a-f]{32}',ln):
            say(f.name,i,ln.strip())
    say('source only',k,'observed no invocation expected no invocation')
ck('after',sha(src.read_bytes()),sys.argv[1])
