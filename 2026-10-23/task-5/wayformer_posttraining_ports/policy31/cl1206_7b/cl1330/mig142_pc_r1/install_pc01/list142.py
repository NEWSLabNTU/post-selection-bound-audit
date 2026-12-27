"""Offline only. Run from T5 with python -IBS -X utf8. No grants or remote calls."""
import json, hashlib, ast, io, zipfile, sys
from pathlib import Path
D=Path(__file__).resolve().parent
def need(ok):
    if not ok: raise ValueError("software manifest mismatch")
def H(b):return hashlib.sha256(b).hexdigest()
def get(p,h):
    b=Path(p).read_bytes()
    print(p,'expected',h,'observed',H(b))
    need(H(b)==h)
    return b
def put(p,b):
    with p.open('xb') as f:need(f.write(b)==len(b))
    print(p.name,len(b),'SHA256',H(b))
    need(p.read_bytes()==b)
def build():
    origins=json.loads(get('cl1330_keyan10/wf/approval22/preflight13/ORIGINS142.json','fbccba660ec7513097f100ced1a753321970d7644c31276b2dffcdee1d90fc10'))
    pin=json.loads(get('cl1330_keyan10/wf/approval22/preflight13/install01/FUTURE_INVENTORY.proposal.json','7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502'))
    src=pin['142']['sources']
    need(len(src)==24 and pin['241']['peer']['sources']==src)
    index={'code/'+n:h for n,h in src.items()}
    for name in ('models.review','terminal08','20261006','20261007','20261008'):
        n='code/'+name+'.json'
        index[n]=origins[n]['sha256']
    need(len(index)==29 and index=={k:r['sha256'] for k,r in origins.items()})
    out=io.BytesIO()
    rows=[]
    with zipfile.ZipFile(out,'w') as pkg:
        for name,h in sorted(index.items()):
            loc=origins[name]['t5_relative']
            raw=get(loc,h)
            if name.endswith('.py'):ast.parse(raw,filename=name)
            else:json.loads(raw)
            rows.append(f'{h}\t{len(raw)}\t{name}\t{loc}\n')
            item=zipfile.ZipInfo(name,(1980,1,1,0,0,0))
            item.create_system=3
            item.external_attr=0o100600<<16
            pkg.writestr(item,raw)
    with zipfile.ZipFile(io.BytesIO(out.getvalue())) as z:
        need(len(z.namelist())==29 and {n:H(z.read(n)) for n in z.namelist()}==index)
    return ''.join(rows).encode(),out.getvalue()
if __name__=='__main__':
    need(sys.argv[1:] in (['build'],['verify']))
    for name,b in zip(('FILES29.tsv','CODE29.zip'),build()):
        if sys.argv[1]=='build':put(D/name,b)
        else:need(get(D/name,H(b))==b)
    print('24 code + 5 configuration/lineage files. No other role. No remote action.')
