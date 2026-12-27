"""PC audit of one retained administrative receipt. Never invoke live probe or P."""
import ast,hashlib,json,re
from pathlib import Path
here=Path(__file__).resolve().parent
def sha(data):return hashlib.sha256(data).hexdigest()
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise ValueError(k)
d=Path('cl_mainline_next_after1316_20261217')
f=d/'NEXT_KEYAN10_AFTER_CL1316_r2.md'
c=d/('CLAIMS_'+f.stem+'.txt')
eq('dispatch',sha(f.read_bytes()),'6d381a6729ec5acb3b76f911656cdd6953e10417c44f3d099bd522a47a89b37f')
eq('receipt',sha(c.read_bytes()),'a625232e45e499ed1e52c1af86c2ea346af908fe97a7c9a408598cfc8b859801')
lines=c.read_text(encoding='utf-8-sig').splitlines()
eq('gate',(lines[1].split()[-1],lines[-1]),(sha(f.read_bytes()),'RESULT: PASS'))
root=Path('cl131_post_seed2_tools/phase_b/ssh_log/9663_10.4.42.241')
m=json.loads((root/'meta.json').read_bytes())
eq('actual exit',(m['n'],m['host'],m['rc']),(9663,'10.4.42.241',0))
print('wrapper time',m['start'],m['end'])
rq=(root/'request.txt').read_text(encoding='utf8').encode()
eq('command',sha(rq),m['request_sha256'])
eq('sent bytes',sha((here/'admin18.sh').read_bytes()),sha(rq))
for k in ('stdout','stderr'):
    eq(k,sha((root/(k+'.txt')).read_bytes()),m[k+'_sha256'])
b=(root/'stdout.txt').read_bytes()
eq('observation',sha(b),'2fad20b8ffc6b9dfb855b063203a195139df4d4b8633a6116850a572bface565')
a=b.decode('ascii').splitlines()
eq('wrapper stdout',(here/'records/admin18.txt').read_text(encoding='utf-8-sig').splitlines()[:len(a)],a)
v=ast.parse(Path('cl1313_hp_origin/operator_inputs.py').read_bytes())
def literal(tree,s):
    return ast.literal_eval(next(n.value for n in tree.body if isinstance(n,ast.Assign) and n.targets[0].id==s))
eq('identity',a[2:4],['newslab-server-241','1000090'])
eq('gpu',a[0].split(', ')[:2],['0',literal(v,'GPU')])
eq('runtime',{Path(t.split()[1]).name:t.split()[0] for t in a[9:12]},literal(v,'BINARY'))
print('time',a[1],a[-1],'compute rows',a[5:a.index('END_COMPUTE')])
gpu=int(a[0].split(', ')[3])*1048576
r=json.loads(a[8])
ram=r['ram']['MemAvailable']
eq('no swap counted',r['ram']['SwapFree'],0)
print('fs',r['filesystems'],'limits',r['rlimits'],'ancestors',r['levels'],'namespace',r['ns'])
print('observer FD room',r['rlimits']['NOFILE'][0]-r['fd_used'])
for mp,row in r['filesystems'].items():
    print(mp,'physical minus 2 GiB',row['avail']-2**31,'quota binding unresolved')
source=(here/'limits18.py').read_bytes()
eq('candidate',sha(source),'fe6b7653d22c888abcab107df12946a777c335fbfff85ebeaa35ef13d5f1862d')
tree=ast.parse(source)
compile(tree,'limits18.py','exec')
defs={n.name:n for n in tree.body if isinstance(n,ast.FunctionDef)}
params=lambda n:[a.arg for a in n.args.args]
base=ast.parse(Path('cl1315_hp_origin/phase_handoff.py').read_bytes())
old=next(n for n in base.body if isinstance(n,ast.FunctionDef) and n.name=='prepare')
call,=[n for n in ast.walk(defs['pre_p']) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr=='prepare']
eq('actual call positions',[a.id if isinstance(a,ast.Name) else 'now_ns' for a in call.args],params(old))
eq('clock expression',ast.unparse(call.args[-2]),'time.time_ns()')
scope={}
exec(compile(ast.Module(body=[defs[k] for k in ('need','planning','fd_room')],type_ignores=[]),'arithmetic','exec'),scope)
eq('one FD below floor',scope['fd_room'](1024,list(range(1008)))>=17,False)
eq('at floor',scope['fd_room'](1024,list(range(1007)))>=17,True)
remaining=scope['planning']
eq('strict overlap',remaining(ram,7144328420,42229316,0),39079487812)
eq('at limit',remaining(ram,7144328420,42229316,39079487812),0)
eq('one byte too much',remaining(ram,7144328420,42229316,39079487813),-1)
for wf,extra in [(0,0),(7144328420,0),(7144328420,18654918),(7144328420,42229316),(7144328420,42229316+213864216+937280000)]:
    print('ram',ram,'additional WF',wf,'other scenario',extra,'remaining',remaining(ram,wf,0,extra))
print('GPU observed free',gpu,'strict unpriced after model and feed/output',gpu-6026776-9305088-1,
      'one dense score scenario',gpu-6026776-9305088-754974720-1)
print('max one seed received',4817*12000,'three',3*4817*12000,'three array views',3*4817*25,
      'exact receiver logical three buffers',3*12000,'three CPU exact logical buffers',3*32*4818)
print('observer raw cap, after guest exit',(15+7+16)*2**20)
print('HOLD. No execution of live interface. Scan own visible tools from 3677 to audit invocation.')
p=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-02-01a26fb4-fe0d-71a1-9379-297cee1e1da9.jsonl'
with p.open('rb') as stream:
    for line in stream:
        if b'"ordinal":' not in line or b'custom_tool_call' not in line:continue
        z=json.loads(line)
        if z.get('ordinal',0)<3677 or z.get('type')!='response_item' or z['payload'].get('type')!='custom_tool_call':continue
        q=z['payload'].get('input','')
        print('tool',z['ordinal'],sha(q.encode()),re.findall(r'(?i)(?<![\w./-])(rm|rmdir|del|move|mv|remove-item|move-item|kill|stop-process|ssh|scp|sudo|git reset|start-process|set-content)\b',q))
