from pathlib import Path
import json,hashlib,re,sys
o=Path(__file__).resolve().parent
t=o.parents[3]
src=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-02-30-01a26fb6-563a-7ef3-ba9b-254c24511ea7.jsonl'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
print('CODEX',src,'through last complete line before scan')
danger=re.compile(r'(?i)(?<![\w.-])(?:rm|del|erase|kill|pkill|killall|sudo|rmdir|reboot|shutdown|systemctl|remove-item|move-item|stop-process|git\s+(?:push|reset|clean)|unlink|rmtree|truncate|drop\s+table)\b')
calls={}
files=set()
for n,line in enumerate(src.open(encoding='utf8'),1):
 try:r=json.loads(line)
 except ValueError:
  print('INCOMPLETE',n)
  continue
 if r.get('type')!='response_item':continue
 p=r['payload']
 if p['type'] not in ('custom_tool_call','function_call'):continue
 inp=p.get('input',p.get('arguments',''))
 if p['name']=='sleep':continue
 role='tooling'
 if re.search(r"load\(['\"](?:fetch|progress|retry|probe|observe)['\"]\)|python -B \$s 10",inp):role='premise N-1..N-5 SSH; resolve via recorded requests'
 if 'Get-Content' in inp and role=='tooling':role='context or record inspection'
 print('CALL',n,r['timestamp'],role,p['name'],hashlib.sha256(inp.encode()).hexdigest(),inp[:148].replace('\n',' '))
 for j,a in enumerate(inp.splitlines(),1):
  hits=danger.findall(a)
  if hits:print('LEXICAL_REVIEW',n,j,hits,a[:165])
 files.update(re.findall(r'[\w.-]+\.(?:md|ps1|sh|py|txt|jsonl?|gz|sqlite|tsv|psv|sql|pb)\b',inp,re.I))
print('LINES',n,'literal file tokens including composed names and script references, not proof of access')
print('TOKENS',sorted(files))
print('PC inventory. Generated and interpolated paths included by role. Self-output, later gate and report excluded.')
ssh=set()
for x in sorted(o.rglob('*')):
 if not x.is_file() or x.name.startswith(('scan_','gate_','DELIVERY_','CLAIMS_')):continue
 rel=x.relative_to(o)
 role='tooling'
 if len(rel.parts)>1 and rel.parts[0] in ['s06_a','s07_a','s08_a']:role='premise N-1,3,4' if rel.parts[0]!='s08_a' else 'premise N-2,3,4'
 if x.parent.name=='records':
  if x.name.startswith(('progress','observe')):role='premise N-2'
  if x.name.startswith(('locate','terminal')):role='premise N-1'
  if x.name.startswith(('fetch','source0','verify')):role='premise N-1..5'
  if x.name=='sources02.txt':role='premise step0 N-5'
  if x.name.startswith('route'):role='context network'
  if x.suffix=='.txt':
   ssh.update(map(int,re.findall(r'\[ssh_log\] #(\d+) host=10\.4\.42\.243',x.read_text('utf-8-sig',errors='replace'))))
  if re.fullmatch(r'source0[678]_\w+\.json',x.name):ssh.add(json.loads(x.read_bytes())['n'])
 print('PC',role,rel,x.stat().st_size,digest(x))
for n in sorted(ssh):
 d=t/'cl131_post_seed2_tools/phase_b/ssh_log'/('%04d_10.4.42.243'%n)
 m=json.loads((d/'meta.json').read_bytes())
 req=(d/'request.txt').read_text('utf-8-sig')
 print('SSH',d.relative_to(t),m['start'],m['end'],'rc',m['rc'],'expected host 243 observed',m['host'])
 assert m['host']=='10.4.42.243'
 matches=[x.name for x in o.glob('*.sh') if digest(x)==m['request_sha256']]
 print('EXPECTED one matching local script OBSERVED',matches)
 assert len(matches)==1
 for f in ['request.txt','stdout.txt','stderr.txt','meta.json']:
  p=d/f
  b=p.read_bytes()
  print(f,'lines 1..'+str(len(b.splitlines())) if b else 'empty',digest(p))
  if f in ('stdout.txt','stderr.txt'):assert digest(p)==m[p.stem+'_sha256']
 for j,line in enumerate(req.splitlines(),1):
  if danger.search(line) or re.search(r'(?:^|\s)>{1,2}\s*[^&]|\.write|\.mkdir|\.touch|\.rename|\.replace\(',line):
   print('SSH_REVIEW',n,j,line[:180])
print('Coverage: Codex tool calls only, including drafts and literal strings. SSH requests inspected separately. No inference about other sessions or unlogged system activity.')
