"""Small synthetic contact between the once-only read, timer and original profile engine."""
import measured_next as m
from measured_next import c,w,link,np
from artificial_i import artificial
import json

def expect(key,got,want):
    print(key,'observed',got,'expected',want,flush=True)
    if got!=want:raise AssertionError(key)

class StandIn:
    cell='Wayformer'
    name='F0'
    calls=0
    def read_cell(self):
        self.calls+=1
        if self.calls!=1:raise ValueError('second-read')
        raw,v=artificial(w,live_each=1,shift=52)
        self.columns=v.columns
        self.keys=v.axis[:3]
        self.ids=v.pins[:3]
        return dict(raw,axis=self.keys,seeds=tuple((tag,rows[:3]) for tag,rows in raw['seeds']))
    @property
    def axis(self):return self.keys
    @property
    def pins(self):return self.ids

def hand_rows(src,bank):
    # New at the handoff to the profiled solve. No stand-in called by the live entry.
    groups=[]
    for j,seq in enumerate(src.cell.records):
        group=[]
        for i,r in enumerate(seq):
            x=np.zeros((30,2));x[:,0]=1.
            z=np.zeros_like(x)
            on=i!=2
            g=x.copy() if on else z.copy()
            target=bank[i][2]
            u=np.full_like(x,2.+j);u[:,0]=float(1+i)
            cal=target-u
            u=target-cal
            sc=float(np.hypot(*x.T).mean()-np.hypot(*(x-r.delta[0]).T).mean())
            row=link.blocks.Row(j,r.key,r.fold,9,on,False,0,0,10,10,x,x,sc,0,False,
                                z,z,g,g,0.,g,z,z,u)
            group.append(c.NS(row=row,loss={'B':link.loss(u-g),'V':link.loss(u-g)}))
        groups.append(tuple(group))
    return c.NS(held=tuple(groups),rows=tuple(v.row for g in groups for v in g))

if __name__=='__main__':
    origin=StandIn()
    take=m.only_once(origin)
    report={}
    try:result=m._job(take,hand_rows,report)
    finally:print('METER',json.dumps(report,allow_nan=False),flush=True)
    expect('reads',origin.calls,1)
    try:take()
    except ValueError as exc:expect('refuse second call',str(exc),'consumed')
    else:expect('second read',True,False)
    expect('worlds',tuple(result),('AB','none','A','B'))
    expect('missing world',tuple(result)==('AB','none','A'),False)
    draws=link.paired_h.schedule(3)
    for label,(_,out) in result.items():
        point,pv,all_draws,left,stats,br=out.profiled
        expect(label+' retained draws',len(all_draws),2000)
        expect(label+' paired',len(out.fixed.paired),2000)
        expect(label+' point',point.denominator,9)
        expect(label+' undefined',stats['undefined'],0)
        expect(label+' missing',stats['missing_draw'],0)
        expect(label+' certificates',sum(stats['routes'].values())>0,True)
        expect(label+' primary',all(t[1]==t[2]+t[3] and t[4]==t[5]+t[6] for t in left),True)
        expect(label+' original counts',all(
            d.denominator==9 and all(p.mass==int((sel==2).sum() if p.key[-1]=='off' else (sel!=2).sum())
                                    for p in d.parts)
            for d,sel in zip(all_draws,draws)),True)
        expect(label+' wrong mass',all_draws[0].denominator==8,False)
        expect(label+' fresh draw fit',len({p.point_weights[0][0] for d in all_draws for p in d.parts
                                      if p.key[-1]=='on' and p.mass})>1,True)
        expect(label+' fixed has no contrast',all(np.array_equal(r[:,0],r[:,1]) for r in out.fixed.paired),True)
        expect(label+' endpoint',len(br)==7 and all(lo<=hi and len(idx)==60 and n==61
                                                  for lo,hi,positive,idx,n in br.values()),True)
        expect(label+' wrong fixed profile count',br['two'][-1]==60,False)
        print(label,'diagnostic',stats['routes'],'over_draw',stats['over_draw'])
    # New solver boundary diagnostic only. Observe errors against exact toy optima;
    # do not define any unapproved tolerance for general nearest-minimizer claims.
    y=np.zeros((2,30,2));y[:,:,0]=2.;y[:,:,1]=1.
    X=np.zeros((2,30,2,2));X[:,:,0,:]=1.
    candidate=c.weights_i.solve(y,X,np.zeros(2))
    print('duplicated columns observed',repr(candidate.tolist()),'expected nearest [1,1], analytical target; inspection only')
    print('RESULT: PASS')
