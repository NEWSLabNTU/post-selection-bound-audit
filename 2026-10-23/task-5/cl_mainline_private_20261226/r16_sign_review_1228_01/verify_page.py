"""Read only the indicated historical aggregate rows, plus local synthetic examples. python -B -u verify_page.py"""
import sys,math,re,itertools
from fractions import Fraction as Q
from collections import defaultdict
from pathlib import Path
from hashlib import sha256
import numpy as np
print(sys.version,'numpy',np.__version__)
paths=list(map(Path,["cl_mainline_private_20261226\\cl_dg_1227\\two_clauses_check.txt","cl_mainline_private_20261226\\cl_dg_1227\\two_clauses_check.py","cl1329_keyan11\\b2_1226\\look_item4b_02_done.txt","cl_mainline_private_20261226\\prior_and_menu_r14_1228_01\\PRIOR_AND_MENU_20261228.md","cl1329_keyan11\\b2_1226\\deliv\\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md","cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_WOMD_FOUR_FIELDS_PC_20261227.md","cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl245_core.py","cl_mainline_private_20261226\\cl_dg_1227\\menu_worlds.py"]))
for f in paths:print('bind',f,sha256(f.read_bytes()).hexdigest())
def ck(label,ob,exp):
    print(label,'observed',ob,'expected',exp)
    assert ob==exp
ticks=(1,2,3,5,7,10,15,20)
settings=list(itertools.product(ticks,repeat=2))
pairs=list(itertools.combinations(settings,2))
ratio=lambda ab: Q(*ab)
fratio=lambda ab: Q(ab[0]/10)/Q(ab[1]/10)
same=[(a,b) for a,b in pairs if ratio(a)==ratio(b)]
neq=[(a,b) for a,b in same if fratio(a)!=fratio(b)]
ck('settings/pairs/equal decimal/disagree as exact binaries/inverse error',(len(settings),len(pairs),len(same),len(neq),sum(fratio(a)==fratio(b) and ratio(a)!=ratio(b) for a,b in pairs)),(64,2016,46,8,0))
print('binary disagreement, units tenths',neq)
g=[Q(.5),Q(1.5)];s=[Q(.1),Q(.3)];target=Q(2,5)
det=g[0]*s[1]-g[1]*s[0]; wg=target*(s[1]-s[0])/det;ws=target*(g[0]-g[1])/det
ck('two fold types, both stored',tuple(wg*x+ws*y for x,y in zip(g,s)),(target,target))
minimal=min(sum(z*abs(target-target*b/a) for z,b in zip((3,2),g))/5 for a in g)
ck('shared exact decimal field, all replication factors',minimal,Q(4,25))
print('det, wG,wS',det,wg,ws)
lines=paths[2].read_text(encoding='utf-8-sig').splitlines()
for seed in ('20261006','20261007','20261008'):
    a={};s={};g={};R={}
    for l in lines:
        if l.startswith('I4_PARAM AutoBot '+seed+' '):
            xx=l.split(); fld=int(xx[3].split('=')[1]);name=xx[4]; fields=dict(x.split('=',1) for x in xx[5:] if '=' in x)
            if name=='Sdonor|F0':a[fld]=int(fields['S_size'])
            if name in ('S|F0','CG|F0'):(s if name=='S|F0' else g)[fld]=(fields['alpha'],Q(fields['lam']))
        if l.startswith('I4_ACTED AutoBot '+seed+' '):R=dict(x.split('=',1) for x in l.split()[3:] if '=' in x)
    n=int(R['C|F0'])
    ck('AutoBot donor '+seed,(len(a),sum(a.values()),n),(5,4*4972,4972))
    ck('matching ridges '+seed,sum(s[i][0]==g[i][0] for i in range(5)),5)
    ck('distinct S/CG grid ratios '+seed,len(set(s[i][1]/g[i][1] for i in range(5))),{'20261006':3,'20261007':2,'20261008':4}[seed])
ck('NDPNet linked aggregate',lines[251].split()[:5],['I4B_MENU','NDPNet','replaceable=3247','with_donor=3247','without_donor=0'])
# Each bridge has the same missing amount only when the same support is used for the other terms.
for I in (0,1):
    W,W1,W2,W3,V=5,2,2,5,1
    missing=(1-I)*(W-V)
    fwd=I*((W-W1)+(W1-W2)+(W2-V))+missing
    rev=I*((W-W3)+(W3-V))+missing
    ck('both bridges at I='+str(I),(fwd,rev),(W-V,W-V))
# Uniform tick-ratio decision fixed before bootstrap. When only one of two different folds survives,
# family does not change. Independent mixture example use only exact integer identities.
print('paired residual controls: full W2-V=1, mask=0; feasible x1>=x2; analytical lower via |1-x1|+|2-x2|>=1')
ck('missing case',min(abs(1-x)+abs(2-y) for x in range(-3,4) for y in range(-3,x+1)),1)
print('RESULT: PASS')