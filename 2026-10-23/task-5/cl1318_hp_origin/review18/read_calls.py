"""Static source inventory for the separate caller review. No candidate imports."""
import ast,difflib,json,hashlib,re
from pathlib import Path
d=Path(__file__).resolve().parent
p=d.parent
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise ValueError(k)
entry=d/'holder_call.py'
limits=p/'limits18.py'
phase=Path('cl1315_hp_origin/phase_handoff.py')
check('caller',sha(entry.read_bytes()),'a071a3736ae22aea94a78bfb9f8ca27746f2cb651910a7d37aa8a86a3e9cf32a')
check('limits',sha(limits.read_bytes()),'fe6b7653d22c888abcab107df12946a777c335fbfff85ebeaa35ef13d5f1862d')
check('phase',sha(phase.read_bytes()),'14fcb7efbe1b24baa66a1056cefb7715080e2d62a9a6a88ed864271e56e95bba')
def defs(file):
    return {f.name:f for f in ast.walk(ast.parse(file.read_bytes())) if isinstance(f,ast.FunctionDef)}
a,b,c=map(defs,[entry,limits,phase])
def bind(fn,s,target,subs):
    call,=[n for n in ast.walk(fn) if isinstance(n,ast.Call) and ast.unparse(n.func)==s]
    names=[n.arg for n in target.args.args]
    check(s,[ast.unparse(x) for x in call.args],[subs.get(x,x) for x in names])
bind(a['before_p'],'limits18.pre_p',b['pre_p'],{})
bind(b['pre_p'],'phase.prepare',c['prepare'],{'now_ns':'time.time_ns()'})
bind(a['after_p'],'phase.continue_once',c['continue_once'],{'now_ns':'time.time_ns','snapshot':'o.decode(original)'})
check('imports',[x.name for n in ast.walk(a['before_p']) if isinstance(n,ast.Import) for x in n.names],[])
with (d/'additions.diff').open('x',encoding='utf8',newline='\n') as f:
    for path,dest in [(limits,'limits18.py'),(entry,'review18/holder_call.py')]:
        f.writelines(difflib.unified_diff([],path.read_text(encoding='utf8').splitlines(True),fromfile='/dev/null',tofile='b/cl1318_hp_origin/'+dest))
print('additions.diff',sha((d/'additions.diff').read_bytes()))
print('Visible PC calls from 3877 through this static audit. Final report and hashing excluded.')
src=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-02-01a26fb4-fe0d-71a1-9379-297cee1e1da9.jsonl'
with src.open('rb') as stream:
    for line in stream:
        if b'"ordinal":' not in line or b'custom_tool_call' not in line:continue
        r=json.loads(line)
        if r.get('ordinal',0)<3877 or r.get('type')!='response_item' or r['payload'].get('type')!='custom_tool_call':continue
        q=r['payload'].get('input','')
        print('tool',r['ordinal'],sha(q.encode()),re.findall(r'(?i)(?<![\w./-])(rm|rmdir|del|move|mv|remove-item|move-item|kill|stop-process|ssh|scp|sudo|git reset|start-process|set-content)\b',q))
