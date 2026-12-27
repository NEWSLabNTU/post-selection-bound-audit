"""Administrative bindings only. No candidate imports or host access."""
from context9 import *
import csv,hashlib,json
from pathlib import PurePosixPath
def read(p):
    return list(csv.DictReader(p.read_text('utf-8-sig').splitlines(),delimiter='\t'))
def check(p):
    lines=(p.parent/('CLAIMS_'+p.stem+'.txt')).read_text('utf8').splitlines()
    assert lines[-1]=='RESULT: PASS' and sha(p) in lines[1],p
for k in ['XM23','YM12','YV00','YD00']:check(identify(k))
rows=read(m9/'PACKAGE.tsv')
assert len(rows)==len(set(r['file'] for r in rows))==13
assert all(sha(m9/r['file'])==r['sha256'] for r in rows)
bindings=R8/'mtr/BINDINGS.tsv'
ids=R8/'mtr/IDENTITY241.tsv'
roots=R7/'mtr/ROOTS.tsv'
for p in (bindings,ids,roots):assert sha(p)==sha(m9/p.name)
base='/home/thsxw/mtr_formal_241/'
member=base+'membership_v1/'
cfg=['evo_nas_cuda_recovery16','evo_nas_s07_a0008','evo_nas_s08_a0004']
b=read(bindings)
assert len(b)==3 and len(set(r['membership'] for r in b))==1
expected={member+'membership.jsonl':b[0]['membership']}
for i,r in enumerate(b):
    s=r['seed']
    assert s==str(20261006+i) and r['epoch']=='40'
    expected[base+cfg[i]+'/MTR_WOMD_S'+s+'_NAS.json']=r['run_config_sha256']
    expected[member+'order_'+s+'.jsonl']=r['order']
a,c=read(ids),read(roots)
assert len(a)==len(c)==100
for r,q in zip(a,c):
    j=r['root_id'][-5:]
    assert r['root_id']==q['root_id'] and q['identity_original_sha_only']==r['expected_identity_sha256']
    expected['/mnt/evo/thsxw/womd_train/converted_v2/'+j+'/raw_identity.jsonl']=q['identity_original_sha_only']
    for n,k in [('complete.json','complete_sha'),('lzf/0.h5','artifact'),('lzf/file_list.pkl','file_list_sha')]:
        expected['/home/thsxw/cl722_supp06_20261129/products/'+j+'/'+n]=q[k]
assert len(expected)==407
assert sum(int(t['reference_rows']) for t in c)==486484 and sum(int(t['converted']) for t in a)==48379
assert (json.dumps(expected,sort_keys=True,separators=(',',':'))+'\n').encode()==identify('YM14').read_bytes()
print("PASS",sha(identify('YM05')),len(rows),len(expected),sha(identify('YM14')))
