"""Second interval only, including the syntax-only edit failure and the first local verification."""
from pathlib import Path
from hashlib import sha256
from difflib import unified_diff
import json,re,sys,ast
from datetime import datetime
me=Path(__file__).resolve()
base=me.parent
rec=base/'records'
root=base.parents[3]
log=rec/'continuation_h.json'
def dg(f):return sha256(f.read_bytes()).hexdigest()
def eq(what,a,b):
    print(what,'observed=',a,'expected=',b,flush=True)
    if a!=b: raise SystemExit(1)
print('PC',datetime.now().astimezone().isoformat())
eq('self before',dg(me),sys.argv[1])
eq('source before',dg(log),sys.argv[2])
v=json.loads(log.read_text('utf-8'))
print(v['basis'])
paths={int(n):root/p for n,p in v['files'].items()}
paths.update({46:rec/'visible_h.json',47:base/'audit_h.py',48:rec/'audit_h.txt',49:rec/'premises_h.tsv'})
uses={}
risky=re.compile(r'(?i)(?<![\w-])(?:remove-item|move-item|del|erase|rmdir|rm|mv|clear-content|set-content|scp|ssh|rsync|stop-process|taskkill|kill|git\s+push|git\s+clean|git\s+reset|unlink|rename-item|sudo)\b|(?<![-=>])>(?![=>])')
hits=[]
for n,(cmd,refs) in enumerate(v['log'],28):
    print(n,cmd,refs)
    if risky.search(cmd):hits.append(n)
    for k in refs:uses.setdefault(k,[]).append(n)
eq('visible command matches',hits,[])
eq('coverage',sorted(uses),sorted(paths))
ops=[];danger=[]
for n in (47,63,66,68,69,72,77,82):
    f=paths[n]
    for node in ast.walk(ast.parse(f.read_text('utf-8-sig'))):
        if not isinstance(node,ast.Call):continue
        name=ast.unparse(node.func)
        tail=name.split('.')[-1]
        if tail in {'unlink','remove','rmtree','removedirs','rmdir','rename','move','truncate','write_text','write_bytes','kill','system','exec','eval','send','sendall'}:danger.append((n,node.lineno,name))
        if tail in {'replace','open','glob','rglob','walk','run','Popen','write'}:ops.append((n,node.lineno,name[:40]))
print('manual classifications',ops)
eq('destructive calls',danger,[])
for n in (70,75):
    body=paths[n].read_text('utf-8')
    eq('V8 source '+str(n)+' shell or destructive names',
       re.findall(r'(?i)\b(?:rm|rmdir|del|ssh|sudo|scp|unlink|remove-item|move-item|set-content|kill|taskkill)\b',body),[])
a=paths[70].read_bytes()
b=paths[75].read_bytes()
eq('V8 correction byte delta',len(b)-len(a),1)
eq('V8 exact recovered',sha256(b.replace(b'[46][1]]]),null,2)',b'[46][1]]),null,2)')).hexdigest(),dg(paths[70]))
eq('route executions',sum(' first (sha)' in cmd for cmd,ids in v['log']),1)
result=paths[84].read_text('utf-8-sig').splitlines()
for i,s in enumerate(result,1):
    if 'BASE and TIME' in s or s.startswith('E') or 'checks 64' in s or s.startswith('exit observed='):
        print('verification line',i,s)
roles={0:[1,2,20,61,62,63,64],1:[],2:[],3:[1,3,5,7,9,11,13,18,22,38,39,40,68,80,81,82,83,84],
       4:[41,42,43,44,45,46,51,52,53,54,61,62,64,65,66,67,68,69,77,78,79,80,81,83],
       5:[70,71,72,73,74,75,76,77],6:[47,48,49]}
with (rec/'scan_fix_h'/'continuation_roles.tsv').open('x',encoding='utf-8') as out:
    print('编号','角色','节号','可见调用','相对文件','SHA256',sep='\t',file=out)
    for i,f in paths.items():
        sections=','.join(str(k) for k,ids in roles.items() if i in ids)
        role='前提' if sections else ('背景' if i in (15,85) else '工具')
        h=dg(f)
        print(i,role,sections or '-',','.join(map(str,uses[i])),f.relative_to(root),h,sep='\t',file=out)
        if 61<=i<=85:print('IDENTITY',i,f.name,h)
print('rows',len(paths),'no remote log or server time. No recursive search. Only listed PC calls through first check. No runtime or hidden calls.')
eq('source after',dg(log),sys.argv[2])
eq('self after',dg(me),sys.argv[1])
