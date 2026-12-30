from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
import math
from dataclasses import replace
import numpy as np
file = D/'aux_i.py'
pin = 'b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d'
read(file,pin)
from aux_i import Axis, Arm, Menu, GProof, a24, a25, a26, a27

def close(tag,actual,expected):
    print(tag,'observed',actual,'expected',expected,flush=True)
    if not np.allclose(actual,expected,rtol=0.,atol=1e-12):
        raise SystemExit(1)

def reject(tag,fn,reason):
    got='accepted'
    try:
        fn()
    except ValueError as exc:
        got=str(exc)
    ck(tag,got,reason)

def axis(model,n,rows,seeds=('P',),passed=(True,)):
    return Axis(model,tuple('abcde'[:n]),seeds,passed,tuple(range(len(rows))),tuple(map(tuple,rows)))

def menu(positions,gains,first):
    t = np.zeros((1+len(positions),30,2))
    t[1:,:,0] = np.asarray(positions)[:,None]
    return Menu(tuple(range(1,len(positions)+1)),t,tuple(gains),first)

# A24. Seven equally likely omissions. Only omitting the last replacement loses its gain.
a=axis('NDPNet',3,[[0,0,1],[1,1,2],[0,1,2]])
long=menu([8,-8,6,5,4,3,2,1],[2,-1,-1,-1,-1,-1,-1,9],1)
short=menu([3,1],[4,-1],1)
empty=menu([],[],None)
def locked(first_menu):
    return a24(a,{'P':{'a':first_menu,'b':short,'c':empty}},support=[True]*3)

r=locked(long)
close('24 means',[r[k]['point'] for k in ('greedy','locked_random','H','greedy_minus_random')],[2,4,13/3,-2])
close('24 ratios',[r['greedy_over_H'],r['random_over_H']],[6/13,12/13])
close('24 paired',r['greedy_minus_random']['A95'],[-3.9,-.1])
solo=replace(long,gains_mm=(9,-1,-1,-1,-1,-1,-1,-1))
close('24 lock survives every subset',locked(solo)['locked_random']['point'],13/3)
reject('24 switch to tied later action',lambda: locked(replace(long,first_action=2)),'first-lock')
reject('24 omit sole winner lock',lambda: locked(replace(solo,first_action=None)),'first-lock')

# A25. Two accepted seeds and one ignored. An acted S zero is not an abstention.
a=axis('NDPNet',4,[[0,0,1,3],[1,2,2,3]],('P','Q','F'),(True,True,False))
s=Arm('S',a.keys,a.seeds,[[4,0,0,0],[6,0,0,0],[88,0,0,0]],'record',
      [[True,True,False,False],[True,False,False,False],[True,False,False,False]])
k=Arm('N6',a.keys,a.seeds,[[0,3,2,0],[1,0,0,0],[0,0,0,0]],'record',
      [[False,True,True,False],[True,False,False,False],[False]*4])
g=GProof(a,'N6',('record','record'),s.acted,k.acted,'comb-k','all',[[4,0,0,0],[0]*4,[88,0,0,0]])
r=a25(a,s,k,prior_g=g)
ck('25 matched only with proof',(r['G_matched'],r['n'],r['gate_kind']),(True,4,'record'))
close('25 signed parts',[r[q]['point'] for q in ('B_S','D_I','O_k','S-k','D_A')],[.5,.25,-.25,.5,.75])
close('25 direct band',r['D_I']['A95'],[-.34375,.84375])
# Independently test additive equality draw-by-draw on single-draw axes.
for i,expected in enumerate(((1,.875,0,1.875),(0,-.375,-.5,-.875))):
    rr=a25(replace(a,draw_ids=(i,),draws=(a.draws[i],)),s,k)
    values=[rr[q]['A95'][0] for q in ('B_S','D_I','O_k','S-k')]
    close('25 row '+str(i),values,expected)
    close('25 sum '+str(i),sum(values[:3]),values[3])
for field,val,reason in [('sign','k-comb','G-definition'),('denominator','eligible','G-definition'),
                         ('comparator','CG','G-definition'),('s_mask',np.array(s.increment_mm)!=0,'G-mask'),
                         ('axis',replace(a,draws=a.draws[::-1]),'G-draws'),
                         ('axis',replace(a,draw_ids=(1,0)),'G-draw_ids')]:
    reject('25 '+field,lambda: a25(a,s,k,prior_g=replace(g,**{field:val})),reason)
wf=replace(a,model='Wayformer')
proxy_s=replace(s,source='proxy',acted=np.array(s.increment_mm)!=0)
proxy_k=replace(k,source='proxy')
p=a25(wf,proxy_s,proxy_k)
ck('25 proxy separate',p['sources'],('proxy','proxy'))
close('25 proxy moves the acted zero',[p['D_I']['point'],p['O_k']['point']],[.625,-.625])
reject('25 CG proxy not permitted',lambda:a25(wf,proxy_s,replace(proxy_k,label='CG')),'proxy')
ck('25 missing not guessed',a25(a,s,Arm('CG',a.keys,a.seeds,k.increment_mm))['missing'],'per-window-flags')

# A26. The fourth key belongs to neither group. Repeated indices change the group masses.
a=axis('AutoBot',4,[[0,0,2,3],[1,2,2,3]])
def col(label,values):
    return Arm(label,a.keys,a.seeds,[values])
arms=(col('S',[8,2,4,0]),col('CG',[4,0,1,0]),col('N6',[1,1,3,0]))
kwargs=dict(group_keys=a.keys,own=[True,True,True,False],common4=[True,True,False,False],other=[False,False,True,False])
r=a26(a,*arms,**kwargs)
ck('26 sizes',(r['common']['n'],r['other']['n']),(2,1))
for group,want in [('common',[1,3,4]),('other',[-2,3,1]),('common_minus_other',[3,0,3])]:
    close('26 '+group,[r[group][q]['point'] for q in ('CG-N6','S-CG','S-N6')],want)
for key,want in zip(('CG-N6','S-CG','S-N6'),([1.1,4.9],[-.95,.95],[.15,5.85])):
    close('26 direct '+key,r['common_minus_other'][key]['A95'],want)
reject('26 overlap',lambda:a26(a,*arms,**dict(kwargs,other=[True,False,True,False])),'H-partition')
bad=replace(a,draws=(a.draws[0],(0,1,1,3)))
empty_group=a26(bad,*arms,**kwargs)['common_minus_other']['S-CG']
ck('26 undefined draw',(empty_group['A95'],empty_group['invalid_draws']),(None,1))

# A27. Equality stays below both thresholds. No fabricated CG rate from the overall count.
a=axis('AutoBot',5,[[0,0,2,3,4],[1,2,3,3,4]])
s=replace(col('S',[2,4,6,8,0]),source='record',acted=[[True]*4+[False]])
cg=replace(col('CG',[1,2,3,4,0]),source='count_only')
n6=replace(col('N6',[1,1,3,5,0]),source='proxy',acted=[[True]*4+[False]])
cfg=dict(group_keys=a.keys,nR=[1,2,3,4,0],own=[True]*4+[False],old_layers=[0,0,1,2,-1])
r=a27(a,s,cg,n6,**cfg)
close('27 cuts',r['cuts'],[2,3])
ck('27 layer sizes',[t['n'] for t in r['layers']],[2,1,1])
close('27 S-CG by layer',[t['S-CG']['point'] for t in r['layers']],[1.5,3,4])
ck('27 gate sources',r['layers'][0]['rates'],{'S':{'source':'record','rate':1.},'CG':{'source':'count_only','rate':None},'N6':{'source':'proxy','rate':1.}})
for key,want in [('W2',[1,.05,1.95]),('W4',[4,4,4]),('W1',[5,4.05,5.95]),('S-CG',[2.5,2.025,2.975])]:
    gap=r['large_minus_small'][key]
    close('27 large-small '+key,[gap['point'],*gap['A95']],want)
reject('27 move tie upward',lambda:a27(a,s,cg,n6,**dict(cfg,old_layers=[0,1,1,2,-1])),'H-layers')
reject('27 incompatible counts',lambda:a27(a,s,cg,n6,**dict(cfg,nR=[1,2,3,4,1])),'own-vs-nR')
read(file,pin)
print('RESULT: PASS')
