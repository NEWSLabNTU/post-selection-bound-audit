"""Static split delta after 241-specific owner receipt. No host code imports.
Coordinator dirfd remains in parent. Operator socket already in live_room
baseline. Restore original 10 outer increment. Other floors unchanged."""
from pathlib import Path
import hashlib,ast,io,zipfile,difflib,json,re
D=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise ValueError(k)
def get(n,h):
    b=Path(n).read_bytes()
    eq(n,sha(b),h)
    return b
def parse(s):
    tree=ast.parse(s,feature_version=(3,10))
    compile(tree,'source','exec')
    return tree
def write(n,s):
    b=s.encode()
    with (D/n).open('xb') as f:f.write(b)
    print(n,len(b),sha(b))
get('cl1324_keyan10/OWNER_HP24.txt','aaa216b6e4dc8b6c129a557554d48b14fc43b9cf1c7a064c81ac0c8992d6a11d')
reg=get('cl1324_keyan10/hp/registry24.py','df5c192dcf2245d825db156cb6d81e2fa876136305741aaa6f6c22b5943e439a').decode('utf-8-sig')
old=get(D/'prepare24.py','b1db43eeea18c141872bde6767dac46a4a068ce379c3ecd9936e73fff009315b').decode()
source=get(D/'split24.py','c37edea1a79c7a92766f63961beee75d7a248f5ac1f324a6320412ecf1346ff6').decode()
host=get(D/'host24_r2.py','3b09f811103fd1231a99b3ddd2e9178075c727eff16beaaa37e50b6cd7a0c1d3').decode()
blob=get(D/'bound24_r2.zip','a69755258250571ad2c844eee452f323c5941d00f5e6db20eb5e6d85cc077c28')
with zipfile.ZipFile(io.BytesIO(blob)) as z:
    pins={n:sha(z.read(n)) for n in z.namelist()}
    desk=z.read('cl1312_keyan10/hp/desktop.py').decode('utf-8-sig')
    activation=z.read('cl1311_hp_origin/activation.py').decode('utf-8-sig')
    limits=z.read('cl1319_hp_origin/fd_candidate/limits18.py').decode('utf-8-sig')
    hook=z.read('cl1324_hp_combo/observer_hook.py').decode('utf-8-sig')
new=old.replace('host24_r2.execute','split24.execute').replace('fd_peak includes the registry dirfd.', 'Operator socket already charged in the live FD baseline.').replace("fd_peak['outer'] >= 11","fd_peak['outer'] >= 10")
eq('split floor',"fd_peak['outer'] >= 10" in new and "('outer',10)" in limits,True)
parse(new)
t=parse(source)
def fn(tree,name):
    x,=(x for x in ast.walk(tree) if isinstance(x,ast.FunctionDef) and x.name==name)
    return x
eq('entry',[x.arg for x in fn(t,'execute').args.args],['host','registry','record','assessment','bundle'])
for node in ast.walk(t):
    if not isinstance(node,ast.Call) or not isinstance(node.func,ast.Attribute):continue
    owner=ast.unparse(node.func.value)
    f=node.func.attr
    if owner=='b' and f=='loaded':
        path,v=map(ast.literal_eval,node.args)
        eq(path,v,pins[path])
    if owner in ('reg','desk','activation','hook','holder'):
        target={'reg':reg,'desk':desk,'activation':activation,'hook':hook,'holder':host}[owner]
        count=len(fn(parse(target),f).args.args)-int(owner in ('reg','desk','holder'))
        eq(owner+'.'+f,len(node.args),count)
def order(name,keys):
    text=ast.get_source_segment(source,fn(t,name))
    last=-1
    for k in keys:
        i=text.find(k,last+1)
        eq(name+' '+k,i>last,True)
        last=i
order('operator',['host.preflight(','.before_p(', "send(stream,'ready'", "receive(stream,'P'",'activation.pc_prefix(','holder.activated(', "send(stream,'A'", "receive(stream,'PA'", 'activation.pc_continue(','after_p(initial','holder.attest('])
order('coordinator',['desktop.Desk(','ready_for_original(', "receive(stream,'ready'",'reg.commit_prefix(', 'desk.prefix(', "send(stream,'P'", "receive(stream,'A'",'reg.commit_continuation(', "send(stream,'PA'", "receive(stream,'CL253'",'reg.capture_combo(', "receive(stream,'pair'",'reg.holder_pair(', 'os.waitpid(', 'reg.receipts(', 'desk.close(', 'reg.finish('])
eq('no credential method in holder',any(isinstance(a,ast.Name) and a.id in ('registry','reg') for a in ast.walk(fn(t,'operator'))),False)
eq('fork count',source.count('os.fork('),1)
eq('no listener',any(k in source for k in ('.listen(','.connect(','sendmsg(','recvmsg(','pickle.')),False)
for tag in ('ready','P','A','PA','CL253','captured','pair','attested'):
    for op in ('send','receive'):
        eq(op+' '+tag,sum(isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id==op and ast.literal_eval(n.args[1])==tag for n in ast.walk(t)),1)
write('prepare24_split.py',new)
diff=''
for n,x,y in [('prepare24_split.py','',new),('split24.py','',source)]:
    diff+=''.join(difflib.unified_diff(x.splitlines(True),y.splitlines(True),'a/'+n,'b/'+n))
write('split24.patch',diff)
print('Static only. Coordinator fresh expects an existing private empty pair1303 in this draft. No site claim.')
print('Codex visible tool-input lexical scan after ordinal 5705 through this invocation only. No server commands. Later hashes and final reply excluded.')
src=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-02-01a26fb4-fe0d-71a1-9379-297cee1e1da9.jsonl'
with src.open('rb') as f:
    for line in f:
        if b'"ordinal":' not in line:continue
        row=json.loads(line)
        i=row.get('ordinal',0)
        if i<=5705 or row.get('type')!='response_item':continue
        item=row['payload']
        if item.get('type')!='custom_tool_call':continue
        q=item.get('input','')
        hits=re.findall(r'(?i)(?<![\w./-])(rm|rmdir|del|move|mv|remove-item|move-item|kill|stop-process|ssh|scp|sudo|git reset|start-process|set-content)\b',q)
        print(i,sha(q.encode()),repr(hits),'tool/code' if 'add24' in q or 'python -IB' in q else 'source/context')
