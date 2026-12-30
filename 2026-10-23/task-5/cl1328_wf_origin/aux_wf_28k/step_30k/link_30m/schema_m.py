"""Only signed ordinary software and its pre-existing administrative directory member.
No calls to any historical program and no identifiers, seal values or endpoints printed.
"""
import io,ast,hashlib,csv,re,zipfile
from pathlib import Path
base=Path(__file__).resolve().parents[4]
def digest(b):return hashlib.sha256(b).hexdigest()
def require(ok,s):
    print(s,'observed',ok,'expected True',flush=True)
    if ok is not True:raise ValueError('hold')
def pc(p,h):
    b=(base/p).read_bytes()
    require(digest(b)==h,'software '+Path(p).name)
    return b
def read(z,name):
    require(z.namelist().count(name)==1,'unique '+name)
    return z.read(name)
def main():
    g=ast.parse(pc('cl1328_wf_origin/grant28.py','78860cbb12665c2dd04b5a98c8534b1432338d62aa5200083d927d10b957b9cb'))
    a,=[n.value for n in g.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')=='ANCHORS']
    h,=[ast.literal_eval(k.value) for k in a.keywords if k.arg=='root39']
    raw=pc('cl1328_keyan10/wf/cpu28/CPU28.zip','2d1aef969935640a03e150b1208ab5d3d77b53622ece70be260bba3e5a78d897')
    with zipfile.ZipFile(io.BytesIO(raw)) as o, zipfile.ZipFile(io.BytesIO(read(o,'wf24/WF21_tree.zip'))) as z:
        mod=ast.parse(read(z,'wf16/original_release.py'))
        p,=[ast.literal_eval(k.value) for k in mod.body if isinstance(k,ast.Assign) and getattr(k.targets[0],'id','')=='P7']
        require(h==p,'two software references')
        b=read(z,'admin/ADMIN39.tsv')
        require(digest(b)==h,'administrative binding')
    t=csv.DictReader(io.StringIO(b.decode('utf-8-sig')),delimiter='\t')
    rows=list(t)
    require(len(rows)==len({(r['seed'],r['segment'],r['original_console']) for r in rows})==39,'unique administrative rows')
    require(all(r['rc']=='0' and r['sealed']=='True' for r in rows),'successful seals')
    require(len({r['seal_printed_sha256'] for r in rows})==39 and all(re.fullmatch('[a-f0-9]{64}',r['seal_printed_sha256']) for r in rows),'distinct console stamps')
    require(all(sum(int(r['seed'])==s for r in rows)==13 and sum(int(r['seed'])==s and r['segment']=='actions' for r in rows)==1 for s in (6,7,8)),'per seed coverage')
    print('column schema',','.join(k for k in t.fieldnames if re.fullmatch(r'[a-zA-Z0-9_]{1,32}',k)))
    allowed=['actions','ledger','input_gates','zero_gates','positive','N1_a0','N1b_a0','N2_a0','N2_a1','N1','N1b','N2']
    for col in t.fieldnames:
        hits={k for k in allowed if any(r[col]==k for r in rows)}
        if hits and re.fullmatch('[a-zA-Z0-9_]{1,32}',col): print('labels',col,sorted(hits))
    for key in ('segment','original_console'):
        for fmt in (r'(?:^|[/_.-])s%s_%s(?:[_.-]|$)',r'(?:^|[/_.-])%s_%s(?:[_.-]|$)'):
            print(key,'unique physical suffix scheme',fmt.startswith(r'(?:^|[/_.-])s'),all(
                sum(int(r['seed'])==s and re.search(fmt%('%02d'%s,tag),r[key]) is not None for r in rows)==1
                for s in (6,7,8) for tag in allowed[5:9]))
if __name__=='__main__':main()
