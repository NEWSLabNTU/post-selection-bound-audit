from pathlib import Path
import hashlib,re
o=Path(__file__).resolve().parent
l=o.parent
t=o.parents[3]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(k,v,e):
 print(k,'observed',v,'expected',e)
 assert v==e
d,=(t/'cl1118_dispatch_womd_label_free_inputs_three_lines').glob('DISPATCH*_r2.md')
claims=d.with_name('CLAIMS_'+d.stem+'.txt')
c=claims.read_text('utf-8-sig').splitlines()
check('dispatch',sha(d),'b7b730e84564154f2bc9a4916c22772a2ae7e7cb2ef788cb4800ebc1b8163f5a')
check('claims final',c[-1],'RESULT: PASS')
check('claims filled hash','draft sha256 after fill: '+sha(d) in c,True)
def verify(p,ids):
 res={}
 for line in p.read_text('utf-8-sig').splitlines():
  k=line.split(' | ')[0]
  if k in ids:
   _,typ,path,h=line.split(' | ')
   target=t/path[3:]
   check(str(target),sha(target),h)
   res[k]=target
 check('covered',sorted(res),sorted(ids))
 return res
m=verify(d,['C01','C02','C06','C10'])
verify(m['C06'],['C02','C03','C04','C05','C08','C10'])
for p in sorted(o.glob('*.sh'))+sorted(o.glob('*.py'))+sorted(o.glob('PLAN*.md')):
 print('TOOL',p.name,sha(p))
pc=l.parent/'post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl'
print('windows PC',sha(pc))
print('N-5 prior PC records. Expected: report documented route only. Search explicit directional links, co-mentions, and NAS/relay records.')
n=0
for base in [l.parent,l,l.parent/'post_checkpoint_executor/work',l.parent/'ndpnet']:
 for p in sorted(base.glob('*')):
  if not p.is_file() or p.suffix.lower() not in ('.md','.ps1','.py','.sh','.txt') or p.name.startswith('CLAIMS') or 'dense06' in p.name.lower():continue
  if p.stat().st_size>2_000_000:continue
  n+=1
  text=p.read_text('utf-8-sig',errors='replace')
  if '241' not in text:continue
  if not ('243' in text or '243' in p.name or re.search('relay|nas |labdrive|中转|转传|跨机',text,re.I)):continue
  print('FILE',p.relative_to(l.parent),sha(p))
  for i,line in enumerate(text.splitlines(),1):
   if re.search(r'(?<!\d)241(?!\d)|labdrive|relay|中转|传输|rsync|scp ',line,re.I):
    print(i,line[:350])
print('Searched top level text files',n)
print('RESULT: PASS')
