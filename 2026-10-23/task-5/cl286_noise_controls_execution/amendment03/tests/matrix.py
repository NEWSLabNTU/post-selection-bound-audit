"""Independent point/draw arithmetic and keyed-table fault matrix for the successor."""
import copy
import numpy as np

import cl286_analysis as A
from cl286_runtime import csv_rows


def join_cases(C,roles,binding):
    target=A.SEEDS[0]
    pairs={(A.SEEDS[0],A.SEEDS[1]):list(csv_rows(binding['p12'])),(A.SEEDS[0],A.SEEDS[2]):list(csv_rows(binding['p13']))}
    src=binding['seeds'][target]
    rt=copy.deepcopy(pairs[A.SEEDS[:2]])
    windows=list(csv_rows(src['windows']))
    actions=list(csv_rows(src['actions']))
    by={r['window_id']:r for r in windows}
    for row in rt:
        row['H_t']=by[row['window_id']]['H_w_mm']
    def compute(pairs=pairs,rt=rt,windows=windows,actions=actions):
        return A.incoming_winner_gains(target,pairs,rt,windows,actions)
    base=compute()
    originals=[p[0]['a_t'] for p in pairs.values()]
    C.true('two source winners have distinct keys',len(set(originals))==2)
    for i,word in enumerate(originals):
        slot,cand=word.split('|',1)
        row=next(r for r in actions if r['window_id']=='w0' and r['a_type']=='2' and r['o_slot']==slot and r['i_id']==cand)
        C.eq('direct keyed lookup '+str(i),base[0]['new'+str(i)],float(row['D_mm']))
    C.eq('populated exact candidate ID with second separator',cand,'x|y')
    a=[dict(r) for r in actions]
    for row in a:
        if row['window_id']=='w0' and row['a_type']=='2' and row['o_slot']==slot:
            row['D_mm']='-123.5'
    C.eq('signed incoming loss retained',compute(actions=a)[0]['new1'],-123.5)
    C.eq('permutation invariance',sorted(compute({k:v[::-1] for k,v in pairs.items()},rt[::-1],windows[::-1],actions[::-1]),key=lambda r:r['window_id']),base)
    C.eq('L=0 retained, two abstentions',(base[-1]['new0'],base[-1]['new1']),(0.,0.))
    p=copy.deepcopy(pairs)
    p[A.SEEDS[:2]][0].update(a_t='',H_t='0')
    C.eq('verified source abstention at L>0',compute(pairs=p)[0]['new0'],0.)
    def check_bad(name,call,fragment):
        try:
            call()
        except (ValueError,KeyError) as e:
            C.true(name+' integrity stop before dependent output',fragment in str(e),str(e))
        else:
            C.true(name+' integrity stop',False)
    for value in ('','missing-separator','x|a','2|','0|c','14|absent','15|c'):
        p=copy.deepcopy(pairs)
        p[A.SEEDS[:2]][0]['a_t']=value
        check_bad('malformed/absent key '+repr(value),lambda:compute(pairs=p),'missing target' if value=='14|absent' else ('invalid a_t' if value in ('','missing-separator') else 'invalid winner'))
    for col in ('a_t','window_id'):
        p=copy.deepcopy(pairs)
        del p[A.SEEDS[:2]][0][col]
        check_bad('missing column '+col,lambda:compute(pairs=p),col)
    for f in ('recording_id','vehicle_day','L_w'):
        w=copy.deepcopy(windows)
        w[0][f]='changed'
        check_bad('roster '+f,lambda:compute(windows=w),f)
    check_bad('missing target window',lambda:compute(windows=windows[1:]),'roster')
    check_bad('duplicate window',lambda:compute(windows=windows+[windows[0]]),'duplicate')
    check_bad('extra window',lambda:compute(windows=windows+[dict(windows[0],window_id='extra')]),'roster')
    keyrow=next(r for r in actions if r['window_id']=='w0' and r['a_type']=='2' and r['o_slot']==slot and r['i_id']==cand)
    check_bad('duplicate target action',lambda:compute(actions=actions+[keyrow]),'duplicate target')
    check_bad('absent real source action',lambda:compute(actions=[r for r in actions if r is not keyrow]),'missing target')
    check_bad('wrong target action roster',lambda:compute(actions=[dict(keyrow,window_id='other')]+actions),'unexpected')
    w=copy.deepcopy(windows)
    w[0]['H_w_mm']='99'
    check_bad('wrong target share H',lambda:compute(windows=w),'H differs')


def draw_cases(C,roles):
    city={'A':'X','B':'X'}
    idx=np.array([[0,0],[1,1],[0,1]],dtype=np.int32)
    db=A.DayBundle(roles.SI,city,city,bundle=roles.SI.IndexBundle(('X',),{'X':idx},'constructed',0,3))
    rows=[dict(window_id=k,vehicle_day=k,recording_id=k,H=h,Hp=hp,own=r,old0=a,old1=b,new0=x,new1=y)
          for k,h,hp,r,a,b,x,y in [('A',8.,4.,3.,4.,2.,-1.,3.),('B',4.,2.,1.5,2.,1.,1.,0.)]]
    for e in A.EPS:
        p,o,h=A.summarize_n2_target(roles.D,roles.ES,db,rows,e)
        # Independent arithmetic on all three explicit draws. (A,A), (B,B), (A,B).
        oldstar=[.375]*3
        tstar=[(-1/4+3/4)/2,(1/2+0/2)/2,(0/6+3/6)/2]
        sstar=[(.75-t)/(1-t) for t in tstar]
        C.eq('primed point hand oracle at '+str(e),(p['T'],p['S'],h),(.25,2/3,.5))
        for f,want in [('T',tstar),('S',sstar),('R',[.75]*3)]:
            C.true('every hand replicate '+str(e)+f,np.allclose(p['star'][f],want))
            C.true('both percentile endpoints '+str(e)+f,np.allclose(p[f+'_band'],np.quantile(want,[.00625,.99375])))
        if e==.1:
            C.eq('old points and band parity',(o['T'],o['S'],o['T_band'],o['S_band']),(.375,.6,(.375,.375),(.6,.6)))
        else:
            C.eq('no 0.01 original S reading',o,None)
    def run(**values):
        altered=[dict(r,**{k:v[i] for k,v in values.items()}) for i,r in enumerate(rows)]
        return A.summarize_n2_target(roles.D,roles.ES,db,altered,.1)
    p,o,h=run(new0=[4.,2.],new1=[4.,2.])
    C.eq('Tprime=1 only invalidates Sprime',(p['T'],p['S'],p['S_band'],p['R']),(1.,None,None,.75))
    p,o,h=run(new0=[4.,0.],new1=[4.,0.])
    C.true('Tprime=1 in one replicate only',p['S'] is not None and p['S_band'] is None and p['T_band'] is not None)
    p,o,h=run(Hp=[0.,0.])
    C.eq('observed Hprime zero dependent NA',(p['R'],p['T'],p['S'],o['T'],h),(None,None,None,.375,0.))
    p,o,h=run(Hp=[0.,2.])
    C.true('Hprime zero in one draw only',p['T'] is not None and p['T_band'] is None and p['R_band'] is None and o['T_band'] is not None)
    p,o,h=run(H=[0.,0.])
    C.eq('original H zero isolates headroom and old T',(p['T'],o['T'],h),(.25,None,None))
    p,o,h=run(new1=[None,.1])
    C.eq('missing incoming cannot use other source',(p['T'],p['S'],p['R'],o['T']),(None,None,.75,.375))
    p,o,h=run(own=[None,.1])
    C.eq('missing R leaves primed T available',(p['R'],p['S'],p['T']),(None,None,.25))
    # Unequal per-day ratios and repeated draws discriminate averaging endpoints from paired ratios.
    p,o,h=run(new0=[-1.,2.],new1=[1.,1.])
    t=[0.,.75,.25]
    C.true('nonconstant paired prime replicates',np.allclose(p['star']['T'],t))
    C.true('nonconstant primed limits recomputed',np.allclose(p['S_band'],np.quantile([(.75-z)/(1-z) for z in t],[.00625,.99375])))

    pairs={}
    for i,s in enumerate(A.SEEDS):
        for j,t in enumerate(A.SEEDS[i+1:],i+1):
            pairs[s,t]=[dict(window_id=d,recording_id=d,vehicle_day=d,L_w=1,H_s=4,H_t=4,
                             a_s=f'{i+1}|c',a_t=f'{j+1}|c',g_st=1.5,g_ts=1.5) for d in city]
    def report(early_gain):
        shares={}
        for s in A.SEEDS:
            for e in A.EPS:
                meta=[dict(window_id=d,recording_id=d,vehicle_day=d,L_w=1) for d in city]
                shares[s,e]={'windows':[dict(r,H_w_mm=2) for r in meta],
                             'retest':[dict(r,H_s=4,H_t=2,g_st=1.5) for r in meta],
                             'actions':[dict(window_id=d,a_type=2,o_slot=slot,i_id='c',D_mm=early_gain if e==.01 else .5)
                                        for d in city for slot in (1,2,3)]}
        return A.report_noise_controls(roles.D,roles.ES,db,pairs,shares,{},True,{})
    baseline, changed=report(.5), report(1.75)
    C.true('varying only 0.01 primed inputs changes its displayed estimate',baseline['retest'][A.SEEDS[0]]['0.01']['S′'] != changed['retest'][A.SEEDS[0]]['0.01']['S′'])
    C.eq('0.01 comparison cannot change 0.1 reading',(changed['retest_rule'],changed['retest_sentences']),(baseline['retest_rule'],baseline['retest_sentences']))
    C.eq('renderer tolerates absent scientific Search bands',(changed['search_rule'],changed['search_sentences']),(('N1-3',None),[]))
