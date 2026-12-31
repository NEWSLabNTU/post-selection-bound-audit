"""29H. One job per process, no CLI data inputs. Paths for source loading only.
read_cell() -> contract in memory. generate(cell,world) -> one shared bank.
refit(cell,bank) -> OOF rows, shared windows, per-fold traces and student errors.
Only the reduced job is wired to this executable.
"""
import os,sys,json,hashlib
from pathlib import Path
for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS','OMP_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    if os.environ.get(name)!='1':raise RuntimeError('thread configuration')
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
SOURCES=[
 [
  "cl1329_keyan11/primary_29a/p12_29h/band_k.py",
  "b0dfe0138f426ceeb6ad84956f5853c6997554f21cbcd0c4ddd83da630872659"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/bound30p.py",
  "4b6a35de5948c7ac9323f05a3e93cc390c7331ce993b5fc394d1dee2a71043f2"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/paired_pool.py",
  "bb97fbd8f32572d2bc785a7bc6027c6ce909dba6cc8e911c00e06c3a01523dd1"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/parts_30p.py",
  "96f49eab8a6d5aa3e13f3071b89914b647bf9dbc0711a824b2a31ad5a9f54415"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/pool_parts.py",
  "f684b3a5b383d44fd2d9b5baa319b4e7adc4232f4d13b2f46ca0ced004f701e2"
 ],
 [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py",
  "6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"
 ],
 [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ],
 [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/student28c.py",
  "e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca"
 ],
 [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/sample28c.py",
  "19e13011b500fe07774a45f125cb255634926594034ce9306aad220d5c6f2365"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_bridge.py",
  "d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"
 ],
 [
  "cl1329_keyan11/primary_29a/shared/shared_target.py",
  "1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361"
 ],
 [
  "cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py",
  "76d30b76a7593dbb38bc03bac84b554d1e018d870929d15250cad2ccfc352555"
 ],
 [
  "cl1329_keyan11/primary_29a/block_29g/blocks_29g.py",
  "f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"
 ],
 [
  "cl1329_keyan11/primary_29a/block_29g/reduce_29g.py",
  "b283eaf49b70d0a3200b73e97508e983181b5f8fad5af0b8c96e55ab1beea85f"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/intake_h.py",
  "6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "1d7ddbdaf938093ba6acc0580556bd55c11bb58c2155b015b816c8f1740b4fe4"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/r4/reduced_h.py",
  "6904fd4f76ad5d0f93dd4dd6e10ae1624941a16e573771655640bc69ea492b3d"
 ]
]
def check_sources():
    for path,digest in SOURCES:
        p=ROOT/path
        if hashlib.sha256(p.read_bytes()).hexdigest()!=digest:
            raise RuntimeError('source-identity '+p.name)
        if p.stem in sys.modules and Path(sys.modules[p.stem].__file__).resolve()!=p:
            raise RuntimeError('module-origin '+p.name)

check_sources()
sys.path[:0]=list(dict.fromkeys(str((ROOT/p).parent) for p,h in SOURCES))
sys.path.insert(0,str(HERE))
import numpy as np
import meter_h, intake_h, paired_h, reduced_h
from plane_29d import require as need
check_sources()

def bind(cell,bank,rows,links):
    n=len(cell.live)
    need(len(links)==3 and len(rows)==3*n,'three-seeds')
    for j,linked in enumerate(links):
        need(len(linked)==n,'three-support')
        for k,(i,w) in enumerate(zip(cell.live,linked)):
            r=rows[j*n+k]
            key,pin,y=bank[i]
            src=cell.records[j][i]
            need((r.seed,r.scene,r.fold,w.key,w.fold,w.anchor)==(j,key,src.fold,key,src.fold,pin),'link')
            need(w.target is y and not y.flags.writeable and np.array_equal(y-w.cal,w.u)
                 and np.array_equal(w.u,r.u),'target')
            need(w.actions==src.actions and np.array_equal(w.delta,src.delta),'menu')
            need(type(r.pick) is int and 0<=r.pick<len(src.delta),'winner')
            sc=np.hypot(*r.ps.T).mean()-np.hypot(*(r.ps-src.delta).transpose(2,0,1)).mean(1)
            need(r.pick==int(np.argmax(sc)) and float(sc[r.pick])==r.score,'score')
            need(np.array_equal(r.s,src.delta[r.pick] if r.s_on else np.zeros_like(r.s)),'executed')
            need(r.speed==rows[k].speed,'speed-pair')

def groups(rows,errors):
    n=len(rows)//3
    need(errors.shape==(3,n,6) and np.isfinite(errors).all(),'errors')
    result={}
    for name,hi in (('low',False),('high',True)):
        mask=np.array([(r.speed>=3)==hi for r in rows[:n]])
        if not mask.any():
            result[name]=None
            continue
        subset=errors[:,mask]
        def sums(e):
            b,v,j,f,m0,mp=e.mean(0)
            return (None if m0<=0 else 1-mp/m0,None if b<=v else (b-j)/(b-v),j-v,f-v)
        result[name]=[sums(e) for e in subset]+[sums(subset.mean(0))]
    return result

def run(read_cell,generate,refit,world,report):
    """In-process composition only. report remains available on a failed stage.
    Returns in-memory details to the authorized caller, never a serialized ledger.
    """
    m=meter_h.Meter()
    try:
        with m.measure(report):
            with m.stage('read'):
                cell=intake_h.project(read_cell())
            with m.stage('generate'):
                bank=intake_h.shared(cell,world,generate)
            with m.stage('refit'):
                rows,links,trace,errors=refit(cell,bank)
                bind(cell,bank,rows,links)
                metrics=groups(rows,errors)
            with m.stage('resample'):
                indices=paired_h.schedule(len(cell.keys))
                out=paired_h.paired(cell,rows,indices)
            return cell,bank,rows,links,trace,errors,metrics,indices,out
    except Exception as exc:
        report['failure_class']=type(exc).__name__
        raise

def reduced(report):
    return run(reduced_h.read,reduced_h.generate,reduced_h.train,'both',report)

if __name__=='__main__':
    if len(sys.argv)!=1:raise SystemExit('no input arguments')
    report={}
    try:
        answer=reduced(report)
        print('reduced synthetic only; draws',answer[-1][4]['draws'])
    finally:
        print(json.dumps(report,sort_keys=True,allow_nan=False))
