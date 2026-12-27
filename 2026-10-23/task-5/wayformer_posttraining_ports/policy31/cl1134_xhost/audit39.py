"""Offline reconciliation of CL1139 observations only."""
from pathlib import Path
import hashlib,csv,re,json
q=Path(__file__).resolve().parent
t=q.parents[2]
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
refs=list(csv.DictReader((q.parent/'cl1116_xhost/STEP1_FORMAL_LEDGER_IDENTITY_A01.tsv').open(),delimiter='\t'))
log=t/'cl131_post_seed2_tools/phase_b/ssh_log'
def lines(f):return f.read_bytes().decode('utf-8','replace').splitlines()
obs={}
for number,host,script in [(7392,243,'probe243_39.sh'),(7394,241,'probe241_39.sh'),(7395,241,'index241_39.sh')]:
 d=log/(str(number)+'_10.4.42.'+str(host))
 m=json.loads((d/'meta.json').read_bytes())
 print(number,host,m['start'],m['end'],'rc',m['rc'])
 for k in ['request','stdout','stderr']:
  p=d/(k+'.txt')
  data=p.read_bytes()
  if k=='request':data=data.replace(b'\r\n',b'\n')
  print(k,len(lines(p)),'record digest matches',hashlib.sha256(data).hexdigest()==m[k+'_sha256'])
 print(script,sha(q/script)==m['request_sha256'])
 obs[number]=lines(d/'stdout.txt')
p=t/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/n0_entry/records/cl1134_survey_a01.txt'
rec=lines(p)
print('118',len(rec),rec[2].split()[-1]==sha(q/'probe118_39.sh'),rec[-1])
obs[118]=rec
for k,words in [(7392,['NVIDIA GeForce','/mnt/disk1','absent','Python 3.','T23:']), (118,['NVIDIA GeForce','1422194','1422689','1511832','writable','absent','/usr/bin/python3','nvme','T23:'])]:
 print(k,'observations')
 for i,line in enumerate(obs[k],1):
  if any(w in line for w in words): print(i,line[:112])
source=obs[7394]
sizes=[int(l.split()[-1]) for l in source if l.startswith('top groups')]
print('source bytes runtime/cache/ledger',sizes)
def avail(k,d):
 return int(next(l for l in obs[k] if l.startswith('/dev/') and l.split()[-1]==d).split()[3])
n=sum(sizes[1:])
print('unpacked cache+ledgers',n,'118 shortfall',n-avail(118,'/'),'243 remaining after those alone',avail(7392,'/mnt/disk1')-n)
print('large files or weight names on 241 (over 100 MB or weight suffix):')
for l in source:
 if re.search(r'(?i)\.(ckpt|pt|pth|safetensors) \d+$',l) or re.fullmatch(r'\S+ \d{9,}',l):print(l)
print('pc match lines',[l for l in lines(q/'records/pc_source39.txt') if l.startswith('MATCH')])
digests=[l.split()[-1] for l in obs[7395] if l.startswith(('INDEX.json ','HEADER.json '))]
def identify(k,d):
 print(k,d,'matches',d==r[k])
raw=lines(q.parent/'cl1025_postfit/cl1120_rosters/records/raw.txt')
for j,r in enumerate(refs):
 print('seed',r['seed'])
 identify('cache_index_sha256',digests[0])
 identify('ledger_header_sha256',digests[1+j*2])
 identify('ledger_index_sha256',digests[2+j*2])
 ix=35+j*3
 l=raw[ix-1]
 print('historical line',ix,re.search("'checkpoint_path': '([^']+)'",l)[1],re.search("'logical_bytes': ([0-9]+)",l)[1])
 identify('checkpoint_sha256',re.search("'checkpoint_sha256': '([a-f0-9]+)'",l)[1])
