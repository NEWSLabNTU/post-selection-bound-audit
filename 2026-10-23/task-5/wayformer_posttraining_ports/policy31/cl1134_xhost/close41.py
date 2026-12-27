"""Offline only. Reconcile transport artifacts, approvals, line ranges and generated files for CL1141/43."""
import hashlib,json,re,sys,csv,time
from pathlib import Path
q=Path(__file__).resolve().parent
t=q.parents[2]
d=q/'records'
root=t/'cl131_post_seed2_tools/phase_b/ssh_log'
src=Path('C:/Users/12254/.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-31-01a26fb5-7104-7da0-8102-6bb476b7b4fa.jsonl')
raw=src.read_bytes().splitlines()
def sha(b):return hashlib.sha256(b).hexdigest()
def new(n):return (d/n).open('x',encoding='utf8',newline='\n')
with new('approvals41.txt') as f:
 for n in [1204,1241,1288,1330,1545,1564]:
  ob=json.loads(raw[n-1]);v=ob['payload']
  print(n,ob['timestamp'],v['type'],v.get('role',''),file=f)
  for elem in v.get('output',v.get('content',[])):print(elem.get('text',''),file=f)
pat=r'(?<![\w.])(?:rm|mv|del|rmdir|remove-item|move-item|unlink|shutil\.rmtree|sudo|kill|pkill|killall|reboot|shutdown|git\s+(?:push|reset|clean)|ssh|scp|rsync|ssh142\.py|ssh_log\.py|Set-Content|Out-File|Tee-Object|WriteAllText|apply_patch|write_text|write_bytes|rename|replace|net41|ssh41)(?![\w.])'
with new('scan_full41.txt') as out:
 print('Codex',src.name,977,len(raw),'tool requests; literal patterns included. Dynamic inputs and SSH expansions in ssh41.tsv and inventory41.tsv.',file=out)
 for n,row in enumerate(raw[976:],977):
  ob=json.loads(row);p=ob.get('payload',{})
  if ob.get('type')!='response_item' or p.get('type') not in ('custom_tool_call','function_call'):continue
  s=p.get('input',p.get('arguments',''))
  role='tool' if re.search('receipt41|scan41|close41|rejection|stage41_repair',s) else 'premise 4' if re.search('test41|wait41|start41|cmp41|PLAN_CL|pins|testpins|compare41',s) else 'premise 3' if re.search('cache41|sample41|refs41|reference41|subset41|meta41|unpack41|76975|65460|22233|final243',s) else 'premise 2' if re.search('prod|prr|r6|lib41|cpu41|orig|bind41|config|env41|diagnose41|7474|7481|60361|stage41|identity41',s) else 'premise 1' if re.search('ck41|2842|put41|net41|local41|d41|16874|92011|7422|headers41|d43|SUPP',s) else 'context'
  refs=sorted(set(re.findall(r'[\w$./\\*-]+\.(?:py|jsonl?|txt|md|sh|diff|tsv|b64|zip)\b',s,re.I)))
  print(n,role,p.get('name'),sha(s.encode())[:12],re.findall(pat,s,re.I),refs,file=out)
def digest_lines(p,normal=False):
 h=hashlib.sha256()
 n=0
 with p.open('rb') as f:
  for l in f:
   n+=1
   h.update(l.replace(b'\r\n',b'\n') if normal else l)
 return h.hexdigest(),n
fixed=[(2842,142,'ck41.sh',1),(7420,243,'env41.sh',2),(7422,241,'headers41.sh',1),(7426,243,'lib41.sh',2),(7456,243,'probe_lib41.sh',2),(7463,241,'refs41.sh',3),(7467,243,'records/transfer41_origin.sh',2),(7471,243,'records/transfer41_origin_r2.sh',2),(7473,243,'records/transfer41_origin_r3.sh',2),(7474,243,'diagnose41.sh',2),(7481,243,'cpu41.sh',2),(7485,243,'unpack41.sh',3),(7507,241,'statusref41.sh',3),(7528,243,'env_candidates41.sh',2),(int(sys.argv[1]),243,'final243_41.sh',3)]
for k,section in [('put41',1),('cache41',3),('sample41',3)]:
 lines=(d/(k+'.txt')).read_text(encoding='utf8').splitlines()
 req=''
 for l in lines:
  if l.startswith('FETCH '):req=l.split()[1]+'.sh'
  if l.startswith('GET '):req='cache%04d.sh'%int(l.split()[1])
  if l.startswith('SENDING '):req=l.split()[1]
  if l.startswith('[ssh_log]'):
   m=re.search(r'#(\d+) host=10.4.42.(\d+) rc=0',l)
   assert m and req
   fixed.append((int(m[1]),int(m[2]),'records/'+req,section))
   req=''
 assert not req
print('SSH count',len(fixed))
assert len(fixed)==15+4+16+25
with new('ssh41.tsv') as f:
 print('premise','number','host','script','wrapper_receipt','start','end','rc','meta_sha256','request_lines','request_sha_LF','stdout_lines','stdout_sha','stderr_lines','stderr_sha',sep='\t',file=f)
 for n,h,name,sec in sorted(fixed):
  path=root/f'{n}_10.4.42.{h}' if h!=142 else t/'cl471_wayformer_training/remote/ssh142_log/2842_10.2.15.142'
  mb=(path/'meta.json').read_bytes()
  m=json.loads(mb)
  assert m['n']==n and m['rc']==(1 if n in (7467,7471) else 0)
  cols=['P'+str(sec),n,h,name,str(path.relative_to(t)),m['start'],m['end'],m['rc'],sha(mb)]
  for k in ['request','stdout','stderr']:
   got,cnt=digest_lines(path/(k+'.txt'),k=='request')
   assert got==m[k+'_sha256'],(n,k,got,m[k+'_sha256'])
   if k=='request':assert got==digest_lines(q/name)[0],name
   cols.extend([cnt,got])
  print(*cols,sep='\t',file=f)
print('all requests and streams verified')
with new('inventory41.tsv') as f:
 print('role','path','sha256',sep='\t',file=f)
 for p in sorted(q.glob('*'))+sorted(d.glob('*'))+sorted((q/'inputs41').glob('*')):
  if not p.is_file() or p.name in ['inventory41.tsv','close41.txt'] or not re.search('41|sample_|cache[0-9]|2026100[678]|origin',p.name):continue
  key='tool' if re.search('repair|origin[3.]|scan|close41|receipt|audit|diff',p.name) else 'P4' if re.search('before|test|start|wait|compare|PLAN_',p.name) else 'P3' if re.search('cache|ref|subset|meta41|sample|final243|unpack|table',p.name) else 'P2' if re.search('origin|diagnose|env|bind|stage|RECORD|packages|lib|cpu|identity|2026100[678].json',p.name) else 'P1'
  h=hashlib.sha256()
  with p.open('rb') as g:
   for b in iter(lambda:g.read(1<<20),b''):h.update(b)
  print(key,p.relative_to(t),h.hexdigest(),sep='\t',file=f)
for l in (d/'before41.txt').read_text().splitlines():
 h,n=l.split(' ',1)
 assert sha(Path(n).read_bytes())==h
print('plan and script digests unchanged')
print('prior SSH source 2829 only lines 1..10',next(x for x in (d/'receipt41.txt').read_text().splitlines() if x.startswith('only first')))
print('production PC files and hashes:')
for fname in ['inputs_audit41.txt','receipt41.txt']:
 for l in (d/fname).read_text().splitlines():
  if l.startswith(('records/','code/','read only','production archive')):print(l)
print('END')
