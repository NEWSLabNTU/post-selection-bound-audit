"""Static cross-interface & own-session check only. No user code import."""
import ast, io, hashlib, json, re, zipfile
from pathlib import Path
D=Path(__file__).resolve().parent
R=D/'records'
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise ValueError(k)
def data(n,h):
    raw=Path(n).read_bytes()
    eq(n,sha(raw),h)
    return raw
def tree(b):
    t=ast.parse(b.decode('utf-8-sig'),feature_version=(3,10))
    compile(t,'source','exec')
    return t
def signature(t,f):
    node,=(n for n in ast.walk(t) if isinstance(n,ast.FunctionDef) and n.name==f)
    return [a.arg for a in node.args.args]
pre=tree(data(D/'prepare24.py','b1db43eeea18c141872bde6767dac46a4a068ce379c3ecd9936e73fff009315b'))
host=tree(data(D/'host24_r2.py','3b09f811103fd1231a99b3ddd2e9178075c727eff16beaaa37e50b6cd7a0c1d3'))
blob=data(D/'bound24_r2.zip','a69755258250571ad2c844eee452f323c5941d00f5e6db20eb5e6d85cc077c28')
data(D/'delta24_r2.patch','2231cdb88a7ca3cfdb4c09a09df9a49b97cc51cd10dea27e2a3cb98e84ce8fed')
data('cl1318_hp_origin/admin18.sh','d1b85dc46692057cdc1b23c7f647fc7033a85735803d54218a7ff9edd692d9a6')
index=data(R/'FILES_r2.tsv','d937a7cc47c0e2df4c417556940c0a898a62478f09ca6eb8245331928eb56c64')
with zipfile.ZipFile(io.BytesIO(blob)) as z:
    files={n:z.read(n) for n in z.namelist()}
eq('index',sha(''.join(sha(b)+'\t'+k+'\n' for k,b in sorted(files.items())).encode()),sha(index))
for n,b in files.items():
    if n.endswith('.py'):
        eq(n+' path-free load',any(isinstance(x,ast.Name) and x.id=='__file__' for x in ast.walk(tree(b))),False)
eq('join',signature(pre,'prepare'),'host bundle registry site schedule'.split())
eq('entry',signature(host,'execute'),'registry record assessment bundle'.split())
reg=tree(data('cl1324_keyan10/hp/registry24.py','df5c192dcf2245d825db156cb6d81e2fa876136305741aaa6f6c22b5943e439a'))
for name,args in [('check_live_original','run grant manifest plan'),('ready_for_original','run projection review origin'),
                  ('commit_prefix','run grant manifest plan items'),('commit_continuation','run p a'),
                  ('capture_combo','run p a combo_holder pending_sha rows'),('holder_pair','p a origin outer'),
                  ('receipts','run p a'),('authenticate_original','kind raw digest'),
                  ('same_original_exchange','pre pa origin combo outer durable'),('finish','run p a result')]:
    eq(name,signature(reg,name),['self']+args.split())
def constants(t):
    return {n.targets[0].id:n.value.value for n in t.body if isinstance(n,ast.Assign) and
            isinstance(n.targets[0],ast.Name) and isinstance(n.value,ast.Constant)}
a,c=constants(host),constants(reg)
for x,y in [('ORIGIN','ORIGIN'),('COMBO','COMBO'),('COORD','PC'),('PROJECTION','PROJ'),('REVIEW','REVIEW'),('RUN','RUN')]:
    eq(x,a[x],c[y])
eq('bundle',a['BUNDLE24'],sha(blob))
for n,k in [('PLAN.tsv','PLAN'),('cl1312_hp_origin/files.json','MANIFEST')]:
    eq(n,sha(files[n]),c[k])
eq('grant',json.loads(files['projection.json'])['grant'],c['GRANT'])
print('Scope: original parent call signatures only, no proof of issuance, deployment, resource or isolation status.')
print('Registry draft fresh directly iterates pair1303. Parent must accept verified absence or ensure private empty root. Charge coordinator dirfd.')
src=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-02-01a26fb4-fe0d-71a1-9379-297cee1e1da9.jsonl'
print('Own visible Codex tool inputs from CL1324 ordinal 5374 through audit invocation. Excludes later checksums and final answer.')
with src.open('rb') as f:
    for line in f:
        if b'"ordinal":' not in line:continue
        row=json.loads(line)
        i=row.get('ordinal',0)
        if i<5374 or row.get('type')!='response_item':continue
        item=row['payload']
        if item.get('type')!='custom_tool_call':continue
        q=item.get('input','')
        hits=re.findall(r'(?i)(?<![\w./-])(rm|rmdir|del|move|mv|remove-item|move-item|kill|stop-process|ssh|scp|sudo|git reset|start-process|set-content)\b',q)
        print(i,sha(q.encode()),repr(hits),'tool/code' if 'add24' in q or 'python -IB' in q else 'sources/context')
print('Lexical hits include source. Source dependencies are recorded in pack24.txt and FILES_r2.tsv, registry, admin18 and the pins above. Ancillary reads are background. No remote commands.')
