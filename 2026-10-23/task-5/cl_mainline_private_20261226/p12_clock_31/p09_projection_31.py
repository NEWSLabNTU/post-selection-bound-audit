"""P09 local causal check of two existing projection lines only. No fitting, execution or store."""
import sys,types,hashlib,io,json,textwrap
from pathlib import Path
import numpy as np
q=Path('cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o')
patch=Path('cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/swf/g/h/i/projection_ready_index_oi_30n01.patch')
prod=Path('wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/frozen/cl162v12/cl162/features_v1.py')
def check(s,x,y):
    print(s,'observed',x,'expected',y)
    assert x==y
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
    ex=q/'exercise.py'
    check('synthetic input',sha(ex.read_bytes()),'775c939ecc3972348c850d3c472a8363626c198d0470cd6b064ed9f60501ecae')
    check('producer',sha(prod.read_bytes()),'7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af')
    check('fix',sha(patch.read_bytes()),'559b864271cb1afa0fbd927e549eee1eea673d36286dba825c1729fadc216197')
    g={'__name__':'fixture_only','__file__':str(ex)}
    exec(compile(ex.read_bytes(),str(ex),'exec'),g)
    o=g['O']=g['mod']('origin_ready')
    e=g['E']=g['mod']('cg_single')
    old=g['mod']('projection_ready')
    pf=(q/'projection_ready.py').read_text(encoding='utf8')
    patchlines=patch.read_text(encoding='utf8').splitlines()
    diffs=[v[1:] for v in patchlines if v.startswith(('- ','+ '))]
    check('modified lines',len(diffs),4)
    for k in (0,2):
        check('anchor '+str(k),pf.count(diffs[k]),1)
        pf=pf.replace(diffs[k],diffs[k+1])
    fix=types.ModuleType('projection_candidate')
    exec(compile(pf,'projection_candidate','exec'),vars(fix))
    src=prod.read_text(encoding='utf8').splitlines()
    first=g['fixture'](o.SEEDS[0],None)
    oldrows=old.project(e,first[0],first[2])
    check('old fabricated three-column baseline',len(oldrows),10)
    boxes=[]
    for widx in range(9):
        ns={'np':np,'K':31,'L':2,'widx':widx,'n':62,'off':0,'idx_oi':np.empty((62,4),dtype=np.int32)}
        exec(textwrap.dedent('\n'.join(src[223:225])),ns)
        ns['ft']={'o':ns['o_idx'],'i':ns['i_idx'],'r_i':np.array([33,32])}
        exec(textwrap.dedent(src[370]),ns)
        boxes.append(ns['idx_oi'])
    idx=np.vstack(boxes)
    check('K31 9 replaceable windows, rank reverses native candidate order',(idx.shape,str(idx.dtype),idx[0].tolist()),((558,4),'int32',[0,1,0,33]))
    def project(module,bad=False):
        inp,_,p=g['fixture'](o.SEEDS[0],None)
        a=idx.copy()
        if bad:a[[0,1]]=a[[1,0]]
        doc=p.docs
        f='index_oi.npy'
        doc[f]=g['npb'](a)
        h=inp['shared']['members'][f]=sha(doc[f])
        man=json.loads(doc['manifest'])
        man[f]=dict(sha256=h,bytes=len(doc[f]),shape=[558,4],dtype='int32')
        doc['manifest']=g['enc'](man)
        inp['shared']['common']['features']=sha(doc['manifest'])
        try:out=module.project(e,inp,p)
        except o.Stop as err:return str(err),p.s0n,p.store_n
        return out,p.s0n,p.store_n
    check('old project with production format, rejection before s0 and dev',project(old),('index dimensions',0,0))
    rows,n,d=project(fix)
    check('fixed project S0 count and dev access',(n,d),(10,0))
    check('unchanged keys, contexts, candidates, legal replacement order',sum(all(getattr(r,k)==getattr(b,k) for k in ('key','context','candidates','replacements')) for r,b in zip(rows,oldrows)),10)
    check('replacements',sum(len(r.replacements) for r in rows),558)
    check('swapped two actions still rejected',project(fix,True)[0],'feature order')
if __name__=='__main__':
    from contextlib import redirect_stdout,redirect_stderr
    import traceback
    with (Path(__file__).parent/'records'/'p09_projection_31.txt').open('x',encoding='utf8') as f,redirect_stdout(f),redirect_stderr(f):
        try:main()
        except Exception:
            traceback.print_exc()
            raise

