"""Keep original transient arguments and returns. No changes to model or module globals."""
import measured_next as m
from measured_next import require,np,c,link,sys
from types import SimpleNamespace as NS
FILES=[
 [
  "cl436_womd_reader_implementation/s12/records/p12_29h/autobot_p12.py",
  "491c2e24c3e9db752ea0a43b7bd7742f17b64ae05486bab8bc7c12d9f9d5d365"
 ],
 [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/autobot_fit_h.py",
  "b0d6405338eaa225d6f9c94584ba22aad86311fba32730674b5ea5daf90e1a49"
 ],
 [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/original_math.py",
  "f1efcd2ee9fc85b5c9091179686e0a2f4e83ebb13fa5d6793b76116ea116e717"
 ],
 [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/autobot_actions_29i.py",
  "96b31e4d3e78b380c98e68c8386c9c937c91ac057f3bd6ab97263b5f962af2b0"
 ],
 [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/original_selection.py",
  "cf165c9e143ced55fa2ecada535bcbb35ab85309ac196a5f772e645bb8556bb2"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/autobot_i.py",
  "a6b853f4e3b3030055d6302f7638fe6a9cca3e8e608aa96d6511f68ab1d6682f"
 ]
]

def modules():
    for pair in FILES:m.source(pair)
    sys.path[:0]=list(dict.fromkeys(str((m.ROOT/p).parent) for p,h in FILES))
    import autobot_p12,autobot_fit_h,original_math,autobot_actions_29i,original_selection,autobot_i
    for mod,pair in zip((autobot_p12,autobot_fit_h,original_math,autobot_actions_29i,original_selection,autobot_i),FILES):
        m.source(pair,mod)
    return autobot_actions_29i,original_selection,autobot_i,autobot_p12.VIEWS

def replace(ns,**overrides):
    return NS(**dict(vars(ns),**overrides))

def retain(original):
    """Tap only the function values already passed to fit_actions. No new fit or menu score.
    Each seed starts at first_donor. Each outer ends at the selected CG score call.
    """
    capture=[]; temp=[]; common=[]
    sizes=(len(original.b.ALPHAS_B)*(len(original.b.LAM_C_B)+len(original.k.KAPPAS)),
           len(original.b.ALPHAS_B)*len(original.b.LAM_GATED_B)+1,
           len(original.b.ALPHAS_B)*len(original.k.KAPPAS)+1)
    donors=None
    def first(*args):
        nonlocal donors
        require(not temp and not common and len(capture)%5==0,'ab-boundary')
        donors=original.k.first_donor(*args)
        return donors
    def pick(*args):
        answer=original.k.pick_dhat(*args)
        temp.append(answer[0])
        return answer
    def joint(*args):
        answer=original.b.select_joint3(*args)
        common.append(answer)
        return answer
    def select(*args):
        answer=original.k.select_s(*args)
        require(len(common)==2 and len(temp)>0,'ab-menu-cache')
        # Retain exact original scores and picks of the two selected grid rows only.
        s=common[1]['parameter'];d=answer['parameter']
        for i,(sc,pick_) in enumerate(temp):
            temp[i]=((float(sc[s]),int(pick_[s])),(float(sc[d]),int(pick_[d])))
        return answer
    seen=[0,0,0]
    residual=last_n6=None
    def corr(*args):
        nonlocal residual
        if not seen[0]:residual=args[0]
        seen[0]+=1
        return original.q.corr_gain(*args)
    def n6(*args):
        nonlocal last_n6
        seen[2]+=1
        last_n6=original.k.n6_corr(*args)
        return last_n6
    def gate(*args):
        value=original.w.gate_score(*args)
        seen[1]+=1
        if seen[1]==sizes[1]:
            require(tuple(seen)==sizes and donors is not None and len(common)==2,'ab-selected-stage')
            capture.append(NS(donor=donors,menu=tuple(temp),g=value,n6=last_n6,
                              residual=residual,cg=common[0],s=common[1]))
            temp.clear();common.clear()
            seen[:]=[0,0,0]
        return value
    return replace(original,b=replace(original.b,select_joint3=joint),q=replace(original.q,corr_gain=corr),
                   w=replace(original.w,gate_score=gate),k=replace(original.k,n6_corr=n6,
                   select_s=select,first_donor=first,pick_dhat=pick)),capture

def moves(n):
    return NS(raw_mm=np.zeros((n,30,2)),move_mm=np.zeros((n,30,2)),
              act=np.zeros(n,bool),score=np.full(n,np.nan))

def choice_arm(n):
    return NS(**vars(moves(n)),source=np.full(n,-1),j=np.full(n,-1),actions=[None]*n,
              position=np.full(n,-1),executed_position=np.full(n,-1))

def put(dest,i,source,rows,spec,event,expected):
    if source is None:
        require(expected is None and (event is None or event==dict(score=None,pick=None,original_row=None,
                physical=None,on=False,displacement=None)),'ab-absent')
        return
    require(0<=source<len(rows) and event is not None,'ab-source')
    r=rows[source]
    score,j=expected
    require(np.isfinite(score) and score==event['score'] and event['pick']==j and 0<=j<len(r.positions)
            and event['original_row']==r.positions[j] and event['physical']==r.actions[j],'ab-score-row')
    on=bool(score>spec['tau'])
    require(on==event['on'] and np.array_equal(event['displacement'],r.delta[j] if on else np.zeros((30,2))),'ab-move')
    dest.raw_mm[i]=r.delta[j]
    dest.move_mm[i]=event['displacement']
    dest.act[i]=on
    dest.score[i]=score
    dest.source[i]=source;dest.j[i]=j;dest.actions[i]=r.actions[j]
    dest.position[i]=r.positions[j]
    if on:dest.executed_position[i]=r.positions[j]

def packet(cell,bank,rep,outer,trace,cap):
    j,a=outer.seed,outer.a
    tag,at,info=trace
    require((tag,at)==(c.TAGS[j],a) and len(info['rows'])==len(cell.live),'ab-trace')
    choices={new:info['selection'][old] for new,old in
             zip(('C','CG','S','N6','Sdonor'),('c','cg','s','n6','donor'))}
    require(choices['S'] is cap.s and choices['CG'] is cap.cg,'ab-same-choices')
    n=len(cell.keys);idx=np.array(cell.live)
    rows=cell.records[j]
    fold=np.array([r.fold for r in rows])
    keep=fold!=a
    require(all(outer.train[i]==dict(F0=bool(keep[i] and r.positions),N6=bool(keep[i] and r.positions))
                and outer.utility[i]==dict.fromkeys(('C','CG','S','S_donor','N6'),bool(keep[i]))
                for i,r in enumerate(rows)),'ab-support')
    cal=np.stack([h.cal for h in outer.windows])
    target=np.stack([y for _,_,y in bank])
    u=target-cal
    require(cap.residual.shape==(len(idx),30,2),'ab-dual')
    u[idx]=-1000.*cap.residual
    cg,h,direct=moves(n),moves(n),moves(n)
    S,D,T,R=[choice_arm(n) for _ in range(4)]
    S.prior_mm=np.zeros_like(u)
    nc,sc,ok=cap.n6
    origin=iter(cap.menu)
    for t,i in enumerate(cell.live):
        r=outer.arms[i];event=info['rows'][t]
        src=event['donor_position']
        require(event['position']==i and (int(cap.donor[i]) if cap.donor[i]>=0 else None)==src,'ab-source-index')
        own=next(origin);other=next(origin) if src is not None else (None,None)
        put(S,i,i,rows,choices['S'],event['own'],own[0])
        put(D,i,src,rows,choices['Sdonor'],event['donor'],other[1])
        put(T,i,src,rows,choices['S'],event['t_cross'],other[0])
        put(R,i,i if src is not None else None,rows,choices['Sdonor'],event['s_cross'],own[1] if src is not None else None)
        require(S.j[i]==r['pick'] and S.act[i]==r['s_on'] and np.array_equal(S.move_mm[i],r['s']),'ab-own')
        S.prior_mm[i]=r['ps']
        for name,prefix in (('CG','g'),('S','s')):
            spec=choices[name]
            require(c.ALPHAS.index(spec['alpha'])==r['r'+prefix] and
                    round(spec['lam']*10)==r['cg10' if name=='CG' else 's10'],'ab-grid')
        cg.raw_mm[i]=r['pg'];cg.act[i]=r['cg'];cg.score[i]=cap.g[t]
        if cg.act[i]:cg.move_mm[i]=r['pg']
        h.raw_mm[i]=-nc[t]*1000.;h.move_mm[i]=r['n6'];h.act[i]=r['nh']
        if ok[t]:h.score[i]=sc[t]
        for arm,choice in ((cg,'CG'),(h,'N6')):
            require(arm.act[i]==(np.isfinite(arm.score[i]) and arm.score[i]>choices[choice]['tau']),'ab-original-gate')
        direct.act[i]=True
        direct.move_mm[i]=direct.raw_mm[i]=event['direct_c']
    require(next(origin,None) is None,'ab-extra-menus')
    return NS(tag=tag,outer=a,fold=fold,axis=cell.keys,live=cell.live,x=rep['seeds'][j][1],
              speed=np.array(outer.speed),target_mm=target,train_idx=idx[keep[idx]],keep=keep,test=~keep,
              test_idx=idx[~keep[idx]],u_mm=u,cal_mm=cal,choices=choices,
              arms=dict(CG=cg,S=S,Sdonor=D,N6=h,C=direct),T=T,R=R)

def packets(cell,bank,rep,action,original):
    bound,evidence=retain(original)
    fitted=action.fit_actions(cell,bank,rep,bound)
    require(len(evidence)==len(fitted.blocks)==len(fitted.traces)==15,'ab-single-fit')
    for i,outer in enumerate(link.align(cell,bank,lambda *_:fitted.blocks)):
        yield packet(cell,bank,rep,outer,fitted.traces[i],evidence[i])
