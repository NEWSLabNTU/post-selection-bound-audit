from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fixtures import *
def match(name,got,want,expect=True):
    x,y=np.ascontiguousarray(got),np.ascontiguousarray(want)
    same=x.shape==y.shape and x.dtype==y.dtype and x.tobytes()==y.tobytes()
    say(name,'n',x.shape,'observed',digest(x),'expected',digest(y),'equal',same,'expected equal',expect)
    if same!=expect:
        diff=np.flatnonzero(x.view(np.uint8).reshape(-1)!=y.view(np.uint8).reshape(-1))
        say('first differing bytes',diff[:10])
        raise AssertionError(name)
def run():
    bind(['base.py','fixtures.py','check38.py','plan38.md','records/fit.tsv'])
    z=make()
    d=z.d
    say('input',digest(z.X),digest(z.E),'n',d.n,'repl',d.repl.sum(),'unborrowable',(d.repl & (z.donor<0)).sum())
    # Complete the new run BEFORE calling the legacy entry. Never seed the new path from its outputs.
    c=Cross(z)
    o=zero_path(c)
    old,dbg=original(z)
    match('calibration',c.cal,old.calibration)
    for a in range(5):
        for al in K9.ALPHAS:match(('ridge',a,al),c.pred[a,al][d.repl],dbg['BASEB'][al][a][d.repl])
    for b,name in enumerate(OLD):
        mask=old.acted[name]
        ix=np.full(d.n,-1,dtype=np.int64)
        action=np.zeros_like(z.Y0)
        for a,fold in enumerate(old.per_fold[name]):
            ch=fold['chosen']
            for field in ['alpha','lam','grid','tau','U','rate','acted','S_size']:
                match((name,a,field),o.chosen[a][b][field],ch[field])
            for i in np.flatnonzero((d.fold==a)&d.repl):
                pred=ch['lam']*dbg['BASEB'][ch['alpha']][a][i]
                if b==1:action[i]=-pred
                else:
                    src=i if b==0 else z.donor[i]
                    if src<0:continue
                    y=z.acts[src]['Y']
                    k=z.acts[src]['kind']
                    sc=P.dhat(y,int(np.flatnonzero(k==C.A_S0)[0]),pred)[k==C.A_REP]
                    ix[i]=int(np.argmax(sc))
                    action[i]=y[k==C.A_REP][ix[i]]-y[k==C.A_S0][0]
        match(name+' pregate winner',o.idx[b],ix)
        match(name+' pregate displacement',o.action[b],action)
        if b!=1:match(name+' executed index',np.where(o.act[b],o.idx[b],-1),old.s_choice if b==0 else old.donor_choice)
        match(name+' executed displacement',np.where(o.act[b,:,None,None],o.action[b],0.),np.where(mask[:,None,None],action,0.))
        match(name+' act',o.act[b],mask)
        match(name+' gain',o.gain[b],old.increments[name])
        say(name,'acted',mask.sum(),'expected',o.act[b].sum())
        probe=o.gain[b].copy()
        probe.view(np.uint64)[0]^=np.uint64(1)
        match(name+' negative one gain bit',probe,old.increments[name],False)
    say('38 PASS','peak bytes',peak())
if __name__=='__main__':run()
