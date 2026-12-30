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
def lines(pair):
    f,h=pair;b=(root/f).read_bytes()
    ck('previous inventory '+Path(f).name,sha(b),h)
    return b.decode('utf-8-sig').splitlines()
want=r'(?i)DESIGN_ORDER|FILL_LOCK|b02[._]|ed_b01|make_delivery|CLAIMS_DELIVERY_PRE06|(?<![a-z])site241|\.part\b|fill_design|设计令|发出端|发件端'
lst=[["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/premises28.tsv","6b1085525f17e51592ef2f7d4fa0a7a29edc8fd26101367a3e6430067898c5c7"],["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/premises_directory28.tsv","6f7fb2e3c6268fe2069f7ed98e872bbcb122ad8a5e5f780776b28a5ef1151cc1"],["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/premises_root28.tsv","3ad01833fc35bfd6f3e206e4f27863d539a07a5251b8c84c5a45259eeaed6c11"]]
for pair in lst:
    for i,row in enumerate(lines(pair),1):
        if re.search(want,row):
            say('PREMISE',Path(pair[0]).name,i,Path(row.split('\t')[-1]).name)
for j,pair in {"3420":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/admin_source28.txt","5a417d03e31bc17cff85b9f7fba2bedf562cffabef14d24146b842a478856437"],"3421":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/source_chain28.txt","39c6c60ad867f841d87b165d286ef64ce6811eec727c948cbfdebc9b8ca1985f"],"3422":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/setting_directory28.txt","39dc963cb3133ae94babe164c4978dcd70c398258f4f0a709005c95db56424dc"],"3423":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/launch_source28.txt","ca5072164c146766c7b9a32935266aa72720f2d9e6cede3cc453c8953c694118"],"3424":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/context_dir28.txt","e4c9ac875922c160288b6d91562b21f665c0434e34a25324f44951f6047bf165"],"3425":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/independent_dir28.txt","59a3e3c12d5fae1be719827cbeea01da0f2845a4cdd5fbfb49fe6768288d768c"],"3426":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/authority_scope28.txt","317e792c31a5bc9c313aee79a51e3491756770c2016610b8cf511640b1d72cc3"],"3427":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/scope_front28.txt","866f417fbf46f7a04ed478e0709f5871d160fe5d3a195e6d107df4da1eebf57f"]}.items():
    rows=lines(pair)
    for i,row in enumerate(rows,1):
        if not re.search(want,row):continue
        vals=[w for w in re.findall(r'(?i)[a-z0-9_]+(?:\.py|\.sh|\.part|\.ps1|\.txt|\.md)\b',row) if len(w)<75]
        say('REFERENCE',j,i,vals)
        if re.search(r'(?i)DESIGN_ORDER|FILL_LOCK',row):
            say('PURPOSE',j,i,re.sub(r'(?:\b[0-9a-fA-F]{24,}\b|[A-Za-z]?:?[/\\][^ \n]+)','[hidden]',row)[:360])
    say('INDEX',j,'observed',sum(bool(re.search('(?i)DESIGN_ORDER|FILL_LOCK',row)) for row in rows),'expected inventory only, no source read if unconfirmed')
for k in ['C2818','C3017','C3252','C3253']:
    say('DISPATCH_REFERENCE',k,tab[k][0].relative_to(root).as_posix(),tab[k][1])
ck('after',sha(src.read_bytes()),sys.argv[1])
