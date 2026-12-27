"""Reconcile already captured receipts, without connections."""
from pathlib import Path
import hashlib,json,re,csv
q=Path(__file__).resolve().parent
t=q.parents[2]
src=Path('C:/Users/12254/.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-31-01a26fb5-7104-7da0-8102-6bb476b7b4fa.jsonl')
raw=src.read_bytes().splitlines()
with (q/'records/rejection41.txt').open('x',encoding='utf8') as f:
 for n in [1204,1241,1288]:
  v=json.loads(raw[n-1])['payload']
  print(n,v['type'],file=f)
  for z in v.get('output',v.get('content',[])):print(z.get('text',''),file=f)
def sha(b):return hashlib.sha256(b).hexdigest()
print('CL1141',src.name,977,len(raw),'tool requests only, lexical including regex literals')
pat=r'(?<![\w.])(?:rm|mv|del|rmdir|remove-item|move-item|unlink|shutil\.rmtree|sudo|kill|pkill|killall|reboot|shutdown|git\s+(?:push|reset|clean)|ssh|scp|rsync|ssh142\.py|ssh_log\.py|Set-Content|Out-File|Tee-Object|WriteAllText|apply_patch|write_text|write_bytes|rename|replace|net41|ssh41)(?![\w.])'
for n,row in enumerate(raw[976:],977):
 e=json.loads(row)
 p=e.get('payload',{})
 if e.get('type')!='response_item' or p.get('type') not in ('custom_tool_call','function_call'):continue
 s=p.get('input',p.get('arguments',''))
 role='tool' if re.search('receipt41|scan41',s) else 'premise 3' if re.search('cache41|拒绝|1288',s) else 'premise 2' if re.search('prod|prr|r6|lib41|header|config|env41|742[026]',s) else 'premise 1' if re.search('ck41|2842|put41|net41|local41|d41|16874|92011',s) else 'context'
 refs=sorted(set(re.findall(r'[\w$./\\*-]+\.(?:py|jsonl?|txt|md|sh|diff|tsv|b64)\b',s,re.I)))
 print(n,role,p.get('name'),sha(s.encode())[:12],re.findall(pat,s,re.I),refs)
print('AUDITED PC artifacts')
p=t/'cl471_wayformer_training/remote/ssh142_log/2829_10.2.15.142/stdout.txt'
with p.open('rb') as f:b=b''.join(f.readline() for _ in range(10))
print('only first 10 lines',p.relative_to(t),sha(b))
for name in ['code/model.py','code/production_ledger_r3.py','code/production_ledger_r6.py','code/run_stage_b_r6.py','records/S07_FORMAL_AVAILABLE_BINDINGS_20261205.json','records/FULL02_FORMAL06_SOURCE_RAW.txt','records/s20261006_formal_first_readback/model_check.json','records/s20261006_formal_first_readback/formal_complete.json','records/s20261006_formal_first_readback/formal_gpu.json']:
 p=t/'cl788_wayformer_ledger_stage_b'/name
 print(name,sha(p.read_bytes()))
logs=t/'cl131_post_seed2_tools/phase_b/ssh_log'
tsv=q.parent/'cl1116_xhost/STEP1_FORMAL_LEDGER_IDENTITY_A01.tsv'
seeds=list(csv.DictReader(tsv.open(),delimiter='\t'))
total=0
for n,h,name in [(2842,142,'ck41.sh'),(7420,243,'env41.sh'),(7422,241,'headers41.sh'),(7426,243,'lib41.sh'),(7432,243,'records/transfer41_ledger.sh'),(7434,243,'records/transfer41_20261006.sh'),(7436,243,'records/transfer41_20261007.sh'),(7439,243,'records/transfer41_20261008.sh')]:
 d=logs/f'{n}_10.4.42.{h}' if h!=142 else t/'cl471_wayformer_training/remote/ssh142_log/2842_10.2.15.142'
 m=json.loads((d/'meta.json').read_bytes())
 print('SSH',d.relative_to(t),m['start'],m['end'],m['rc'],name)
 print('script',sha((q/name).read_bytes())==m['request_sha256'])
 for k in ['request','stdout','stderr']:
  p=d/(k+'.txt')
  digest=hashlib.sha256()
  cnt=0
  with p.open('rb') as f:
   for l in f:
    cnt+=1
    digest.update(l.replace(b'\r\n',b'\n') if k=='request' else l)
  print(k,cnt,digest.hexdigest(),digest.hexdigest()==m[k+'_sha256'])
 if n>=7432:
  for l in (d/'stdout.txt').read_text().splitlines():
   if not l.startswith('readback '):continue
   _,rel,size,got=l.split()
   p=tsv if rel=='identity.tsv' else q/'inputs41'/Path(rel).name if rel.startswith('weights/') else t/'cl471_wayformer_training/cl787_stage_a'/rel
   print('243',rel,size,got,sha(p.read_bytes())==got,got==next(x['checkpoint_sha256'] for x in seeds if x['seed'] in rel) if rel.startswith('weights/') else '')
   total+=int(size)
print('total logical bytes',total)
