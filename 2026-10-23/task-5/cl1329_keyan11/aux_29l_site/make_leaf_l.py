from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "3904": [
  "cl1329_keyan11/aux_29l_site/bind_abwf_l.py",
  "ae370bc55c267a6de277f73e2d237b0273152fd7230a96ef8b479ca6e1ed4950"
 ],
 "3905": [
  "cl1329_keyan11/aux_29l_site/verify_abwf_l.py",
  "799492d77e19f7ae3ef0e6d0a55134025610d13c47194042482357007759745b"
 ],
 "3906": [
  "cl1329_keyan11/aux_29l_site/PLAN_ABWF_PC.md",
  "232da984b992628cd2211ad64dfde16eab2543f53756649cf0c8e2c1196fca4a"
 ],
 "3909": [
  "cl1329_keyan11/aux_29l_site/records/verify_abwf_l.txt",
  "2dfb2d4a04136becb91361bcbf7680e6b4dbd51f6fde6367e643584537fefe52"
 ],
 "3911": [
  "cl1329_keyan11/aux_29l_site/records/raw_abwf_leaf.txt",
  "72ec3b429ad74deed45100845568209239da15fd1e508db9f4a4437a8a8da75e"
 ],
 "3912": [
  "cl1329_keyan11/aux_29l_site/leaf/WHY_LEAF.md",
  "aec1a04469d515840cefdfc588cc9b57398eae49261f3dd7623af7a09abf870b"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import difflib
for i in ref:raw(i)
src=(D/'verify_abwf_l.py').read_bytes()
start=b'D=Path(__file__).resolve().parent'
loop=b'    constants=[n.value for n in ast.walk(tree) if isinstance(n,ast.Constant) and type(n.value) is str]'
for token in (start,loop):ck('one edit point',src.count(token),1)
lf=b'\r\n' if b'\r\n' in src else b'\n'
new=src.replace(start,start+b'.parent').replace(loop,loop+lf+
    b"    constants=[x[len('records/'):] if x.startswith('records/') and x.endswith('.json') else x for x in constants]")
ck('reversible',new.replace(start+b'.parent',start).replace(lf+
    b"    constants=[x[len('records/'):] if x.startswith('records/') and x.endswith('.json') else x for x in constants]",b'')==src,True)
delta=b''.join(difflib.diff_bytes(difflib.unified_diff,src.splitlines(True),new.splitlines(True),
    fromfile=b'verify_abwf_l.py',tofile=b'leaf/verify_leaf_l.py'))
print(delta.decode('utf-8'))
(R/'leaf').mkdir()
for p,x in ((D/'leaf/verify_leaf_l.py',new),(R/'leaf/parser.diff',delta)):
    with p.open('xb') as f:f.write(x)
    ck('write '+p.name,p.read_bytes()==x,True)
    print('SHA',p.name,hashlib.sha256(p.read_bytes()).hexdigest())
print('RESULT: PASS')
