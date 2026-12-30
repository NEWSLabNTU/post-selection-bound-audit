"""Resolve only the administrative phase coordinate. No display of identifiers or pins."""
from pathlib import Path
import hashlib,csv,io,ast
from zipfile import ZipFile
d=Path(__file__).resolve().parents[4]
def ok(x):
    if not x: raise ValueError('software pin')
def code(p,h):
    b=(d/p).read_bytes()
    ok(hashlib.sha256(b).hexdigest()==h)
    return b
def inspect():
    g=ast.parse(code('cl1328_wf_origin/grant28.py','78860cbb12665c2dd04b5a98c8534b1432338d62aa5200083d927d10b957b9cb'))
    a,=[n.value for n in g.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')=='ANCHORS']
    h,=[ast.literal_eval(k.value) for k in a.keywords if k.arg=='root39']
    with ZipFile(io.BytesIO(code('cl1328_keyan10/wf/cpu28/CPU28.zip','2d1aef969935640a03e150b1208ab5d3d77b53622ece70be260bba3e5a78d897'))) as o, ZipFile(io.BytesIO(o.read('wf24/WF21_tree.zip'))) as z:
        b=z.read('admin/ADMIN39.tsv')
        ok(hashlib.sha256(b).hexdigest()==h)
    return b,h
if __name__=='__main__':
    rows=list(csv.DictReader(io.StringIO(inspect()[0].decode('utf-8-sig')),delimiter='\t'))
    for s,start in ((6,1),(7,0),(8,0)):
        part=[r for r in rows if int(r['seed'])==s and r['segment'] in ('positive','zero_gates')]
        print('role',s,'zero and positive phase numbers only, reference start',start,'then ten consecutive')
        def index(r):
            x=r['phase_number']
            return int(x) if x.isdecimal() and int(x)<100 else None
        print('zero',[index(r) for r in part if r['segment']=='zero_gates'],'positive',[index(r) for r in part if r['segment']=='positive'])
