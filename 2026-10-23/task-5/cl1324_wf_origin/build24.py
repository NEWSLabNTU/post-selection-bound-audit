"""Static PC inventory + packaging only. No import of operational modules."""
import ast,hashlib,json,zipfile,io,sys,datetime,re
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parent
K=T/'cl1323_keyan10'
W=T/'cl1323_wf_origin'
N=T/'cl_mainline_next_after1323_20261218'
def h(b):return hashlib.sha256(b).hexdigest()
def wire(x):return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
def put(name,b):
    with (D/name).open('xb') as f:f.write(b)
    print(name,h(b))
def check(x):
    if not x:raise ValueError('preserve')
def get(p,expected):
    b=p.read_bytes()
    print(p.relative_to(T),expected,h(b))
    check(h(b)==expected)
    return b
def main():
    print(datetime.datetime.now().astimezone().isoformat(),sys.version,sys.argv)
    get(N/'NEXT_KEYAN10_AFTER_CL1323.md','d122b2bd59ac0bd005e3386bb8018a6f473dfa9786bf3196c0da6e73718230dd')
    cl=get(N/'CLAIMS_NEXT_KEYAN10_AFTER_CL1323.txt','132b0d64ef545adc769ca434572afc538ea42da6f2d61ab2c22490097ff963cc').decode('utf-8-sig')
    check('RESULT: PASS' in cl and cl.count('| MATCH')==41)
    for k in ('01','02','21','22','23'):
        p,v=re.search('^C'+k+r' sha (.+?) expected ([0-9a-f]{64}) ',cl,re.M).groups()
        get(Path(p),v)
    old=get(W/'SHA23.txt','b06804b02c51d816980094f01c8b75a5fe1dd597f1bb6c6a9db2498f4cac522e')
    prior={l[66:].strip():l[:64] for l in old.decode('utf-8-sig').splitlines() if len(l)>66}
    files={'wf24/__init__.py':b''}
    for k,v in {'server23':'cb05413778851de12d59b0d9f15eebae995cc7ae4f745606b4b49eaf86b5ffd9',
                'event23':'8985cf425f0421fcb43a1bcf81cc02ae6a584186a7be6cfa7f07022b36d3cdae',
                'cpu23':'e5c003ed5955d10746e05a227adbfd524db96bbdb8c9b35477cf9a26bbbe2093'}.items():
        files['wf24/'+k+'.py']=get(W/(k+'.py'),v)
    for n in ('cl1314_wfo/WF_O_ENTRY.zip','cl1314_wfo/bind_pc.py','cl1314_wfo/dispatch.sh',
              'cl1315_wf_first/receipts.py','cl1316_wf_main/bootstrap.py','cl1321_keyan10/candidate/wf/WF21.json'):
        files[('wf24/' if n.endswith(('bootstrap.py','WF21.json')) else '')+Path(n).name]=get(T/n,prior[n])
    files['wf24/WF21_tree.zip']=get(K/'work/WF21_tree.zip','d8cc3679b893c502b3fec744c3167e41917aab4e98263188e70f0496482045a7')
    files['wf24/WF21_static.json']=get(K/'work/WF21_static.json','8d712f54a7374e8310ccd25416daa1a5da66ceec3d13d3b33ad6a9a30869e57c')
    files['wf24/WF_AB_DRAFT.json']=get(K/'WF_AB_DRAFT.json','49d456613a9303dee8f4ff5c944643bd8eb82fe5414c9e55b6124afbe6e283fc')
    m=json.loads(files['wf24/WF21.json'])['code']
    check(len(m)==81 and h(wire(m))=='ad097f2f96fe5f85c5426d804d83291e8ac31aedcbd421213d6e5e1ced95878d')
    with zipfile.ZipFile(io.BytesIO(files['wf24/WF21_tree.zip'])) as z:
        check(sorted(m)==sorted(z.namelist()))
        for n,v in sorted(m.items()):
            b=z.read(n)
            print(n,v,h(b))
            check(h(b)==v)
    with zipfile.ZipFile(io.BytesIO(files['WF_O_ENTRY.zip'])) as z:
        mb=z.read('FILES.json')
        check(h(mb)=='1b34aed14ec80fe887a1ed63cb9af2860e5c0913ed2cf07f66c6963004422b5f')
        a=json.loads(mb)
        check(len(a)==18 and sorted(z.namelist())==sorted(list(a)+['FILES.json']))
        for n,v in sorted(a.items()):
            b=z.read(n)
            print(n,v,h(b))
            check(h(b)==v)
    for n in ('issuer24.py','site24.py','control24.py','hook24.py','install24.py'):
        b=(D/n).read_bytes()
        ast.parse(b,filename=n)
        if n!='install24.py':files['wf24/'+n]=b
    manifest=wire({k:h(v) for k,v in files.items()})
    files['MANIFEST.json']=manifest
    put('MANIFEST.json',manifest)
    raw=io.BytesIO()
    with zipfile.ZipFile(raw,'w') as z:
        for n,data in sorted(files.items()):z.writestr(zipfile.ZipInfo(n),data)
    put('STAGE24.zip',raw.getvalue())
    put('CHAIN24.json',wire(dict(mode='PC_STATIC_ONLY',tree=81,original_O=19,files={
        n:h((D/n).read_bytes()) for n in ('MANIFEST.json','STAGE24.zip','install24.py','hook24.py',
            'issuer24.py','site24.py','control24.py','build24.py','HANDOFF24.txt')})))
    print('STATIC 81/81 19/19. No site or candidate execution.')
if __name__=='__main__':
    with (D/'BUILD24.txt').open('x',encoding='utf-8') as log:
        sys.stdout=log
        try:main()
        finally:sys.stdout=sys.__stdout__
