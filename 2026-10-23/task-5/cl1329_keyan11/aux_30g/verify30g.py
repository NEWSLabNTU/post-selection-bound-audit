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
    ck(p.name+' bound',hashlib.sha256(b).hexdigest()==h,True)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "8511": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/bridge_q5.py",
  "7cf7d4777c28f25a28c0b111eeea27ac6bf22680d17d43355093043df948fad3"
 ],
 "8521": [
  "cl1329_keyan11/range_a04_28d_distance/history_d1.py",
  "7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281"
 ],
 "8522": [
  "cl1329_keyan11/range_a04_28d_distance/summary_d1.py",
  "98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36"
 ],
 "8523": [
  "cl1329_keyan11/range_a04_28e/counts_e.py",
  "b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb"
 ],
 "8524": [
  "cl1329_keyan11/range_a04_28h/route_h.py",
  "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"
 ],
 "8530": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/check_cell_q.py",
  "120ae3060f65f40ff349d9ee3589ce802cb2e0f3f8c03ad17ac359956429afc1"
 ],
 "8543": [
  "cl1329_keyan11/range_a04_28h/adapt_h.py",
  "1694b8566fda7dbf14e332a495cb9397dcc681945098aa8abecc73971bb3a206"
 ],
 "8548": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/bind_q7.py",
  "fef8a907d03e51ee61a4299891c77f603e5d85fc422861e83160c2c43dd72298"
 ],
 "9049": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/records/sources.txt",
  "e9ea918e6aa46fc7432531e49d8a693ddea5d5743c3e5d67caeaf1e838525705"
 ],
 "9050": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/records/sources.txt",
  "8f2365d56f32a82841a283db92665d436c19cee8a6bfa3cfbbde9d37888c9988"
 ],
 "9053": [
  "cl1329_keyan11/aux_30g/request_ab_g.py",
  "fadd6c13ecf0049648b611ef490108b6e20ad789514f22bbd6a7fbe83fd0be84"
 ],
 "9054": [
  "cl1329_keyan11/aux_30g/request_nd_g.py",
  "00174cb57b77100dde3c7ae078a802110b43f0e370a5152506207c45e8ae2149"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from dataclasses import replace
from copy import deepcopy
from runpy import run_path
import sys, subprocess

SHARED=[8548,9049,8511,9050,8521,8522,8523,8524,8530,8543]
CASES={'ab':(9053,'AutoBot','F0'), 'nd':(9054,'NDPNet','F0-29')}

def bundle(tag, idx):
    archive=D/('A04_'+tag+'_30G.zip')
    # Relative ordinary source paths only. The two original software manifests
    # are part of their modules' binding, never an instruction to open entries.
    names={}
    for i in SHARED+[idx]:
        path,pin=ref[str(i)]
        ck(tag+' relative path',not Path(path).is_absolute() and '..' not in Path(path).parts,True)
        b=(T/path).read_bytes()
        ck(tag+' member '+str(i),hashlib.sha256(b).hexdigest(),pin)
        names[path]=(b,pin)
    ck(tag+' count',len(names),11)
    ck(tag+' exclusive zip',archive.exists(),False)
    with ZipFile(archive,'x') as z:
        for path,(b,pin) in names.items():
            info=ZipInfo(path,(2026,12,30,0,0,0))
            z.writestr(info,b,compress_type=ZIP_DEFLATED)
    root=R/('artificial_'+tag)
    ck(tag+' exclusive test directory',root.exists(),False)
    with ZipFile(archive,'r') as z:
        ck(tag+' members and order',z.namelist(),list(names))
        ck(tag+' extra file rejected',z.namelist()+['extra.py']==list(names),False)
        for name,(b,pin) in names.items():
            data=z.read(name)
            ck(tag+' packed '+Path(name).name,hashlib.sha256(data).hexdigest(),pin)
            dst=root/name
            dst.parent.mkdir(parents=True,exist_ok=True)
            with dst.open('xb') as f:
                f.write(data)
            ck(tag+' unpacked '+Path(name).name,hashlib.sha256(dst.read_bytes()).hexdigest(),pin)
    print('bundle',tag,hashlib.sha256(archive.read_bytes()).hexdigest(),archive.stat().st_size,flush=True)
    return root

def denial(tag,expected,fn):
    try:
        fn()
    except ValueError as e:
        ck(tag,str(e),expected)
    else:
        ck(tag,'accepted',expected)

def exercise(tag):
    idx,model,view=CASES[tag]
    api=run_path(ref[str(idx)][0])
    ck(tag+' cell',api['CELL'],('WOMD',model,view))
    r=api['software']()._modules('intake')[24]
    recv=api['receive']
    target=r.Scope('WOMD',model,'@artificial',view,'@order','@pre')
    source=replace(target)
    proof=r.Proof(True,True,True,True,True,True,True)
    axes=('le14','15-31','gt31','32-44','45-64','65+')
    states=('all','eligible','no','unknown')
    bands=('[0,0.5)','[0.5,5)','[5,inf)','missing')
    # Explicit test counts. All = eligible + no + unknown; parent = three children.
    unit=[[6,9,12,15],[1,2,3,4],[2,3,4,5],[3,4,5,6]]
    cube=[[[v*k for v in row] for row in unit] for k in (1,2,12,3,4,5)]
    table=dict(objects=axes,status=states,speed_mps=bands,models={model:cube})
    expected={'count.'+a+'.'+s:col for a,row in zip(axes,cube) for s,col in zip(states,row)}
    offers=tuple(r.Offer(source,'A32','models.'+model+'.'+a+'.'+s,r.SPEED+'|'+a+'|'+s,
                  '@synthetic_'+str(i)+'_'+str(j),True,proof)
                 for i,a in enumerate(axes) for j,s in enumerate(states))
    def use(t=table, *, os=offers, p=proof, a=target, b=source, **options):
        return recv(a,b,p,os,table1=t,**options)
    q,v=use()
    ck(tag+' vectors equal',v==expected,True)
    ck(tag+' named groups',q.reuse,tuple(sorted(expected)))
    ck(tag+' historical gap retained',(len(q.missing),q.complete,len(q.new),q.unchecked_reuse),(120,False,0,()))
    a,b=use(None,reused=expected)
    ck(tag+' pre-projected route same',(q==a,v==b),(True,True))
    x,y=use(None)
    ck(tag+' no payload', (len(x.unchecked_reuse),len(y),x.complete),(24,0,False))
    x,y=use(p=replace(proof,legal_basis=False))
    ck(tag+' all alone',y=={k:v for k,v in expected.items() if k.endswith('.all')},True)
    ck(tag+' legal gate',(len(y),len(x.reuse)),(6,6))
    x,y=use(p=replace(proof,anchor_source=False))
    ck(tag+' anchor gate',(len(y),len(x.reuse)),(0,0))
    x,y=use(os=(replace(offers[0],receipt=False),)+offers[1:])
    ck(tag+' receipt withheld',(len(y),'count.le14.all' in y),(23,False))
    other='AutoBot' if model=='NDPNet' else 'NDPNet'
    denial(tag+' target','cell',lambda:use(a=replace(target,model=other)))
    denial(tag+' order','source-scope',lambda:use(b=replace(source,order='@permuted')))
    denial(tag+' common','table-only',lambda:use(dict(table,common=[])))
    denial(tag+' model','single-model',lambda:use(dict(table,models={other:cube})))
    for key in ('objects','status','speed_mps'):
        bad=dict(table)
        bad[key]=table[key][::-1]
        denial(tag+' '+key,'header-'+key,lambda:use(bad))
    for k,x,err in ((0,True,'window-count'),(2,73,'children'),(0,7,'status-split')):
        bad=deepcopy(table)
        bad['models'][model][k][0][0]=x
        denial(tag+' '+err,err,lambda:use(bad))
    denial(tag+' duplicate','one-projection',lambda:use(reused={'count.le14.all':cube[0][0]}))
    denial(tag+' independent','independent-contract',lambda:use(intake=()))
    ck(tag+' inputs preserved',table['models'][model]==cube and cube[0]==unit,True)
    print('tested',tag,'synthetic projection only',flush=True)

if __name__=='__main__':
    if len(sys.argv)==2:
        exercise(sys.argv[1])
    else:
        ck('test root',Path.cwd(),D)
        for tag,(idx,model,view) in CASES.items():
            root=bundle(tag,idx)
            proc=subprocess.run([sys.executable,'-I','-B','-X','utf8',str(Path(__file__).resolve()),tag],cwd=root)
            ck('isolated '+tag+' exit',proc.returncode,0)
        print('RESULT: PASS')
