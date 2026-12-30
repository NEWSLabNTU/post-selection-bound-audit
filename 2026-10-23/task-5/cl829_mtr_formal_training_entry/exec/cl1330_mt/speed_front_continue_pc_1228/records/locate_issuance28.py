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
def at(fn,h):
    b=fn.read_bytes()
    ck('PC '+fn.name,sha(b),h)
    return b.decode("utf-8-sig").splitlines()
def listing(f):
    ck(str(f.name)+' local level',f.is_dir() and not f.is_symlink() and not bool(getattr(f.lstat(),'st_file_attributes',0)&1024),True)
    names=sorted(x.name for x in f.iterdir())
    say('Directory names only observed',len(names),'expected inventory at',f.name,'one level, 0 contents')
    for name in names:
        if not re.search(r'(?i)sealed|private|restricted|truth|label|token|stdout|stderr|封|保密|受限|真值|标签|\.np[zy]$|\.bin$|\.pth$|\.tar|\.gz$',name):say('LIST',f.name,name)
for k in ['C2818','C3017','C3096','C3103','C3120','C3188','C3189','C3252','C3253']:
    say('SOURCE reference only',k,tab[k][0].name)
for f in [base/'records',base/'records/site']:listing(f)
# Unexecuted names_issuance28 draft included a program directory. 
# Restrict listing to named levels and the named pre06 source of admin covers.
# Identical ledger of earlier references and checks, no previously run query.
for f in [base]:
    ck('admin and program names only '+f.name,f.is_dir() and not f.is_symlink() and not bool(getattr(f.lstat(),'st_file_attributes',0)&1024),True)
    for name in sorted(x.name for x in f.iterdir()):
        if not re.search('(?i)sealed|private|restricted|truth|label|token|stdout|stderr|封|保密|受限|真值|标签|receipt.*data',name) and re.search(r'(?i)^(?:(?:ack|dispatch|issue|authorize|order|delivery|confirm|accept|deployment|sign|request|handoff|cover|claims).*?\.(?:md|txt)|.+?\.(?:py|ps1|sh|part))$',name):say('COVER OR SOURCE NAME',f.name,name)
for fn,h in [["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/premises_directory28.tsv","6f7fb2e3c6268fe2069f7ed98e872bbcb122ad8a5e5f780776b28a5ef1151cc1"],["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/premises_root28.tsv","3ad01833fc35bfd6f3e206e4f27863d539a07a5251b8c84c5a45259eeaed6c11"]]:
    rows=at(root/fn,h)
    for i,s in enumerate(rows,1):
        if re.search('(?i)DESIGN_ORDER_2|FILL_LOCK_20261225|DELIVERY_PRE06_RUN|HANDOVER_TO_CODEX_COORDINATOR|pre06.*(?:b02|/issue|pack53|dispatch|fill_design|order)',s):say('PREVIOUS ADMIN INDEX',Path(fn).name,i,Path(s.split('\t')[-1]).name)
for fn,h in [["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/scan_continue28.txt","5f770248e5ee80356f328fb8f2a398ed421df83cca94c221ffdfcf3f672b635d"],["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/scan_directory28.txt","2ad36012d6d9529c7c08ada04a26eab32dccb8863a128b9293e5365ae8b0f817"]]:
    rows=at(root/fn,h)
    for i,s in enumerate(rows,1):
        if re.search(r'^raw premises\w*\.tsv ',s):say('EARLIER MANIFEST DIGEST',s)
ck('after',sha(src.read_bytes()),sys.argv[1])
