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


import ast,csv
calls=rec/'calls_w21.json'
ck('transcript',sha(calls.read_bytes()),'90fcf6a39b302d3ad371aacf645264f82dbb33292a9d386f3ae6596fae6bc0ff')
j=json.loads(calls.read_text(encoding='utf-8-sig'))
say(j['source'])
say('scope AM2 scripts and local shell actions only. Source strings in the named software excerpts are never issued commands.')
base=j['inputs']
def log(k,p,role="工具 本机"):
    x=Path(p)
    base.append([k,role,x.relative_to(root).as_posix() if x.is_absolute() else x.as_posix()])
def check_pin(p,h):
    obs=sha((root/p).read_bytes())
    ck('retained '+Path(p).name,obs,h)
det=re.compile(r'(?i)(?<![\w.-])(?:rm|mv|del|erase|rmdir|move|remove-item|move-item|clear-content|set-content|out-file|copy-item|start-process|ssh|scp|sftp|sudo|taskkill|kill|stop-process|push|curl|invoke-webrequest|invoke-expression|format-volume|git\s+(?:reset|clean|checkout))\b|(?:^|\s)>{1,2}\s')
for ix,action in enumerate(j['helpers']+j['calls']+j['more'],1):
    hits=det.findall(action)
    say('shell-visible',ix,'observed',hits,'expected no destructive or live command, inspect literal matches')
bad={'remove','rmdir','rmtree','move','rename','unlink','truncate','chmod','copy','copyfile','system','popen','Popen','run','spawn','connect','kill','send','request','write_text','write_bytes','exec','eval'}
def scan(path):
    data=path.read_text(encoding='utf-8-sig')
    tree=ast.parse(data)
    flags=[];opens=[];imports=[]
    for call in ast.walk(tree):
        if isinstance(call,(ast.Import,ast.ImportFrom)):imports.append(ast.unparse(call))
        if not isinstance(call,ast.Call):continue
        name=getattr(call.func,'attr',getattr(call.func,'id',''))
        if name in bad:flags.append((call.lineno,name))
        if name=='open':opens.append((call.lineno,ast.unparse(call)[:115]))
    say('python',path.name,'observed potential mutations or sends',flags,'expected []','open observed',opens,'expected create-exclusive local log(s) or read','imports',imports)
for p,h,o,g in j['logs']:
    check_pin(p,h);check_pin(o,g)
    log('脚本',p);log('原文',o,'前提 00' if 'step0' in o else '工具 本机原始输出')
    scan(root/p)
for p,h in j['misc']:
    check_pin(p,h);log('表' if p.endswith('.tsv') else '回显取证',p,'工具 表件' if p.endswith('.tsv') else '工具 显示故障与修正')
tab=home/'W21_AM2_28.tsv'
rows=list(csv.reader(tab.read_text(encoding='utf-8-sig').splitlines(),delimiter='\t'))
say('table layout observed',len(rows)-1,sorted({len(r) for r in rows}),[r[0] for r in rows[1:]],'expected 15 rows, 7 columns, 01..15 as drafted. No experiment or acceptance.')
for p in (calls,src,rec/'scan_w21.txt',rec/'premises_w21.tsv'):log('本次扫描',p)
scan(src)
with (rec/'premises_w21.tsv').open('x',encoding='utf-8-sig',newline='') as f:
    writer=csv.writer(f,delimiter='\t')
    writer.writerow(['代号','前提及表行或用途','文件名或范围（默认 T5 相对）'])
    writer.writerows(base)
say('premises observed',len(base),'expected all rows named in local invocation list plus scan files')
say('uncovered: rendered V8-only displays, exact console filtering and argument wrapping, tool runtime internals, post-scan note. Manual supplement in receipt. No session archive, server or SSH record inspected.')
ck('after',sha(src.read_bytes()),sys.argv[1])
