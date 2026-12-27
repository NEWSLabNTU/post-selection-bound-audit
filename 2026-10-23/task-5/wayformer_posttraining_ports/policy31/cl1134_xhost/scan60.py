from pathlib import Path
import hashlib,json,re
src=Path('C:/Users/12254/.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-31-01a26fb5-7104-7da0-8102-6bb476b7b4fa.jsonl')
raw=src.read_bytes().splitlines()
print('Codex',src.name,2583,len(raw),'tool requests only, words include regex literals, no model text/results or variable expansion')
pat=r'(?<![\w.])(?:rm|mv|del|rmdir|remove-item|move-item|unlink|shutil\.rmtree|sudo|kill|pkill|killall|reboot|shutdown|git\s+(?:push|reset|clean)|ssh|scp|rsync|ssh142\.py|ssh_log\.py|Set-Content|Out-File|Tee-Object|WriteAllText|apply_patch|write_text|write_bytes|rename|replace|ssh41|mkdir|net41)(?![\w.])'
for n,row in enumerate(raw[2582:],2583):
 e=json.loads(row)
 p=e.get('payload',{})
 if e.get('type')!='response_item' or p.get('type') not in ('custom_tool_call','function_call'):continue
 s=p.get('input',p.get('arguments',''))
 role='tool' if re.search('scan60|gate|syntax60|change60|scan51',s) else 'premise 1-3' if re.search('60|2844|probe|net41|prr|RECORD|f51',s) else 'context'
 refs=sorted(set(re.findall(r'[\w$./\\*-]+\.(?:py|jsonl?|txt|md|sh|diff|tsv|b64)\b',s,re.I)))
 print(n,role,p.get('name'),hashlib.sha256(s.encode()).hexdigest()[:12],re.findall(pat,s,re.I),refs)
q=Path(__file__).resolve().parent
import csv,collections
t=q.parents[2];d=q/'records'
for name in ['read60.py','collect60.sh','verify60.py','verify60_r2.py','compare60.py','start60.py','wait60.py','test60.py','syntax60.py','scan60.py']:
 print(name,'tool or proposed code',re.findall(pat,(q/name).read_text('utf8'),re.I))
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def tab(p):return list(csv.DictReader(p.read_text('utf8').splitlines(),delimiter='\t'))
rules=t/'cl1160_ruling_wf_nuplan_w2_production_file_digests_142/RULING_CL1160_WF_NUPLAN_W2_PRODUCTION_FILE_DIGESTS_142.md'
print('P0',digest(rules),(rules.parent/('CLAIMS_'+rules.stem+'.txt')).read_text('utf8').splitlines()[-1])
for name,h in re.findall(r'^C\d+ \| (?:sha|exec) \| T5\\([^|]+) \| ([a-f0-9]{64})',rules.read_text('utf8'),re.M):
 print('P0',name,h,digest(t/name));assert digest(t/name)==h
for name in ['beforeV60.txt','beforeX60.txt']:
 for l in (d/name).read_text('utf8').splitlines():
  h,p=l.split(' ',1)
  print('tool immutable',p,h,digest(Path(p)));assert h.lower()==digest(Path(p))
tests=(d/'testX60.txt').read_text('utf8').splitlines()
print('P3',sum(l.endswith(' PASS') for l in tests),'checks expected END OFFLINE observed',tests[-1])
files=tab(d/'files60.tsv')
loads=tab(d/'loaded51.tsv')
old={x['path']:x for x in loads if x['status']=='same'}
assert len(old)==306 and len(files)==2686
diffs=sorted(d.glob('diff60_*.tsv'))
groups=collections.Counter()
unresolved={x['path243'] for x in files if x['physical']=='unknown'}
root='/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/'
one=set();other=set()
for p in diffs:
 for x in tab(p):
  groups[x['reason'],x['class']]+=1
  if x['reason']=='243_only':one.add(root+x['path'])
  if x['reason']=='142_only':other.add(root+x['path'])
print('P1 12 expected',len(diffs),groups)
print('P1 158 expected 243-only evidence',len(unresolved&one),'unknown not 243-only',sorted(unresolved-one))
print('P1 unknown shared',sum('.so' in p for p in unresolved),'arch substitutions',sum(p.replace('x86_64','aarch64') in other for p in unresolved))
print('P1 exact unknown counts by package',collections.Counter(x['package'] for x in files if x['physical']=='unknown'))
print('P1 exact changes',[x['path243'][len(root):] for x in files if x['physical']=='different'])
print('P1 V3',collections.Counter((x['package'],x['vs06'],x['vs07'],x['vs08']) for x in files if x['physical']=='same' and not x['row142']))
cuda=tab(d/'cuda60.tsv')
print('P1 CUDA version equal',sum(x['version243']==x['version142'] for x in cuda),'out of',len(cuda),'RECORD equal',sum(x['record243']==x['record142'] for x in cuda),'different',[x['package'] for x in cuda if x['record243']!=x['record142']])
print('P2',json.loads((q/'decision60.json').read_bytes())['state'])
print('P1-3 inputs and outputs')
for p in sorted([*q.glob('*60*'),*d.glob('*60*'),*d.glob('W1_51_*.tsv')]):
 if p.is_file() and p.name!='scan60.txt':print('P1' if '51_' in p.name or 'diff60_' in p.name or 'record60_' in p.name else 'P1-3',p.relative_to(t),digest(p))
