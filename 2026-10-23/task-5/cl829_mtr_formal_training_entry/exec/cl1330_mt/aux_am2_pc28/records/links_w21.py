from pathlib import Path
import hashlib,json,re,sys,traceback
from datetime import datetime, timezone, timedelta
src=Path(__file__).resolve()
rec=src.parent
home=rec.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
desk=root/'cl_mainline_coord_resume_20261226/takeover'
mt=root/'cl829_mtr_formal_training_entry/exec/cl1330_mt'
frecord=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=frecord)
def say(*x):print(*x,file=frecord,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(k,got,want):
    say(k,'observed',got,'expected',want)
    if got!=want:raise SystemExit(2)
def source(path,h):
    ck(path.name+' present',path.is_file(),True)
    raw=path.read_bytes()
    ck(path.name+' sha',sha(raw),h)
    return raw.decode('utf-8-sig').splitlines()
ck('script',sha(src.read_bytes()),sys.argv[1])
say('PC',datetime.now(timezone(timedelta(hours=8))).isoformat())

order={"DISPATCH_AUX_ENGINEERING_WOMD_28A.md":"c09b653e3807dc70ae1e3cbdb84c9c90b8141bbf6fd7f82d559d819efde472e4","CLAIMS_DISPATCH_AUX_ENGINEERING_WOMD_28A.txt":"53e929b323500cb2eb1a9582db95bcf45ad298e3b788e2136b6c1caa579932ad"}
def bound():
    k=list(order)[0]
    v=source(desk/k,order[k])
    return {x[0]:(x[2][3:].replace(chr(92),'/'),x[3]) for x in [t.split(' | ') for t in v] if len(x)==4 and x[1]=='sha' and x[2].startswith('T5'+chr(92))}

def metadata(v):
    for n,t in enumerate(v,1):
        bits=t.split(' | ')
        if len(bits)<4 or not re.fullmatch('C[0-9]+',bits[0]) or not bits[2].startswith('T5'+chr(92)):continue
        fn=bits[2][3:].replace(chr(92),'/')
        if not fn.lower().endswith(('.py','.md','.sh','.ps1','.yaml','.toml')):continue
        if re.search(r'(?i)private|restricted|sealed|[/\\]records[/\\]|/raw/|protected|/data/|/log[s]?/|/outputs/|/label|/truth|testdata|^.*?/(?:stop|refuse|refusal|rejected|fail|hold_|draft|old_fail)|sample|secret|fixture',fn):continue
        yield n,bits[0],fn,bits[1],bits[3]

# Only previously unused program references, no operation or acceptance recheck.
for k,(name,pin) in {"C135":["cl1234_mtr08_r_diagnostics/REPORT_CL1234_MTR_R_r2.md","d3e43db96f736b009e79ad5e8bef508869e4515abcb96050930865f0a1c115b5"],"C149":["cl1189_ruling_mtr_womd_zero_top1_last_batch/RULING_CL1189_MTR_WOMD_ZERO_TOP1_LAST_BATCH_AND_R_COUNT_RULES.md","68d4af8dd0ffed2ffadc9a94dca66143d239de5dc1103d04ed2b0083bfe560e9"],"C152":["cl829_mtr_formal_training_entry/exec/cl1314_mt/REPORT_CL1314_r2.md","17fe0d62b2d3932faffa549fbeef5b818da4b2bdd6e6f44e9299fae96c131054"]}.items():
    lines=(root/name).read_text(encoding='utf-8-sig').splitlines()
    for n,link,fn,kind,key in metadata(lines):
        if fn.endswith('.md') and not re.search('(?i)noise|zero|batch|ruling|womd|mtr|order',fn):continue
        say('reference',k,n,link,fn,kind,key if kind=='sha' else '-')
for group in ['first_read_two_kept/code','first_read_final','first_read_parent','order139s07','order139s08','link08prod','run1_1226_pc']:
    names=[]
    for f in sorted((mt/group).glob('*.py')):
        if re.search('(?i)^(?:ledger|formal|downstream|source|release|compute|order|construct|collect|profile|action|runtime|adapter|setup|define|check_ledger|highest|production|projection|install|worker|config|common|compare|model|determin|key|metadata|read_mtr|input|prepare|evidence|check_arm|batch|action_map|fields)',f.name):
            names.append(f.name)
    say('program group',group,*names)
ck('after',sha(src.read_bytes()),sys.argv[1])
