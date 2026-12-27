"""Local review of source and metadata. Does not import candidates or open registered files."""
from context9 import *
from pathlib import PurePosixPath
import csv,json,ast,re,hashlib
def table(p):
    rows=list(csv.DictReader(p.read_text('utf-8-sig').splitlines(),delimiter='\t'))
    assert len(set(r['file']for r in rows))==len(rows)
    for r in rows:assert sha(p.parent/r['file'])==r['sha256']
    return {r['file']:r['sha256'] for r in rows}
def pair(p,c):
    lines=doc(c)
    assert sha(identify(p)) in lines[1] and lines[-1]=='RESULT: PASS'
for k,c in [('YA07','YA08'),('XM23','XM24'),('YM26','YM27'),('YV08','YV09'),('YV10','YV11')]:pair(k,c)
g=table(identify('YB00'))
pkg=table(identify('YB01'))
assert len(g)==22 and len(pkg)==14
prior=table(identify('YR01'))
assert set(pkg)==set(prior) and [k for k in pkg if pkg[k]!=prior[k]]==['launch_cpu.py']
tree=ast.parse(identify('YB03').read_text('utf8'))
pins={n.targets[0].id:n.value.value for n in tree.body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and isinstance(n.value,ast.Constant)}
for key,tag in dict(OWNER='YA09',REQUEST='YA07',RECOVERY_CLAIMS='YA08',SCIENCE='XM23',SCIENCE_CLAIMS='XM24',ORIGINAL_DECISION='YA00').items():
    assert pins[key]==sha(identify(tag))
assert pins['RUN']=='MT-CL1308-a02'
stage=(m9b/'stage.sh').read_text('utf8')
parts=ast.literal_eval(next(x[5:] for x in stage.splitlines()if x.startswith('data=')))
assert set(parts)==set(pkg)|{'PACKAGE.tsv'}
for f,content in parts.items():assert content==(m9b/'code'/f).read_bytes()
logical=json.loads(identify('YM14').read_bytes())
migration=json.loads(row('YM33',2).split(' ',1)[1])['old_path_links']
assert migration==json.loads(identify('YM31').read_bytes())['old_path_links']
parent='/mnt/evo/thsxw/womd_train'
physical={p.replace(parent+'/',migration[parent]+'/'):h for p,h in logical.items()}
assert len(logical)==len(physical)==407 and len(set(logical)&set(physical))==307
assert sorted(map(PurePosixPath,logical))[307].as_posix()==parent+'/converted_v2/00008/raw_identity.jsonl'
assert (json.dumps(physical,sort_keys=True,separators=(',',':'))+'\n').encode()==identify('YB09').read_bytes()
assert sha(identify('YB09')) in identify('YB03').read_text('utf8')
records=list(csv.DictReader(identify('XM00').read_text('utf-8-sig').splitlines(),delimiter='\t'))
for n,b in zip((18,19),records[1:]):
    h,path=row('YM34',n).split()
    assert b['checkpoint_sha256']==h and ('/'+b['run_identity']+'/checkpoints/') in path
    assert b['formal_ledger_path'].endswith('/'+path.split('/')[-1]+'.replica')
print('PASS. 22 chain members. 14/14 embedded. Six binding hashes. 407 logical inputs, 307 unchanged and 100 with the registered prefix only. Prior 241 07/08 checkpoint identities match.')
print(sha(identify('YB00')),sha(identify('YB01')))
