from pathlib import Path
import sys,hashlib
p=Path(__file__).resolve().parent;d=p.parents[1]
j='/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243'
L=d.parent/'cl131_post_seed2_tools/phase_b/ssh_log'
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def log(i):
 f=L/(str(i)+'_10.4.42.243')/'stdout.txt'
 import json
 m=json.loads((f.parent/'meta.json').read_text())
 assert m['rc']==0 and m['stdout_sha256']==sha(f)
 return f
pre=log(9381)
base=d/'cl1180_n1zero243/outputs/SUMS_03'
assert sha(base)=='505b1690c35852053f81382453a479aac523da92f510cc2a536fbc255c1e16a1'
s=pre.read_text().splitlines()
assert s[3:68]==base.read_text().splitlines()
assert hashlib.sha256(('\n'.join(s[68:71])+'\n').encode()).hexdigest()=='3c5157a247dd4f20e4d2530e75756339b5c1e196c616e01cf9a39394b35833d3'
t=log(sys.argv[1]) if len(sys.argv)>1 else None
with (p/('deployed.tsv' if t else 'pre.tsv')).open('x',newline='\n') as f:
 print('host','role','source','expected','target','before','verified','result','record',sep='\t',file=f)
 for i,l in enumerate(s[3:71]):
  h,k=l.split('  ',1)
  print('243','zero06',base if i<65 else p.parent/'scripts/arm243_n2_06_02.sh',h,j+'/'+('' if i<65 else 'switch_n2_06/')+k,h,h,'MATCH',pre,sep='\t',file=f)
 for k in ['takeover.sh','guard.py','parallel_runner.py']:
  h=sha(p/k); assert h in (p/'arm.sh').read_text()
  if t:assert k+': OK' in t.read_text().splitlines()
  print('243','parallel06',p/k,h,j+'/parallel06_01/'+k,'absent',h if t else 'pending','MATCH' if t else 'pending',t or pre,sep='\t',file=f)
