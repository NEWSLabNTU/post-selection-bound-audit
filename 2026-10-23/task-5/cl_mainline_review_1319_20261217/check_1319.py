"""From T5 with python -B. Local public code/admin review plus exact, invented arithmetic.
Does not import, alter, sign, deploy or run a study reader. No data, API or servers.
"""
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
from fractions import Fraction as F
import csv, io, ast, sys
T = Path.cwd()
J = T/'cl1319_keyan10'
D = T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'/'cl1319_dense'
def H(p):
    return sha256(p.read_bytes()).hexdigest()
def txt(p):
    return p.read_text(encoding="utf-8-sig")
def rows(p):
    return list(csv.DictReader(io.StringIO(txt(p)), delimiter='\t'))
def local(p):
    p = p.resolve()
    assert T.resolve() in p.parents
    return p
def same(p, h):
    assert H(local(p)) == h, p
def verify():
    print("Local-only check",sys.version.split()[0])
    cited = {
    'SUMMARY_CL1319_r2.md':'57d6fef870834a42f92a4d1938c14c259e248b56c5631369ebd0714ecf4cf5e5',
    'CLAIMS_SUMMARY_CL1319_r2.txt':'779191dce6506a3dba61c477469e36bf993c083841019232c79cc51ac71a1b91',
    'INDEX_CL1319.tsv':'0b045eaba970747222fb5d00e973c1d11fed9a05f0415ce16a5c31f601313070',
    'CL1319_20261217.zip':'b11a8d105479c617664da34157e05b56641de2096fb5c51da7b8a85f9613da3b'}
    for n,h in cited.items():
        same(J/n,h)
        print(n,h)
    index=rows(J/'INDEX_CL1319.tsv')
    assert len(index)==200
    packed={'INDEX_CL1319.tsv'}
    for r in index:
        p=local(T/r['relative_to_T5'])
        assert p.stat().st_size==int(r['bytes'])
        same(p,r['sha256'])
        if r['status']=='package':
            packed.add(p.relative_to(J).as_posix())
    print("Index byte counts and SHA-256 matched rows",len(index))
    with ZipFile(J/'CL1319_20261217.zip') as z:
        assert set(z.namelist())==packed and len(z.namelist())==len(packed)
        for n in packed:
            assert z.read(n)==(J/n).read_bytes()
        print("Archive members incl. index matched",len(packed))
    for name,root,f,count in [('K6',T,J/'K6_r3.sha256',25),('C',D/'C',D/'C.sha256',17)]:
        a=[line.split(None,1) for line in txt(f).splitlines()]
        assert len(a)==count
        for h,path in a:
            same(root/path,h)
        print(name,"manifest matched",len(a))
    wf=[l.split('\t') for l in txt(T/'cl1318_wf_main/LAYOUT.tsv').splitlines()]
    for h,k,p in wf:
        same(T/p,h)
    assert len(wf)==83
    print('WF layout matched',len(wf))
    base=J/'k6r3'
    plan=base/'GROUPS_CL1318.tsv'
    main=T/'cl1318_keyan10/dense/main_candidate_CL1318.py'
    link=main.with_name('link18.py')
    for src,k,target in [(base/'series19.py','PLAN',plan),(link,'MERGED',main)]:
        binds={n.targets[0].id:n.value.value for n in ast.parse(txt(src)).body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and isinstance(n.value,ast.Constant)}
        same(target,binds[k])
        print(k,binds[k])
    keys=[]
    for r in rows(plan):
        j,a,k,b=int(r['draw_label']),r['axis'],int(r['level']),int(r['break'])
        tag='cal' if j else 'accept'
        assert tag==r['stream'] and r['background']==f'{tag}.{j}.P0.0.0'
        assert r['design_only']==f'{tag}.{j}.{a}.{k}.{b}'
        keys.append((j,a,k,b))
    anchors=[('P1',2),('P1',4),('P2',4)]
    z={(j,'P0',0,0) for j in range(1,20)}
    mainset={(j,a,k,0) for j in range(1,4) for a in ['P1','P2'] for k in range(1,5)}
    br={(j,a,k,1) for j in range(1,20) for a,k in anchors}
    hold={(0,'P0',0,0)}|{(0,a,k,b) for a,k in anchors for b in [0,1]}
    assert len(set(keys))==len(keys)==107 and set(keys)==z|mainset|br|hold
    latest=None
    for j,a,k,b in sorted(keys,key=lambda t:(t[0] or 20,t[3],t[1],t[2])):
        if a=='P0': latest=j
        assert j==latest
    print("Design keys and P0 order checked",len(z),len(mainset),len(br),len(hold),"total",len(keys))
    print("Three Dense banks, bytes",3*3299254*367*8,"residual vs stated HP+WF overlap scenario",36447775044-3*3299254*367*8)
    print("Dense 07 windows, actions at 21:37",610+523,355568+341529)
def arithmetic():
    # X = error(C) - error(S); Y = error(C) - error(N6). Purely invented.
    pos=lambda v:max(0,v)
    for x in range(-6,7):
        for y in range(-6,7):
            a=pos(x)-pos(y)
            b=pos(-y)-pos(-x)
            assert a+b==x-y and a*b>=0
            assert a-b==abs(x)-abs(y)
            assert pos(a)+pos(b)==pos(x-y)
            assert x-pos(y)==x-y-pos(-y)
    print("169 integer (X,Y) cases incl. ties, crossings, harm, improvement and zero verified")
    examples=[[(2,-3,1),(-1,-4,2),(-3,1,3),(0,5,4)],
              [(2,1,1),(-2,-1,1)],[(0,0,3)],[(2,-1,5),(-2,1,1)]]
    for sample in examples:
        E=lambda f:sum(w*F(f(x,y)) for x,y,w in sample)/sum(w for x,y,w in sample)
        hs,hn=E(lambda x,y:pos(-x)),E(lambda x,y:pos(-y))
        ap=E(lambda x,y:pos(pos(x)-pos(y)))
        bp=E(lambda x,y:pos(pos(-y)-pos(-x)))
        d=E(lambda x,y:x-y)
        B=hn-hs
        A=d-B
        assert A==E(lambda x,y:pos(x)-pos(y))
        assert A-B==E(lambda x,y:abs(x)-abs(y))
        assert ap-A==E(lambda x,y:pos(pos(y)-pos(x)))
        assert bp-B==E(lambda x,y:pos(pos(-x)-pos(-y)))
        assert d-hn==E(lambda x,y:x-pos(y))==A-hs
        assert ap+bp==E(lambda x,y:pos(x-y))
    print("4 weighted checks passed. No real scores; positive/negative parts taken before averaging.")
    print("Example (X,Y)=(2,1),(-2,-1), equal weight: D=0, net improvement=1/2, net harm spared=-1/2; averaging arms first would hide both.")
    print("Two equal-D examples: X=5, Y=2 and X=-1, Y=-4 both give D=3; attribution is (3,0) vs (0,3).")
if __name__=='__main__':
    assert __debug__
    verify()
    arithmetic()
