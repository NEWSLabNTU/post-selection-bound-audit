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
 "3800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_main_29.json",
  "6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"
 ],
 "5100": [
  "cl_mainline_coord_resume_20261226/takeover/ORDER_SEPARATE_CELLS_29C.md",
  "017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0"
 ],
 "5112": [
  "cl_mainline_coord_resume_20261226/takeover/ORDER_ONCE_BY_KEEPER_29B.md",
  "54e9b44a93937cf22cbba703cef9ec8949596344bbc64d291f1da54c77557647"
 ],
 "5114": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_aux_29l.json",
  "6e26bd29e13ba275e853521550eb6cdafb2dfff7461a13347aebe4d4432e14df"
 ],
 "5117": [
  "cl1329_keyan11/aux_nd_28k_pass/HANDOFF_ONE_PASS_K.md",
  "174de5cf03d9abcbec5c83a5b077b5554be10ee0222b1678413ad44925d6f483"
 ],
 "5119": [
  "cl1329_keyan11/aux_nd_28k/HANDOFF_AUX_K.md",
  "bdee24b47dde9b3a257b2e7ed512529ae139b55e8fdceaacc21a0db0fb3744ec"
 ],
 "5121": [
  "cl_mainline_coord_resume_20261226/takeover/aux_ratio_29b/ratio29.py",
  "35465665c28881e8ad9c2d6765aa79ae796e5289b485e5e818e582c127e9f03a"
 ],
 "5122": [
  "cl_mainline_coord_resume_20261226/takeover/aux_ratio_29b/records/synthetic29.txt",
  "3581e30f6f44fb8863fbddc95973194844fb4e06d9640c41221d9b4b1934f6ed"
 ],
 "5123": [
  "cl1329_keyan11/aux_nd_28k_pass/one_pass_k.py",
  "fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c"
 ],
 "5124": [
  "cl1329_keyan11/aux_nd_28k/cell_k.py",
  "3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea"
 ],
 "5125": [
  "cl1329_keyan11/aux_nd_28j/cells_j.py",
  "8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"
 ],
 "5126": [
  "cl1329_keyan11/four_tables_28g/cells_g.py",
  "e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"
 ],
 "5127": [
  "cl1329_keyan11/b2_1226/b2_item4b_01.py",
  "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast
for key in ref:
    i=int(key)
    lines=raw(i)
    if i in (5123,5124,5125,5126,5127,5121):
        tree=ast.parse('\n'.join(lines))
        print(i,'definitions',[(n.name,n.lineno,n.end_lineno) for n in tree.body if isinstance(n,(ast.FunctionDef,ast.ClassDef))])
        print(i,'imports',[a.name for n in tree.body if isinstance(n,ast.Import) for a in n.names]+[n.module for n in tree.body if isinstance(n,ast.ImportFrom)])
print('RESULT: PASS')
