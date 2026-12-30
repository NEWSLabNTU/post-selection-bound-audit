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

import ast,csv
a=rec/'invocations_A04_AM.json'
raw=bound(a,'69a76c1ac43151e0a385231056ad008ba209abed33ca69d0ffdd3012ea242f69')
trace=json.loads('\n'.join(raw))
out(trace['scope'])
out('Recorded user-space commands and scripts, excluding quoted source of the programs that were only read.')
calls=trace['calls']
bad=re.compile(r'(?i)(?:^|[\n\r\s|;])(?:rm|del|erase|mv|move|ren|rmdir|rd|curl|ssh|scp|sftp|ssh-keygen|sudo|git|nvidia-smi|kill|start-process|taskkill|stop-process|set-content|out-file|set-item|(?:move|remove|rename|clear|copy)-item|invoke-webrequest|invoke-expression)(?:\s|;|$)|(?:^|[\s])>{1,2}(?:\s|$)')
for i,c in enumerate(calls,1):
    if c['op']=='apply_patch Add File':
        out('added',i,c['path'],'observed new-file edit expected new-file edit')
    else:check('return '+str(i),c['rc'],0)
    out('shell',i,'observed lexical hits',bad.findall(c['cmd']),'expected no destructive or remote action')
def scan(p):
    t=ast.parse(p.read_text(encoding='utf-8-sig'))
    terms={'remove','unlink','rmtree','rmdir','rename','replace_file','truncate','chmod','utime','write_text','write_bytes','system','run','Popen','call','exec','popen','kill','send','connect','copyfile','rglob','walk','eval'}
    hits=[];opened=[]
    for x in ast.walk(t):
        if not isinstance(x,ast.Call):continue
        f=getattr(x.func,'attr',getattr(x.func,'id',''))
        if f in terms:hits.append((x.lineno,f))
        if f=='open':opened.append((x.lineno,ast.unparse(x)[:114]))
    out('AST',p.name,'observed operation hits',hits,'expected []','open calls',opened,'expected exclusive creation or input reading')
rows=trace['files']
def row(tag,role,p,h=None):rows.append([tag,role,str(p),h or ''])
for p in trace['program_names']:row('范围','背景 仅本层软件名',p)
for p in trace['names_only']:row('定址','背景 仅判定是否直接软件，不作为缺件结论',p)
for i,(name,h,o,g) in enumerate(trace['logs'],1):
    check('script '+Path(name).stem,sha((root/name).read_bytes()),h)
    check('retained '+Path(o).stem,sha((root/o).read_bytes()),g)
    scan(root/name)
    row('本机脚本','工具 '+str(i),name,h)
    row('本机原输出','前提 0' if i<=3 else '工具 '+str(i),o,g)
scan(src)
for p in [a,src,rec/'scan28d.txt',rec/'premises28d.tsv']:
    row('自扫','工具',p.relative_to(root).as_posix(),sha(p.read_bytes()) if p in (a,src) else '')
with (rec/'premises28d.tsv').open('x',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f,delimiter='\t')
    w.writerow(['代号','支撑段号或用途','文件（T5 相对或工具绝对路径）','已知 SHA-256'])
    w.writerows(rows)
out('premises',len(rows),'observed calls',len(calls),'expected all current recorded helper invocations')
out('coverage limit',trace['supplement'])
out('No shell or remote access was recorded outside the helpers in the visible 28D conversation up to this cut. No commands on server or SSH line ranges. Not a system audit.')
out('premises sha',sha((rec/'premises28d.tsv').read_bytes()))
end()
