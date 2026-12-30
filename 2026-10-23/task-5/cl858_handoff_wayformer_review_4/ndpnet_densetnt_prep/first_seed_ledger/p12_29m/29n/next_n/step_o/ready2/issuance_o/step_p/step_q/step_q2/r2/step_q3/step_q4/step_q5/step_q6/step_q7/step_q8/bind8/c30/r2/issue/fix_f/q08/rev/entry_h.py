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
  "2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71"
 ],
 [
  "cl1329_keyan11/primary_29a/block_29g/blocks_29g.py",
  "f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"
 ],
 [
  "cl1329_keyan11/primary_29a/block_29g/reduce_29g.py",
  "596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa"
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
  "27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"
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
