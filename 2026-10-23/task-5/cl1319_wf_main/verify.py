"""Only CL1319 scoped checks against pinned sources and the actual one-shot wrapper logs."""
from pathlib import Path
import json,hashlib,ast,sys,re
D=Path(__file__).resolve().parent
T=D.parent
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(k,x,want):
 print(k,'observed',x,'expected',want,flush=True)
 if x!=want:raise ValueError(k)
def check(x,pin):
 b=(T/x).read_bytes()
 eq(x,sha(b),pin)
 return b
S='cl131_post_seed2_tools/phase_b/'
B='cl1318_wf_main/'
K='cl1318_keyan10/'
A='cl1316_wf_main/'
N='cl_mainline_next_after1318_20261217/'
W='cl1319_wf_main/'
probe=check(W+'seal19.sh','6738b5e7ab06ff36909e5d66fcde95bb8e496691df2b7bbcfd282e135e622dc7')
if sys.argv[1]=='before':
 check(W+'PLAN.txt','6f4a38ff7f34cfaae6e83e7433f8d58b218ad8c164abe1a944cc7620a3872d98')
 claims=check(N+'CLAIMS_NEXT_KEYAN10_AFTER_CL1318_r2.txt','a9fdf5e2baaf34cd9b7e2ce091643df4b8012cc0253aaa2ef671dafa549c5eba').decode().splitlines()
 eq('claims',claims[-1],'RESULT: PASS')
 eq('binding',claims[1].split()[-1],sha(check(N+'NEXT_KEYAN10_AFTER_CL1318_r2.md','41e5ce7c9434d70adcc6ee22a649d54fe4c88f2f4a71aa194906a96a810a211e')))
 check(S+'ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
 v=json.loads(check(K+'WF_CL1318_BINDING.json','9bab22002e9dc6c0815349caeb81d154c266e6d1fa648b167f17964fce0cf67d'))
 check(K+'work/reviewWF.txt',v['independent_review'])
 check(A+'bootstrap.py',v['bootstrap_separate'])
 p=json.loads(check(B+'PREPARED.json',v['preparation']))
 eq('unissued',[v[k] for k in ('A','B','O_receipts','authority','release')],[None,None,None,False,False])
 eq('prior plan.code',p['code_sha_as_in_original_release'],v['plan_code'])
 eq('composition',(v['runtime_files'],v['review_only'],v['administrative_references']),(76,7,3))
 layout=check(B+'LAYOUT.tsv',v['layout_line_81_update'][1]).decode().splitlines()
 eq('row81',layout[80].split('\t'),[v['supervisor'],'wf16/supervisor.py',B+'supervisor.py'])
 sup=check(B+'supervisor.py',v['supervisor']).splitlines()
 r=check('cl1315_wf_first/receipts.py','4bdb89a3d5d827891cf45808671c7eb4125512016592d4b8e139333c295b750b').splitlines()
 eq('same receipt helpers, ABI and three functions',probe.splitlines()[16:47]==r[14:17]+sup[14:18]+sup[23:47],True)
 code=probe.split(b"<<'PY'\n",1)[1].split(b'\nPY\n',1)[0]
 eq('syntax',isinstance(ast.parse(code,feature_version=(3,10)),ast.Module),True)
 eq('allocation call count',code.count(b'fd=blank()'),1)
 eq('short public input pin',sha(b'abc').encode() in code,True)
 eq('formal paths/attempts in script',any(t in probe for t in (b'WF-MAIN',b'WF-O-',b'WF_TRAIN',b'a01',b'/womd_eval/')),False)
 print('PRECHECK PASS')
else:
 n=sys.argv[1]
 base=S+'ssh_log/'+n+'_10.4.42.241/'
 m=json.loads((T/base/'meta.json').read_bytes())
 eq('wrapper',(m['n'],m['host'],m['rc'],m['request_sha256']),(int(n),'10.4.42.241',0,sha(probe)))
 print('start end',m['start'],m['end'])
 eq('empty stderr',check(base+'stderr.txt',m['stderr_sha256']),b'')
 raw=check(base+'stdout.txt',m['stdout_sha256']).decode().splitlines()
 eq('GPU identity',raw[0],'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f')
 for label in ['interpreter','runtime','anonymous','written','mask','WRITE','GROW','SHRINK','SEAL','readback']:
  row,=[x for x in raw if x.startswith(label+' observed ')]
  a,b=row.split(' observed ',1)[1].split(' expected ')
  eq(label,a,b)
 eq('completion',raw[-2],'PASS short public bytes only')
 log=next((Path.home()/'.codex/sessions/2026/12/14').glob('*01a27483-73bf-7a93-9cc9-e91ebdeb2a23.jsonl'))
 on=False
 print('own thread literal tool strings only',log.name,'through receipt invocation; no helper expansion')
 for i,line in enumerate(log.open(encoding='utf8'),1):
  if not on and '立即核 241 封写缺证' in line:on=True;print('from',i)
  if not on:continue
  q=json.loads(line).get('payload',{})
  if q.get('type') not in ('custom_tool_call','function_call'):continue
  s=str(q.get('input',q.get('arguments','')))
  print(i,q.get('name'),re.findall(r'(?i)\b(?:Remove-Item|Move-Item|rmdir|unlink|rm|kill-session|ssh|scp|sudo)\b',s),'expect [] except scan literals and wrapper')
 print('RECEIPT PASS administrative engineering only')
