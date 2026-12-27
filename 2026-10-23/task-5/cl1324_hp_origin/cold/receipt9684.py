"""PC only. Compare the one actual installation receipt to the reviewed list."""
from pathlib import Path
import hashlib, json, re
D=Path(__file__).resolve().parent
L=Path('cl131_post_seed2_tools/phase_b/ssh_log/9684_10.4.42.241')
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise ValueError(k)
def sha(b):return hashlib.sha256(b).hexdigest()
def get(p,h):
    b=p.read_bytes()
    eq(p,sha(b),h)
    return b
m=json.loads(get(L/'meta.json','16d9b8af9ad925bd0fbe230ec8909a6fa7e72cec2f69b338624dee03596f8165'))
eq('receipt',(m['host'],m['n'],m['rc']),('10.4.42.241',9684,0))
print(m['start'],m['end'])
code=get(D/'install24.sh','e023c6da51b791b152d6ae3192677252ded6326fba62a83d7e5ba13d5b2b1952')
eq('real request',m['request_sha256'],sha(code))
eq('saved request LF',sha((L/'request.txt').read_bytes().replace(b'\r\n',b'\n')),sha(code))
eq('stderr',len(get(L/'stderr.txt',m['stderr_sha256'])),0)
out=get(L/'stdout.txt',m['stdout_sha256']).decode().splitlines()
eq('header',out[:2],['0, GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f','HP07 COLD_CODE_ONLY /home/thsxw/cl131/cl1005_multiobj/heldout/HP07-a01.cold.00cc7adfad332f16 6 492222'])
manifest=get(D/'COLD.tsv','161f138ea872492a15a2dddf4cce9162afad5b35838e7446e08bc58882b53588')
review=get(Path('cl1324_keyan10/work/rv11_24.txt'),'741a4d4d758d4a7c856da3d6f990c6e6cb9b3661baee4dfdced272438ba0df4a').decode()
files={n:bytes.fromhex(h) for n,h in re.findall(r"'([^']+)':bytes.fromhex\(\"([0-9a-f]+)\"\)",code.decode())}
eq('count',len(files),6)
eq('table',sorted(manifest.decode().splitlines()),sorted(sha(b)+'\t'+n for n,b in files.items()))
eq('rows',len(out)-2,6)
for i,(n,b) in enumerate(sorted(files.items()),2):
    eq('approved '+n,'| '+n+' | '+chr(96)+sha(b)+chr(96)+' |' in review,True)
    eq('returned '+n,out[i],f'{n} {len(b)} {sha(b)}')
eq('total',sum(map(len,files.values())),492222)
print('Local verification only. Source evidence above. Request and stdout lines 1-8, meta receipt #9684. No operational tests.')
print('Own visible tool-input lexical scan from ordinal 5903 to this invocation excluding subsequent transcript hash/final.')
src=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-02-01a26fb4-fe0d-71a1-9379-297cee1e1da9.jsonl'
with src.open('rb') as fh:
    for line in fh:
        if b'"ordinal":' not in line:continue
        row=json.loads(line)
        i=row.get('ordinal',0)
        if i<5903 or row.get('type')!='response_item':continue
        item=row['payload']
        if item.get('type')!='custom_tool_call':continue
        q=item.get('input','')
        hits=re.findall(r'(?i)(?<![\w./-])(rm|rmdir|del|move|mv|remove-item|move-item|kill|stop-process|ssh|scp|sudo|git reset|start-process|set-content)\b',q)
        print(i,sha(q.encode()),repr(hits),'approved #9684' if '--script cl1324_hp_origin/cold/install24.sh' in q and 'add24' not in q else 'PC tool/context')
