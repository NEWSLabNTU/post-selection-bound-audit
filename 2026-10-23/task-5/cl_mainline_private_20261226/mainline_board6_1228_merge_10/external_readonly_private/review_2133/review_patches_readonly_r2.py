from pathlib import Path
import re, hashlib
def H(x):return hashlib.sha256(x).hexdigest()
def apply(d,plan,inv=False):
 q=d.copy();li=plan.read_text(encoding='utf-8').splitlines(keepends=True);i=0
 while i<len(li):
  assert li[i].startswith('--- a/'),(i,li[i])
  k=li[i][6:].strip(); i+=2
  base=q.get(k,b'').decode().splitlines(True)
  output=[];cursor=0
  while i<len(li) and li[i].startswith('@@ '):
   x,y,z,w=map(lambda v:int(v or 1),re.match(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))?',li[i]).groups());i+=1
   if inv:x,y,z,w=z,w,x,y
   before=[];after=[]
   while i<len(li) and not li[i].startswith(('--- a/','@@ ')):
    ln=li[i];i+=1
    if ln.startswith('\\ No newline'):raise ValueError('newline')
    assert ln[0] in ' +-'
    if ln[0] != ('-' if inv else '+'): before.append(ln[1:])
    if ln[0] != ('+' if inv else '-'): after.append(ln[1:])
   assert len(before)==y and len(after)==w,(k,x,y,len(before),len(after))
   x=x-1 if y else x
   assert base[x:x+y]==before,(k,x,'mismatch',[(a[:75],b[:75]) for a,b in zip(base[x:x+y],before) if a!=b][:2])
   output+=base[cursor:x]+after;cursor=x+y
  q[k]=''.join(output+base[cursor:]).encode()
 return q
folder=Path(__file__).resolve().parent
base=Path('cl829_mtr_formal_training_entry/exec/mtr_label_join_20261212/r2/code/join_mtr.py').parent
paths=[folder/n for n in ["CC_NODE_A_MTR_JOIN_DIFF_vs_repo_a25d0f06_20270101.patch","CC_NODE_A_MTR_JOIN_DIFF_r3_vs_r2_8c3caa77_20270101.patch","CC_NODE_A_MTR_JOIN_DIFF_vs_rehearsal_55765d3d_20270101.patch","CC_NODE_A_MTR_JOIN_DIFF_r3_vs_rehearsal_55765d3d_20270101.patch"]]
keys=('join_mtr.py','join_o.py','SHA256SUMS','supplement_n6.py')
d={k:(base/k).read_bytes() for k in keys}
for path in paths:
 for name in re.findall(r'^--- a/(\S+)',path.read_text(encoding="utf-8"),re.M):
  assert name in keys+('wfledger/ledger.py','s5.py','wfledger/scoring.py'),name
  if name not in d and name!='s5.py':d[name]=(base/name).read_bytes()
for fn in paths:print(fn.name,H(fn.read_bytes()))
r2=apply(d,paths[0])
print('r2 calculated',H(r2['SHA256SUMS']),H(r2['join_mtr.py']))
r3=apply(r2,paths[1]); rh=apply(r2,paths[2],True)
print('rehearsal',H(rh['join_mtr.py']))
assert rh['join_mtr.py'] and H(rh['join_mtr.py']).startswith('55765d3d')
same=apply(rh,paths[3])
assert same==r3 and r3['s5.py']==Path('cl_supp04_paired_futures_20261229/mtr_nuplan_s5/s5.py').read_bytes()
assert H(r3['SHA256SUMS'])=='d1da1b7652e17deee68a4dbe73f030c8e740e2466aff3d61e80de42c0729e10d'
for line in r3['SHA256SUMS'].decode().splitlines():
 sha,key=line.split()
 content=r3[key] if key in r3 else (base/key).read_bytes()
 assert H(content)==sha,key
 if key.endswith('.py'):compile(content,key,'exec')
 print('verified',key,sha)
print('Both patch chains identical. s5 bytes identical. Static review only; no deploy or data.')