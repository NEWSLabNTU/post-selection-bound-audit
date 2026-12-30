from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cg_n import CG,GS,Model,freeze,cg,pick,metric,same_output,verify_shared,decision
from core_n import np,S,j
from fixture_n import check,reject,fresh,old

def test():
    W,A,B,Y=fresh()
    a=A[S[0]]
    x=a['S0'][0]
    c=a['C_med'][0]
    wid=W[0]['window_id']
    mod=Model('SYNTH-S',1.,0.,0,0)
    op=Model('SYNTH-D',.5,0.,0,1)
    z=Model('SYNTH-S',1.,0.,1,0)
    E={mod.ridge:x,op.ridge:x}
    cand=[(z,9.),(mod,1.),(op,2.)]
    def fit(table,omit=False):
        return freeze(wid,x,c,E,True,mod,True,table,0.,omit=omit)
    arms=fit(cand)
    check('unrestricted winner',pick(cand,0.),z)
    check('separate selection',arms[CG].model,op)
    check('tie',pick([(z,2.),(op,2.)],0.),op)
    check('wrong overwrite',same_output(arms[CG],cg(CG,mod,wid,x,c,x,True)),False)
    check('zero restriction',same_output(arms[CG],fit(cand[1:])[CG]),True)
    check('independent zero correction',same_output(arms[CG],decision('corr',op,wid,x,c,.5,True,old.xy(-.5))),True)
    check('only legal -lambda e',arms[GS].value.tobytes()==(old.xy(0)-(x-c)).tobytes(),True)
    check('same flags',arms[GS].acted,True)
    reject('wrong sign',lambda:verify_shared(cg(GS,mod,wid,x,c,-x,True),mod,x,c,x,True,True),'S binding')
    high=Model(mod.ridge,1.,1.,0,0)
    eq=cg(GS,high,wid,x,c,x,True)
    check('equal gate',(eq.acted,eq.value.tobytes()==c.tobytes()),(False,True))
    reject('foreign gate',lambda:verify_shared(eq,mod,x,c,x,True,True),'S binding')
    reject('implication',lambda:verify_shared(eq,high,x,c,x,True,True),'S implication')
    reject('pending decision',lambda:fit(None),'owner pending')
    check('omission list',list(fit(None,True)),[GS])
    check('no swap',tuple(d.acted for d in freeze(wid,x,c,E,False,mod,False,cand,0.).values()),(False,False))
    for pack,want in zip(j.PACKINGS,[0.,125.]):
        b=B[pack][S[0]]
        out=metric(arms[CG],b.windows[0],b.predictions[0],Y.y[0],pack=='formal')
        check('shift '+pack,out['top1_ade_mm'],want)
    check('prelabel only',Y.opens,0)
    print('RESULT: PASS')
if __name__=='__main__':test()
