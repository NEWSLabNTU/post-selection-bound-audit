from pathlib import Path
import hashlib,json,re
src=Path('C:/Users/12254/.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-31-01a26fb5-7104-7da0-8102-6bb476b7b4fa.jsonl')
raw=src.read_bytes().splitlines()
print('Codex',src.name,2881,len(raw),'tool requests only, words include regex literals, no model text/results or variable expansion')
pat=r'(?<![\w.])(?:rm|mv|del|rmdir|remove-item|move-item|unlink|shutil\.rmtree|sudo|kill|pkill|killall|reboot|shutdown|git\s+(?:push|reset|clean)|ssh|scp|rsync|ssh142\.py|ssh_log\.py|Set-Content|Out-File|Tee-Object|WriteAllText|apply_patch|write_text|write_bytes|rename|replace|ssh41|mkdir|net41)(?![\w.])'
for n,row in enumerate(raw[2880:],2881):
 e=json.loads(row)
 p=e.get('payload',{})
 if e.get('type')!='response_item' or p.get('type') not in ('custom_tool_call','function_call'):continue
 s=p.get('input',p.get('arguments',''))
 role='tool' if re.search('scan66|gate|scan60',s) else 'premise 1-3' if re.search('66|68|60|65|52028|stage|owner|pre|prr|f51',s) else 'context'
 refs=sorted(set(re.findall(r'[\w$./\\*-]+\.(?:py|jsonl?|txt|md|sh|diff|tsv|b64)\b',s,re.I)))
 print(n,role,p.get('name'),hashlib.sha256(s.encode()).hexdigest()[:12],re.findall(pat,s,re.I),refs)

from pathlib import Path
import csv,datetime
q=Path(__file__).resolve().parent
t=q.parents[2];d=q/'records';logs=t/'cl131_post_seed2_tools/phase_b/ssh_log'
def sha(b):return hashlib.sha256(b).hexdigest()
for k in ('local66.py','pre66.sh','close66.py','progress66.sh','stage66.sh','owner68.sh','estimate68.py','timing68.sh','scan66.py','wait60.py','put41.py','start60.py','compare60.py'):
 print('tool',k,sha((q/k).read_bytes()),re.findall(pat,(q/k).read_text('utf8'),re.I))
for group,nums in [('progress66.sh',[7800]),('stage66.sh',[7801,7807,7813,7895,7900,7906,8169,8889]),('owner68.sh',[7897,7898,7899])]:
 for n in nums:
  path=logs/(str(n)+'_10.4.42.243')
  b=(path/'meta.json').read_bytes();m=json.loads(b)
  print('P1 monitor',n,group,m['start'],m['end'],m['rc'],sha(b))
  for stream in ('request','stdout','stderr'):
   content=(path/(stream+'.txt')).read_bytes()
   if stream=='request':
    content=content.replace(b'\r\n',b'\n')
    assert sha(content)==sha((q/group).read_bytes())
   print(stream,'1..'+str(len(content.splitlines())),sha(content),'expected',m[stream+'_sha256'])
   assert sha(content)==m[stream+'_sha256']
data=(logs/'7796_10.4.42.243/stdout.txt').read_bytes()
print('P2 raw conclusion',[repr(l) for l in data.splitlines(True) if l.startswith((b'SUBSET60',b'CL1160 COMPLETE'))])
print('P2 saved PC transcript',repr((d/'foreground66.txt').read_bytes().split(b'SUBSET60 0')[1][:30]))
for end in ('\n','\r\n'):
 print('P2 isolated line-ending illustration only',repr(end),re.findall(r'^SUBSET60 ([01])$','SUBSET60 0'+end,re.M))
print('P2 six raw blocks by seed and phase; no launch')
blocks={}
for l in data.splitlines():
 if not re.match(rb'^2026100[678] [AB] ',l):continue
 s,p,v=l.decode().split(' ',2)
 j=json.loads(v)
 for key,value in j.items():
  print(s,p,key,value['windows'],value['bit_equal'],value['metrics'])
 blocks[s,p]=j
print('expected 6 observed',len(blocks))
for s in ('20261006','20261007','20261008'):
 print('observed A/B reference statistics equal',s,blocks[s,'A']['reference']==blocks[s,'B']['reference'])
print('P3 timing inputs')
for k in ['estimate68.py','records/estimate68.txt','records/close66.txt','records/blocks66.txt','records/foreground66.txt','records/pre66_raw.txt','records/ssh66.tsv','records/time66.txt','records/local66.txt','records/reserved60_subset.json']:
 print(k,sha((q/k).read_bytes()))
