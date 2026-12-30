from pathlib import Path
import sys,hashlib,re,json,traceback
from datetime import datetime,timezone,timedelta
src=Path(__file__).resolve()
rec=src.parent
base=rec.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
desk=root/'cl_mainline_coord_resume_20261226/takeover'
mt=root/'cl829_mtr_formal_training_entry/exec/cl1330_mt'
record=(rec/(src.stem+'.txt')).open('x',encoding='utf-8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=record)
def out(*x):print(*x,file=record,flush=True)
def sha(data):return hashlib.sha256(data).hexdigest()
def check(key,observed,expected):
    out(key,'observed',observed,'expected',expected)
    if observed!=expected:raise SystemExit(2)
def bound(f,h):
    check(f.name+' present',f.is_file(),True)
    data=f.read_bytes()
    check(f.name+' digest',sha(data),h)
    return data.decode('utf-8-sig').splitlines()
def receipt(f,h,docsha):
    v=bound(f,h)
    check(f.name+' last',v[-1] if v else None,'RESULT: PASS')
    selected=[line for line in v if re.search(r'(?<![a-f0-9])'+docsha+r'(?![a-f0-9])',line,re.I)]
    check(f.name+' binds dispatch',bool(selected),True)
    for line in selected:out('receipt field',re.sub(r'(?:[A-Z]:[\\/]|/home/|/mnt/)\S+','[path]',line,re.I)[:200])
def end():check('script after',sha(src.read_bytes()),sys.argv[1])
check('script before',sha(src.read_bytes()),sys.argv[1])
out('PC Taipei',datetime.now(timezone(timedelta(hours=8))).isoformat())
pins={"DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md":"d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c","CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt":"5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3"}
doc=next(iter(pins))
def refs():
    r={}
    for row in bound(desk/doc,pins[doc]):
        m=row.split(' | ')
        if len(m)==4 and m[1]=='sha' and m[2].startswith('T5'+chr(92)):
            r[m[0]]=(root/m[2][3:].replace(chr(92),'/'), m[3])
    return r
ref=refs()

def public_text(tag,name,h):
    file=root/name
    check('source '+tag+' present',file.is_file(),True)
    raw=file.read_bytes()
    if h:check('source '+tag+' hash',sha(raw),h)
    else:out('source',tag,'observed',sha(raw),'expected catalogue only')
    return raw.decode('utf-8-sig').splitlines()
def print_line(tag,i,line):
    if not line.strip() or len(line)>380 or re.search(r'(?i)T5\\|[a-z]:[\\/]|/mnt/|/root/|/home/|/var/|/dev/|/tmp/|/data/|[a-z0-9_-]+@[a-z0-9.-]+|^\s*ssh\b',line):return
    out(tag,i,re.sub(r'(?i)[a-f0-9]{14,}|\d{6,}|(?:\d{1,3}\.){3}\d{1,3}', '[id]',line).rstrip())
paths={"core":["C:/Users/12254/.codex/skills/research-core/SKILL.md",None],"analysis":["C:/Users/12254/.codex/skills/research-analysis/SKILL.md",None],"env":["cl635_skills_release_active/ENVIRONMENT.md",None],"gread":["cl958_reviewer_tools_v6/r3/README_v6.md","71b8b0878a4a115a1ce4c154fb06b509adb45f06811c5de56345ac809829d2d9"],"gall":["cl958_reviewer_tools_v6/r3/gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],"gcomm":["cl958_reviewer_tools_v6/r3/commit_gate.py","784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"],"grule":["cl958_reviewer_tools_v6/r3/review_rules.py","1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"],"gsup":["cl836_reviewer_superseded_check/superseded_check.py",None],"gdig":["cl834_reviewer_dispatch_conflict_check/handover_digest.py",None],"AM2":["cl829_mtr_formal_training_entry/exec/cl1330_mt/aux_am2_pc28/W21_AM2_28.tsv","6bb2db7516a43b1a1e91f4c17e7c6840093fcdb9d57279a0959c0807503a21d7"],"L":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/ledger41.py","94bdfa52393123cb3730429c1db79975fe2de49d24c7aecf758e79dd6db6eb24"],"D":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/downstream.py","a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca"],"R":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/release41.py","a96a48572ff818ffbcdb1c61b65ebc0faa6ba147412514777fa5982dd9a09787"],"U":["cl829_mtr_formal_training_entry/exec/cl1330_mt/response_table/read_mtr.py","4ceffb614b5dcb674d94b16dd12aee0e33c52c633a09709151e12380690af7a1"]}

for k,h in (('C173','1faa591273408be8edea34f5d06c1b822bf857abbd240630c1446e178c047bba'),
            ('C174','511d4a1248c53c7bccba2e2f62b7d679d864163fa5be6b87f6c902bb6eb60f5c'),
            ('C213','c09b653e3807dc70ae1e3cbdb84c9c90b8141bbf6fd7f82d559d819efde472e4'),
            ('C206','82d3b341651bd99f79b2cf70427a7e7f050b2fb493aa9d1c87e589addaab3792')):
    check('prior credited reference '+k,ref[k][1],h)
for tag in ('C27','C1800'):
    text=bound(*ref[tag])
    if tag=='C27':
        for i,t in enumerate(text,1):
            if 'research-core' in t or 'research-analysis' in t:out('release',i,t[:255])
for k,(p,h) in paths.items():
    lines=public_text(k,p,h)
    if k not in ('L','R','U','D','AM2'):continue
    for i,t in enumerate(lines,1):
        if k=='AM2' and t[:2] not in ('02','03','09'):continue
        if k=='L' and not (i<=116 or 140<=i<=207 or 249<=i<=264):continue
        if k=='D' and not 20<=i<=41:continue
        if k=='U' and i>54:continue
        if k=='R' and not re.search(r'^def |^class |roots?|permission|condition|allow|source|stage|input|grant|owner|access|close|real|purpose|his[t]|gate',t):continue
        print_line(k,i,t)
end()
