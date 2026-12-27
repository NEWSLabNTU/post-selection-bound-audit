from pathlib import Path
import hashlib,json,re
src=Path('C:/Users/12254/.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-31-01a26fb5-7104-7da0-8102-6bb476b7b4fa.jsonl')
raw=src.read_bytes().splitlines()
print('Codex',src.name,2325,len(raw),'tool requests only, words include regex literals, no model text/results or variable expansion')
pat=r'(?<![\w.])(?:rm|mv|del|rmdir|remove-item|move-item|unlink|shutil\.rmtree|sudo|kill|pkill|killall|reboot|shutdown|git\s+(?:push|reset|clean)|ssh|scp|rsync|ssh142\.py|ssh_log\.py|Set-Content|Out-File|Tee-Object|WriteAllText|apply_patch|write_text|write_bytes|rename|replace|ssh41|mkdir|net41)(?![\w.])'
for n,row in enumerate(raw[2324:],2325):
 e=json.loads(row)
 p=e.get('payload',{})
 if e.get('type')!='response_item' or p.get('type') not in ('custom_tool_call','function_call'):continue
 s=p.get('input',p.get('arguments',''))
 role='tool' if re.search('scan51|gate|diagnose51|repair|scan39',s) else 'premise 1-3' if re.search('51|7581|probe|ssh41|prr|RECORD|f51',s) else 'context'
 refs=sorted(set(re.findall(r'[\w$./\\*-]+\.(?:py|jsonl?|txt|md|sh|diff|tsv|b64)\b',s,re.I)))
 print(n,role,p.get('name'),hashlib.sha256(s.encode()).hexdigest()[:12],re.findall(pat,s,re.I),refs)
q=Path(__file__).resolve().parent
for name in ['probe51.sh','check51.py','check51_r2.py','inventory51.py','diagnose51.py','scan51.py']:
 print(name,'tool',re.findall(pat,(q/name).read_text('utf8'),re.I))
import csv,collections
t=q.parents[2]
d=q/'records'
rules=t/'cl1151_ruling_wf_nuplan_243_env_identity_and_relay/RULING_CL1151_WF_NUPLAN_243_ENV_IDENTITY_AND_RELAY.md'
def hashfile(p):return hashlib.sha256(p.read_bytes()).hexdigest()
print('premise 0',rules,hashfile(rules))
print('premise 0', (rules.parent/('CLAIMS_'+rules.stem+'.txt')).read_text('utf8').splitlines()[-1])
for name,expected in re.findall(r'^C\d+ \| (?:sha|exec) \| T5\\([^|]+) \| ([a-f0-9]{64})',rules.read_text('utf8'),re.M):
 got=hashfile(t/name)
 print('premise 0-3',name,expected,got)
 assert got==expected
for name,h in re.findall(r'Hash\s+: (\w+)\s+Path\s+: (.+)',(d/'before51.txt').read_text('utf8')): 
 print('tool',h,name,hashfile(Path(h)))
 assert hashfile(Path(h))==name.lower()
files=[p for p in d.glob('W1_51_*.tsv')]
rows=0
for p in sorted(files):
 tab=list(csv.DictReader(p.read_text('utf8').splitlines(),delimiter='\t'))
 print('premise 1',p.name,hashfile(p),len(tab),collections.Counter(x['class'] for x in tab),collections.Counter(x['status'] for x in tab))
 rows+=len(tab)
print('P1 tables',len(files),'expected 12','rows',rows)
tab=[x for x in csv.DictReader((d/'loaded51.tsv').read_text('utf8').splitlines(),delimiter='\t') if x['package']!='outside15']
print('P2',len(tab),'with sha',sum(bool(x['sha243']) for x in tab),'basis',collections.Counter(x['basis'] for x in tab))
print('P2 unindexed',collections.Counter(x['package'] for x in tab if not x['row243']))
print('P2 example',[x for x in tab if x['path'].endswith('/libtorch_cpu.so')])
print('P2 missing groups',collections.Counter(x['package'] for x in tab if x['status']=='unknown'))
print('P3 CUDA',len((d/'cuda51.tsv').read_text('utf8').splitlines())-1)
print('tool P1-3 saved files')
for p in sorted([*q.glob('*51*'),*d.glob('*51*')]):
 if p.is_file() and p.name!='scan51.txt':print(p.relative_to(t),hashfile(p))
