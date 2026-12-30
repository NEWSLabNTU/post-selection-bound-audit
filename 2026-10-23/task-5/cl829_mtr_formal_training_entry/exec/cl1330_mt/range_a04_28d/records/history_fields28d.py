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
files={"N":"native.py","F":"features.py","G":"features_v1.py","I":"independent.py","C":"cl247_core.py","M":"main.py"}
lib=mt/'first_read_two_kept/code/fit29'
terms=r'(?i)\b(?:speed|yaw|vx|vy|vel|heading|accelerat\w*|s0_obj_trajs\w*|cand_obj_trajs\w*|trajs\w*|cv_pred|menu|current_distance|superset_index|current_valid|history_valid_frames|dist\w*|eligible|eligible_windows|history_columns|rank|native|world|w_center_objects_world|replace\w*|L_mtr|can_swap|swappable|gate|slot_ids|cand_ids|gate_cv|angle|mask|seen|dt|theta|rotate\w*)\b|[: ,](?:31|32|33|34|35|36|37|38|39|20|21)\b|metres?|m/s|radian|seconds?|angular|\.1\b|\b10\s*hz|_speed|_valid|_gate|_swap|^def '
for key,name in files.items():
    lines=public_text(key,lib/name,None)
    for i,t in enumerate(lines,1):
        if len(t)>310:continue
        if re.search(terms,t):
            if key in ('C','M') and not re.search(r'cv_pred|speed|history|metres|m/s|radian|angle|velocity|^def .*gate|^def .*swap|swapp|eligible|replaceable|current_distance|\.menu\(',t,re.I):continue
            print_line(key,i,t)
end()
