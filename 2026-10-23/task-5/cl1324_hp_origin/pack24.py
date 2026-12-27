"""Run only on the PC from T5. No project imports."""
import ast, hashlib, io, json, re, zipfile
from pathlib import Path
D = Path(__file__).resolve().parent
B = Path('cl1321_hp_origin/bytes_delta')
F = Path('cl_mainline_next_after1323_20261218/NEXT_KEYAN10_AFTER_CL1323.md')
def sha(b):
    return hashlib.sha256(b).hexdigest()
def check(key, actual, expected):
    print(key,'observed',actual,'expected',expected,flush=True)
    if actual != expected:
        raise ValueError(str(key))
def read(p, h):
    raw = Path(p).read_bytes()
    check(p,sha(raw),h)
    return raw
draft=read(F,'d122b2bd59ac0bd005e3386bb8018a6f473dfa9786bf3196c0da6e73718230dd')
claims=read(F.with_name('CLAIMS_'+F.stem+'.txt'),'132b0d64ef545adc769ca434572afc538ea42da6f2d61ab2c22490097ff963cc').decode('utf-8-sig')
check('gate',claims.strip().splitlines()[-1],'RESULT: PASS')
check('draft',claims.splitlines()[1].split()[-1],sha(draft))
seen={}
for key,p,h,h2 in re.findall(r'^(C\d+) sha (.*?) expected (\w+) \| observed (\w+) \| MATCH',claims,re.M):
    if key in {'C01','C02','C03','C04','C15','C24','C25','C26','C27','C28'}:
        check(key,h,h2)
        seen[key]=read(p,h)
check('scope',sorted(seen),'C01 C02 C03 C04 C15 C24 C25 C26 C27 C28'.split())
check('holder',json.loads(Path('cl1307_keyan10/RECEIPT_H0_heldout_CL1307.json').read_text(encoding='utf-8-sig'))['thread'],'01a26fb4-fe0d-71a1-9379-297cee1e1da9')
check('CL253',Path('cl1307_keyan10/RECEIPT_H0_COMBO_CL253.txt').read_text(encoding='utf-8-sig').splitlines()[0].split('|')[3].strip(),'01a27480-fcd3-7771-b726-fc95ee4377f5')
parts={'server_call.py':seen['C27'],
       'projection.json':read(B/'projection.json','7027b09da82563bf7246594b09eb65698fadefdc3830e5f143e7bf1250dcb968'),
       'rhp21c.txt':read('cl1321_keyan10/work/rhp21c.txt','5b3ad61e5e20a34ad6e096e5641a62a6bd5c2a0ecc88bf5dd937b3de20dc8668')}
spec=json.loads(parts['projection.json'])
parts['PLAN.tsv']=read('cl1307_keyan10/hp/PLAN.tsv',spec['plan'])
parts['pins.tsv']=read(B/'T5/cl1312_keyan10/hp/pins.tsv',spec['pins'])
paths={}
for row in parts['pins.tsv'].decode('utf-8-sig').splitlines():
    h,n=row.split('\t')
    paths[n.replace('\\','/')]=h
check('pins',len(paths),11)
check('modules',len(spec['modules']),10)
for ref in spec['modules'].values():
    check(ref['path'],paths.setdefault(ref['path'],ref['sha256']),ref['sha256'])
for n,h in paths.items():
    p=B/'T5'/n if n in spec['files'] else Path(n)
    parts[n]=read(p,h)
check('union',len(paths),15)
with zipfile.ZipFile(io.BytesIO(parts['cl1312_hp_origin/code_only.zip'])) as z:
    manifest=parts['cl1312_hp_origin/files.json']
    check('manifest',sha(z.read('files.json')),sha(manifest))
    check('members',len(z.namelist()),52)
    check('files',len(json.loads(manifest)),51)
    for n,h in json.loads(manifest).items():
        check(n,sha(z.read(n)),h)
out=io.BytesIO()
with zipfile.ZipFile(out,'w') as z:
    for name,raw in sorted(parts.items()):
        if name.endswith('.py'):
            ast.parse(raw.decode('utf-8-sig'),filename=name,feature_version=(3,10))
        z.writestr(zipfile.ZipInfo(name),raw)
data=out.getvalue()
with (D/'bound24.zip').open('xb') as file:
    file.write(data)
print('bound24.zip',len(parts),len(data),sha(data))
