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

class ArmPackets:
    """In the CL436 holder only. Attach the verified Products triple to the original
    hook for each seed. No loader, writer or second execution of score_ext here.
    """
    def __init__(self,ports,ids,products,eng):
        self.p=ports
        self.ids,self.eng=ids,eng
        self.seeds=tuple(m.s4.common.SEEDS)
        require(set(products)==set(self.seeds)=={int('202610'+t) for t in c.TAGS},'ab-products')
        self.first=dict(products)
        # Same verified SEED_AGGREGATES used by 28G cells_g.raw_gate, before pop().
        self.passed=tuple(self.first[s][2]['gate']['pass'] for s in self.seeds)
        require(all(type(x) is bool for x in self.passed) and any(self.passed),'ab-first-gates')
        self.hook=ports.arms.ArmsHook(observe=self.observe)
        self.records=[{} for _ in self.seeds]
        self.traces={}
        self.cells=[]
        self.draw=c.stu.bank(36+60+1)
        self.j=0
        self.stage='attach'

    def attach(self,ctx):
        """Call at the holder's existing ctx handoff before each seed. Return the same hook."""
        require(self.stage=='attach' and self.j<3 and ctx['seed']==self.seeds[self.j],'ab-seed')
        keys=tuple(ctx['final'])
        require(keys and len(set(keys))==len(keys) and
                list(keys)==self.first[ctx['seed']][1]['ids'] and
                np.array_equal(ctx['D'].M[:len(self.ids)],self.ids),'ab-axis')
        # Exact current holder buffer, never Y0 - (Y0 - y) or a simulated anchor.
        y=np.stack([ctx['truth'][key] for key in keys]).astype(np.float64,copy=False)
        require(y.shape==(len(keys),30,2) and np.isfinite(y).all(),'ab-target')
        if not self.j:
            self.cell=NS(name='AutoBot',keys=keys,records=[])
            self.bank=tuple((key,key,np.frombuffer((1000.*v).tobytes(),dtype=np.float64).reshape(30,2))
                            for key,v in zip(keys,y))
            self.target=np.stack([r[2] for r in self.bank])
        require(keys==self.cell.keys and np.array_equal(1000.*y,self.target),'ab-same-target')
        self.y=y
        self.stage='arm_inputs'
        return self.hook

    def inputs(self,seed,dev,features,native,native_residual,menus,donor,draws):
        n=dev.n
        live=tuple(map(int,np.flatnonzero(dev.repl)))
        axis=tuple((key,int(f),bool(on)) for key,f,on in zip(dev.window_id,dev.fold,dev.repl))
        if not self.j:
            self.axis=axis
            self.cell.live=live
        require(n==len(self.cell.keys) and tuple(dev.window_id)==self.cell.keys and self.axis==axis
                and self.cell.live==live and live and set(menus)==set(live)
                and np.array_equal(draws.M[:len(self.ids)],self.ids)
                and np.array_equal(native-self.y,native_residual),'ab-native')
        del self.y
        impl=m.s4
        # Only in-process projections survive this callback. Keep original ledger ordinals.
        rows=[]
        projected={}
        for i,key in enumerate(self.cell.keys):
            pos=()
            delta=np.empty((0,30,2))
            if i in menus:
                obj=menus[i]
                Y,kind=obj['Y'],obj['kind']
                loc=np.flatnonzero(kind==impl.C.A_REP)
                pos=tuple(map(int,loc))
                require(pos and Y.dtype==np.float64 and Y.shape==(len(kind),30,2)
                        and tuple(np.flatnonzero(kind==impl.C.A_S0))==(0,)
                        and np.array_equal(Y[0],native[i]) and obj['M6'].shape==(6,30,2)
                        and 0<=obj['k0']<6 and np.array_equal(obj['M6'][obj['k0']],Y[0]),'ab-origin')
                delta=1000.*(Y[loc]-Y[0])
                ix=np.r_[0,loc]
                projected[i]=dict(Y=Y[ix],kind=kind[ix],projected=True)
            if self.j:require(pos==self.cell.records[0][i].positions,'ab-ordinal')
            rows.append(NS(key=key,positions=pos,actions=pos,delta=delta,fold=int(dev.fold[i])))
        self.cell.records.append(tuple(rows))
        self.z=NS(acts=projected,donor=donor.copy())
        self.fold=dev.fold.copy()
        self.n=n
        self.x=features[list(live)]
        self.native_mm=1000.*native
        self.folds=[NS(outer=a,choices={},selected={},menus={},n6=moves(n)) for a in range(5)]
        z=NS(d=dev,X=features,Y0=native,E=native_residual,acts=menus,donor=donor)
        s=impl.calculate(z,self.eng,retain_qr=('WOMD','AutoBot',seed))
        qr=dict(s.qr,window_id=tuple(dev.window_id),repl=dev.repl.copy(),fold=dev.fold.copy())
        kappa=tuple(tuple(row['kappa'] for row in fold) for fold in s.main.chosen)
        self.cells.append(NS(stats=s.stats,keys=s.keys,repl=qr['repl'],qr=qr,kappa=kappa))

    def calibration(self,correction,residuals,outer_residual,speed_strata,allowed,eligible):
        self.cal=self.native_mm-1000.*correction
        del self.native_mm
        self.seed=NS(rows=self.cell.records[self.j],u_mm=self.target-self.cal,
                     outer_mm=-1000.*outer_residual)
        ix=np.asarray(self.cell.live)
        for f in self.folds:
            a=f.outer
            key=frozenset((a,))
            keep=self.fold!=a
            f.tr,f.te=ix[keep[ix]],ix[~keep[ix]]
            require(np.array_equal(allowed[key],keep) and
                    np.array_equal(np.flatnonzero(eligible[key]),f.tr),'ab-fold-source')
            f.speed=speed_strata[key].copy()
            # Outer fold and receiving fold excluded on training rows, only outer on held rows.
            f.u=-1000.*np.stack([residuals[frozenset((a,int(g)))][i] for i,g in enumerate(self.fold)])

    def select(self,f,label,candidates,chosen):
        require(label not in f.choices,'ab-duplicate-choice')
        f.selected[label]=m.packets.selected_row(label,candidates,chosen,m.s4.TOL)
        f.choices[label]={k:(v.item() if isinstance(v,np.generic) else v)
                          for k,v in chosen.items() if not k.startswith('_')}

    def direct(self,f,e):
        for prefix,label in (('c','C'),('cg','CG')):
            self.select(f,label,e[prefix+'_candidates'],e[prefix+'_chosen'])
        f.C,f.CG=moves(self.n),moves(self.n)
        ix=np.asarray(self.cell.live)
        for label,arm in (('C',f.C),('CG',f.CG)):
            ch=f.choices[label]
            v=ch['lam']*f.prediction_m[c.ALPHAS.index(ch['alpha']),ix]
            arm.raw_mm[ix]=-1000.*v
            if label=='CG':
                arm.score[ix]=m.s4.W.gate_score(v)
                arm.act[ix]=np.isfinite(arm.score[ix]) & (arm.score[ix]>ch['tau'])
                require(np.array_equal(arm.score[f.te],e['cg_score']) and
                        np.array_equal(arm.act[f.te],e['cg_acted']),'ab-CG')
            else:
                arm.act[ix]=True
            arm.move_mm[arm.act]=arm.raw_mm[arm.act]

    def menus(self,fit_cells,scales,scores,winners):
        for f in self.folds:
            def slot(label):
                ch=f.choices[label]
                return (fit_cells.index((f.outer,ch['alpha'])),scales.index(ch['lam']))
            f.pg_pair=tuple(winners[key][slot('CG')].copy() for key in ('S','donor'))
            def build(source,label,reverse=False):
                rule=f.choices[label]
                ix=slot(label)
                require(ix==f.menus[label][0],'ab-grid')
                b=choice_arm(self.n)
                b.prior_mm=-1000.*(rule['lam']*f.prediction_m[c.ALPHAS.index(rule['alpha'])])
                for i in self.cell.live:
                    d=int(self.z.donor[i])
                    if d<0 and (reverse or source=='donor'):
                        if source=='donor':
                            require(winners[source][ix][i]==-1 and np.isnan(scores[source][ix][i]),
                                    'ab-no-menu')
                        continue
                    k=d if source=='donor' else i
                    require(0<=k<self.n,'ab-source')
                    r=self.seed.rows[k]
                    pick=int(winners[source][ix][i])
                    sc=float(scores[source][ix][i])
                    require(0<=pick<len(r.positions) and np.isfinite(sc),'ab-pre-gate')
                    b.source[i],b.j[i],b.actions[i],b.position[i]=k,pick,r.actions[pick],r.positions[pick]
                    b.score[i],b.raw_mm[i]=sc,r.delta[pick]
                    if sc>rule['tau']:
                        b.act[i]=True
                        b.move_mm[i]=r.delta[pick]
                        b.executed_position[i]=r.positions[pick]
                return b
            f.S,f.D=build('S','S'),build('donor','Sdonor')
            f.T,f.R=build('donor','S'),build('S','Sdonor',True)
            for label,b in (('S',f.S),('Sdonor',f.D)):
                require(np.array_equal(f.te[b.act[f.te]],f.menus[label][1]),'ab-held-gate')

    def n6_part(self,f,ix,correction,score,acted):
        arm=f.n6
        require(np.array_equal(acted,np.isfinite(score)&(score>f.choices['N6']['tau'])),'ab-N6-gate')
        arm.raw_mm[ix]=-1000.*correction
        arm.score[ix]=score
        arm.act[ix]=acted
        arm.move_mm[ix[acted]]=arm.raw_mm[ix[acted]]

    def observe(self,seed,event,**e):
        require(self.j<3 and seed==self.seeds[self.j],'ab-observer-seed')
        if event in ('arm_inputs','calibration','ridge'):
            require(self.stage==event,'ab-handoff-order')
            if event=='arm_inputs':
                self.inputs(seed,**e)
                self.stage='calibration'
            elif event=='calibration':
                self.calibration(**e)
                self.stage='ridge'
            else:
                for f in self.folds:
                    f.prediction_m=np.stack([e['base'][al][f.outer] for al in c.ALPHAS])
                self.stage='folds'
            return
        require(self.stage=='folds','ab-stage')
        if event=='menu_grid':
            self.menus(**e)
            return
        if event=='arm_results':
            self.results(seed,e)
            self.j+=1
            self.stage='attach'
            return
        f=self.folds[e['outer']]
        require(np.array_equal(e['test'],f.te) and
                (event=='m_fold' or np.array_equal(e['train'],f.tr)),'ab-source-indices')
        if event=='direct_fold':
            self.direct(f,e)
        elif event=='menu_fold':
            label={'S':'S','donor':'Sdonor'}[e['menu']]
            self.select(f,label,e['candidates'],e['chosen'])
            f.menus[label]=(tuple(map(int,e['cell'])),e['active'].copy())
        elif event=='n_fold':
            label=e['arm'].split('|')[0]
            self.select(f,label,e['candidates'],e['chosen'])
            if label=='N6':
                self.n6_part(f,f.te,e['correction'],e['score'],e['acted'])
                f.n6_grid=[dict(r) for r in e['candidates']]
        elif event=='n6_1se_fold':
            # The last three arguments are the N6 training output at tau_star, not tau_1se.
            self.n6_part(f,f.tr,e['n6_train_correction'],e['n6_train_score'],e['n6_train_acted'])
            f.one=dict(e['chosen'])
        elif event=='m_fold':
            require(e['n6_chosen']==f.choices['N6'] and
                    np.array_equal(e['m1_acted'],f.n6.act[f.te]),'ab-inheritance')
            f.inherited=True
        else:
            raise ValueError('ab-event')

    def results(self,seed,e):
        old=self.first.pop(seed)
        self.p.compare.compare_first_read(*old,**e)
        first=old[2]['arms']['per_fold']
        same=self.p.compare.fold_choices
        for arm in m.packets.DIRECT+('S','Sdonor','N6-1se'):
            key=arm if arm=='N6-1se' else arm+'|F0'
            require(same(self.p.arms.strip_choice(e['chosen'][key]))==same(first[key]),'ab-first-utility')
        for f in self.folds:
            keep=self.fold!=f.outer
            chosen=f.choices
            require(f.inherited and set(chosen)==set(m.packets.DIRECT)|{'S','Sdonor'},'ab-selections')
            for name,pick in chosen.items():
                ref=same(e['chosen'][name+'|F0'])[f.outer]
                if name=='C':
                    ref=dict(alpha=ref['alpha'],lam=ref['lam'],U=ref['inner_U'])
                require(ref==pick,'ab-borrowed-choice')
            one=same(e['chosen']['N6-1se'])[f.outer]
            require(all(one[k]==x for k,x in f.one.items()),'ab-1se-choice')
            indirect=m.packets.no_utility(f.selected,f.n6_grid,one)
            f.selection=dict(outer=f.outer,selected=f.selected,no_utility=indirect,
                             direct=max(m.packets.DIRECT,key=lambda k:chosen[k]['U']))
            arms=dict(S=f.S,Sdonor=f.D,C=f.C,CG=f.CG,N6=f.n6)
            for label,b in arms.items():
                key=label+'|F0'
                require(np.array_equal(b.act[f.te],e['acted'][key][f.te]),'ab-held-acted')
                b.gain_mm=e['increments'][key].copy()
            require(np.array_equal(f.S.executed_position[f.te],e['s_ledger_row'][f.te]),'ab-held-position')
            p=NS(tag=c.TAGS[self.j],outer=f.outer,axis=self.cell.keys,live=self.cell.live,
                 fold=self.fold,x=self.x,keep=keep,test=~keep,train_idx=f.tr,test_idx=f.te,
                 target_mm=self.target,cal_mm=self.cal,u_mm=f.u,speed=f.speed,
                 arms=arms,T=f.T,R=f.R,choices=chosen,fit=f,z=self.z,seed=self.seed,
                 impl=m.s4,atol_mm=1.e-9)
            m.packets.verify_wf(p)
            rows,trace=m.packets.fold_records(self.cell,self.bank,p,self.j,f.outer,self.draw,self.p.ab.check_packet)
            require(not self.records[self.j].keys() & rows.keys(),'ab-duplicate')
            self.traces[self.j,f.outer]=trace
            self.records[self.j].update(rows)
        del self.folds,self.z,self.x,self.seed,self.cal

    def _common_live(self):
        # 28G C167, old_g.recompute/terciles/fields. This is the original
        # four-model support, not the later three-model intersection.
        # compare_first_read has already matched every key, fold and flag.
        # positions are the legal R ordinals only, checked across seeds in inputs().
        own=np.asarray([flag for _,_,flag in self.axis],dtype=bool)
        sizes=[[len(row.positions) for row in seed]
               for seed,passed in zip(self.cell.records,self.passed) if passed]
        x=np.mean(np.asarray(sizes,dtype=np.float64),axis=0)
        require(np.array_equal(x>0,own),'ab-common-menu')
        c1,c2=np.quantile(x[own],[1.0/3.0,2.0/3.0])
        lay=(x>c1).astype(np.int64)+(x>c2).astype(np.int64)
        common=own & (lay!=0)
        # Cardinality is a check after membership, never a rule for resolving ties.
        require(int(common.sum())==3247,'ab-common-size')
        return common[list(self.cell.live)]

    def finish(self):
        require(self.stage=='attach' and self.j==3 and not self.first,'ab-incomplete')
        self.stage='complete'
        out=m.packets.finish(self.cell,self.records,self.traces)
        first=NS(axis=self.axis,atol_mm=(1.e-9,)*3,ab_common=self._common_live())
        return m._complete(NS(cell=self.cell,bank=self.bank),self.ids,out,first,self.cells)
