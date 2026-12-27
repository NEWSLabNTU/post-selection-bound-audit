import hashlib,re,json
from pathlib import Path
p=Path(__file__).resolve().parent;d=p.parent;rec=d/'n0_entry/records'
W='/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/';N='/var/tmp/thsxw_dense08_root_20261211/'
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
pins={}
def add(k,h,src):
 assert re.fullmatch('[a-f0-9]{64}',h)
 if k in pins:assert h==pins[k][0],k
 else:pins[k]=(h,str(src))
origin=d/'receipts_cl1091/receipts/receipt_20261008.json'
assert sha(origin)=='7184f55a888f519130af615fc88fd8de041e31533948fe82ab560eb29c40a1dd'
v=json.loads(origin.read_text())
add(v['checkpoint'],v['checkpoint_sha256'],origin)
add(N+'ledger_densetnt_20261008/predictions.sqlite',v['prediction_sha256'],origin)
add(N+'ledger_densetnt_20261008/receipt.json',sha(origin),origin)
add(W+'entry_s08/predict_ledger_133.py',v['adapter_sha256'],origin)
add(W+'entry_s08/shared_actions.py',v['action_code_sha256'],origin)
add(W+'native_v1/windows.jsonl',v['action_table_sha256'],origin)
for f in [d/'dense08_ledger/scripts_r2/run_ledger_08_root.sh',d/'dense08_ledger/entry_s08/run_ledger_133.sh']:
 add((N if 'root' in f.name else W+'entry_s08/')+f.name,sha(f),f)
src=rec/'cl1093_sources133_01.txt'
assert sha(src)=='4061b281727f92b518a5f9f9e5933d1e56e4d7bf382b3f8316dea6383b86f018'
for l in src.read_text().splitlines():
 m=re.fullmatch(r'SHA (\w{64})  \./((?:densetnt/formal|shared)/.*)',l)
 if m and not l.endswith(('.o','.c')):add(W+'sources/'+m[2],m[1],src)
assert sha(p/'selected.json')=='2fd18ccdc309150d3461e16a8f0c1854b67cb09d2cc0f58108e2b6f4766ad12d'
wins={r[0] for r in json.loads((p/'selected.json').read_text())}
base=d/'cl1201_ready/base133.tsv'
for l in base.read_text().splitlines():
 k,h,a=l.split('\t')
 if k.startswith('entry/'):add(W+'entry_s08/'+k[6:],h,base)
 if k.startswith('native_v1/payloads/') and Path(k).name.split('.')[0] in wins:add(W+k,h,base)
assert sum('payloads/' in k for k in pins)==len(wins)==34
env=rec/'cl1255_env01'
assert sha(env)=='c9bbb45efb00d0f0832469b023b5797df7dc709e625d7c35965a5fc2b727bed2'
for f in [env,rec/'cl1255_meta01']:
 for l in f.read_text().splitlines():
  m=re.fullmatch(r'([a-f0-9]{64})  (.*)',l)
  if m:add(m[2] if m[2].startswith('/') else W+m[2],m[1],f)
assert all(k.startswith((W,N)) for k in pins)
with (p/'origin.tsv').open('x',newline='\n') as t,(p/'original.sha256').open('x',newline='\n') as a:
 for k,(h,s) in sorted(pins.items()):
  print(k,h,s,sep='\t',file=t);print(h+'  '+k,file=a)
print(len(pins),sha(p/'original.sha256'))
