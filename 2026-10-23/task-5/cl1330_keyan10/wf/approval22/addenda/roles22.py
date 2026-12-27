"""Offline cross-check for the unsigned 7b candidate. No deployment or ticket."""
import ast, hashlib, json, sys, zipfile
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[3]
Q=T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330'
C=Q/'split/pc22/sources/site241/first22_r2'
M=Q/'mig142_pc_r1'
H=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel'
K=T/'cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc/ref22'
Z=Q/'wf_k31_day_mt/audit22'
FILES=[
(C/'COLD.tsv','f0b3c3104d35562a306a6e0efb1c874ee8cdafef2bfe2cf677f1c86d1f80b13d',64),
(C/'SOURCES.tsv','572028813de12eeb06f863e73d5b20ecfd23173db4a4a66e8211388fcb2618d8',54),
(M/'site142_r3/INDEX142.sha256','f07b85ebf79a2363732fe83eb948388674b91913c55e486f8735e9a95739f842',17),
(H/'r2/PINS.tsv','1259e13b744110a9e74d91ebd31eb5b391dfb13e97735633ace276b0f423b0a0',21),
(K/'REF22.tsv','117a6251a962ccf81341bff15a88263b7d0548bed60170baa91c6cf860bd7fb3',12),
(Z/'BINDINGS.tsv','7a46237f55d9a969d131169a591144d35e0598312ead7d03bf2229b006f6f408',44)]
extras=[
(D.parent/'INDEX22.json','55fd2b090abc193a38a0383bf633f30549bb33cde4b535dd4451e1211012d21a'),
(C/'trust241.py','1bdd7b0a33af1931ea2e007c4e024201d93984d6e26948062e75b9b7b8a597bb'),
(C/'RECIPE.json','096afd7b83848b9dc05cfa5ab77a1ced3d251fe9f2c5c245cb6744b5b9df7dae'),
(C/'COLD.zip','7bb54e976aeafb17fc8869d349c752fefcd537884431463710f959287e3b02bb'),
(C/'PROJECT_ONLY.zip','152e2c4becc83f8c8ec368fefa3b249dd99a04895d3410d0de3834c956b2bc8c'),
(H/'service241/bootstrap241.py','e595d37c1807cc93af81d646da1c5d3ab43f557ac2618e38afabecb26b96adf0'),
(H/'service241/dependencies24.py','c446ea37020f75a89d03f70f9f2a1233270fd18aaf3acba7730beaf170c12acf')]
def need(cond):
    if not cond: raise ValueError('version or role mismatch')
def digest(b):
    return hashlib.sha256(b).hexdigest()
def check(p,h):
    b=p.read_bytes()
    need(digest(b)==h)
    return b
def cross():
    for p,h in extras:check(p,h)
    lines=[check(p,h).decode('utf-8-sig').splitlines() for p,h,n in FILES]
    cold={n:h for h,n in (v.split('\t') for v in lines[0])}
    with zipfile.ZipFile(C/'COLD.zip') as f:
        need(len(f.namelist())==len(lines[0])==len(cold)==64)
        need({n:digest(f.read(n)) for n in f.namelist()}==cold)
    src={}; tab={}
    for ix,(p,h,n) in enumerate(FILES[1:],1):
        skip=int(ix!=2)
        need(len(lines[ix])==n+skip)
        for j,line in enumerate(lines[ix][skip:],1+skip):
            if ix==2:
                sha,path=line.split('  ',1)
            else:
                role,sha,path=line.split('\t')
            fn=T/Path(path)
            check(fn,sha)
            tab[ix,j]=(fn,sha)
            if ix==1: src[role]=sha
    need(len(src)==54 and src=={k[5:]:v for k,v in cold.items() if k.startswith('code/')})
    recipe=json.loads((C/'RECIPE.json').read_bytes())
    need(recipe['sources']==src and recipe['state']=='UNBOUND' and recipe['peer']['sources'] is None)
    for ix,nums in [(2,[4,5,6,7,9]),(3,[7,8,10,11,12,18,19,20,22]),(4,[2,3]),(5,[13,14,41,42,43,45])]:
        for j in nums:
            f,h=tab[ix,j]
            need(src[f.name]==h)
    for j,k in [(13,2),(14,3),(15,5),(16,4)]: need(tab[5,j]==tab[4,k])
    need(tab[2,8]==tab[3,21]==tab[5,44])
    def functions(p):
        return {e.name:ast.dump(e) for e in ast.parse(p.read_bytes()).body if isinstance(e,ast.FunctionDef)}
    old=functions(tab[2,8][0])
    new=functions(C.parent/'first22/port241.py')
    need({n for n in set(old)|set(new) if old.get(n)!=new.get(n)}=={'audit','rejected'})
    need('rejected' not in old and 'rejected' in new)
    from241={'241/code/'+k:v for k,v in src.items()}
    result=dict(from241)
    for ix,j in [(2,x) for x in (2,3,4,5,6,7)]+[(3,x) for x in (8,9,11,12)]:
        f,h=tab[ix,j]
        result['142/transport-or-forward/'+f.name]=h
    result['PC/relay30.py']=tab[3,12][1]
    for j in (4,5,11,12):
        f,h=tab[4,j]
        result['apply/'+f.relative_to(T).as_posix()]=h
    for j in (*range(2,13),18):
        f,h=tab[5,j]
        result['analysis/'+f.relative_to(T).as_posix()]=h
    old_rows=[]
    for ix,j in ([(2,j) for j in (1,8,10,11,12)]+[(3,j) for j in (2,3,4,5,6,21)]+[(5,44)]):
        f,h=tab[ix,j]
        dest=('142/transport-or-forward/' if f.name=='endpoint142.py' else '241/code/')+f.name
        need(result[dest]!=h and h not in result.values())
        old_rows.append(dict(source=FILES[ix][0].name,line=j,old=h,target=dest,selected=result[dest]))
    return dict(status='PC_ONLY_UNSIGNED',authorization=False,complete_inventory=False,
                scope='Role-specific candidates only. 142 entries are a required subset, not the full environment.',
                manifests={p.relative_to(T).as_posix():dict(sha256=h,rows=n) for p,h,n in FILES},
                evidence={p.relative_to(T).as_posix():h for p,h in extras},
                selected=result,historical_only=old_rows)
def compare(candidate,rolemap):
    # Caller supplies scoped entries only; never match a bare filename across hosts.
    need(candidate==rolemap['selected'])
def main():
    r=cross()
    compare(dict(r['selected']),r)
    for row in r['historical_only']:
        bad=dict(r['selected'])
        bad[row['target']]=row['old']
        try:compare(bad,r)
        except ValueError:continue
        raise RuntimeError('stale code accepted')
    b=(json.dumps(r,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    path=D/'ROLES22.json'
    if '--write' in sys.argv:
        with path.open('xb') as f:f.write(b)
    need(path.read_bytes()==b)
    print('PC ONLY; counts', [n for p,h,n in FILES], 'stale substitutions rejected',len(r['historical_only']))
    print('ROLES22.json',digest(b))
if __name__=='__main__':main()
