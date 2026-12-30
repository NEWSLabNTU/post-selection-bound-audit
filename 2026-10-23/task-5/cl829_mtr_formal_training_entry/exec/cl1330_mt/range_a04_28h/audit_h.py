"""Local Codex 28H visible call transcript and source scan. No session archive."""
from pathlib import Path
from hashlib import sha256
import json,sys,re,ast
from datetime import datetime
here=Path(__file__).resolve().parent
T=here.parents[3]
rec=here/'records'
def sha(p):return sha256(p.read_bytes()).hexdigest()
def check(k,a,b):
    print(k,'observed=',a,'expected=',b,flush=True)
    if a!=b:raise SystemExit(1)

print('PC 28H',datetime.now().astimezone().isoformat())
me=Path(__file__)
manifest=rec/'visible_h.json'
check('self before',sha(me),sys.argv[1])
check('record before',sha(manifest),sys.argv[2])
v=json.loads(manifest.read_text('utf-8'))
print(v['basis'])
paths={int(k):p for k,p in v['files'].items()}
commands=[]
danger=re.compile(r'(?i)(?<![\w-])(?:remove-item|move-item|del|erase|rmdir|rm|mv|clear-content|set-content|scp|ssh|rsync|stop-process|taskkill|kill|git\s+push|git\s+clean|git\s+reset|un[li]+nk|rename-item|sudo)\b|(?<![=>])>(?![=>])')
used={}
for i,(cmd,ids) in enumerate(v['log'],1):
    print(i,cmd,'refs',ids)
    if danger.search(cmd):commands.append([i,cmd])
    for n in ids:used.setdefault(n,[]).append(i)
print('file creation: new directory, Add File, Tee-Object to separate paths, adjacent document receipt. No replacement invoked.')
check('visible shell destructive or remote matches',commands,[])
bad=[];calls=[]
for n in (30,32,34,39,40,41,42):
    path=T/paths[n]
    body=path.read_text('utf-8-sig')
    print('local code',path.name,sha(path))
    for node in ast.walk(ast.parse(body)):
        if not isinstance(node,ast.Call):continue
        name=ast.unparse(node.func)
        tail=name.split('.')[-1]
        if tail in {'unlink','remove','rmtree','removedirs','rmdir','rename','move','truncate','write_text','write_bytes','kill','system','exec','eval','send','sendall'}:bad.append((n,node.lineno,name))
        if tail in {'replace','open','glob','rglob','walk','run','Popen','write'}:calls.append((n,node.lineno,name))
print('operations for manual classification',calls)
print('example replace is dataclasses.replace. sources_h Path.glob is nonrecursive in named paths. receipt_h runs the bound local gate, writes raw gate bytes to stdout.')
check('destructive calls',bad,[])
refs={
0:[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,30,31,56,57],
1:[1,16,17,18,19,25,26,27,28,32,33,34,35,36],
2:[1,13,16,17,18,19,26,27,28,32,33,34,35,37],
3:[1,3,5,7,9,11,13,18,22,23,24,33,38,39,40,41,43],
4:[1,20,38,39,40,41,42,43,44,45,51,52,53,54,55]}
check('file coverage',sorted(used),sorted(paths))
with (rec/'premises_h.tsv').open('x',encoding='utf-8') as stream:
    print('序号','角色','交班节号','调用','路径（相对 T5 或绝对）',sep='\t',file=stream)
    for n,path in sorted(paths.items()):
        statements=','.join(str(k) for k,ids in refs.items() if n in ids)
        role='前提' if statements else ('背景' if n==50 else '工具')
        print(n,role,statements or '-',','.join(map(str,used[n])),path,sep='\t',file=stream)
print('rows',len(paths),'no server commands or site log ranges. Not covered: runtime, tool internals outside local sources, transcript after cut.')
check('record after',sha(manifest),sys.argv[2])
check('self after',sha(me),sys.argv[1])
