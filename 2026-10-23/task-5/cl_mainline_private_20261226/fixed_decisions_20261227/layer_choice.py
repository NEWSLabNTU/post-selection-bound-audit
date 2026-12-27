"""Same approved twenty summaries, never per-scene inputs. No retraining or inference."""
from pathlib import Path
from hashlib import sha256
from decimal import Decimal as D, getcontext
import sys
getcontext().prec=38
print('Python',sys.version.split()[0],'stdlib. All units mm. Deterministic descriptive points only.')
def check(k,v,e,t=D(0)):
    print(k,'observed',v,'expected',e,'tolerance',t)
    if not (abs(v-e)<=t if t else v==e):raise SystemExit(2)
raw=Path(r'cl1329_keyan11/b2_1226/look_item4b_02_done.txt').read_bytes()
check('original aggregate sha256',sha256(raw).hexdigest(),'ae4b29480ec46af141fa3a8c0179d3d61c23d87440cb7292b2d8a93fbf63f42b')
src=raw.decode('utf-8-sig').splitlines()
def line(j):return src[j-1]
def get(line):return dict(w.split('=',1) for w in line.split() if '=' in w)
arms={'S':'S|F0','CG':'CG|F0','F':'C|F0','N6':'N6|F0','M1':'M1'}
direct=['C','F','CG','N6','M1']
groups={'low':range(3),'mid':range(3,7),'high':range(7,10),'rest':range(3,10),'all':range(10)}
for model,start,counts,totrows,abscg,exp in [('AutoBot',650,253,[404,415,414,412,416],425,['-6.133','7.458']),('NDPNet',640,243,[281,292,291,289,293],302,['0.040','-0.014'])]:
    ns=list(map(int,get(line(counts))['counts'].split(',')))
    elig=list(map(int,get(line(counts))['replaceable_counts'].split(',')))
    check(model+' total n',sum(ns),5858)
    data=[]
    for k in range(10):
        ln=line(start+k);t=ln.split()
        check('layer '+model+' '+str(k),t[:4],['I4B_LAYER',model,'v'+str(k),'n='+str(ns[k])])
        a=get(ln)
        r={key:D(a['inc:'+v]) for key,v in arms.items()}
        r.update(C=D(0),B=D(a['B']),P=-D(a['B']),E=D(a['E']))
        check('layer S vs CG',r['S']-r['CG'],D(a['S-CG|F0']),D('1e-10'))
        def band(col):
            ix=next(i for i,s in enumerate(t) if s.startswith(col+'='))
            b=t[ix+1]
            assert b.startswith('A95=')
            return b[4:]
        r['lead']=r['S']-r['CG']
        r['Sraw']=r['B']+r['S']
        r['best']=max(r[u] for u in direct)
        r['resid']=r['S']-r['best']
        r['residP']=r['S']-max(r['best'],r['P'])
        winner=max(direct,key=r.get)
        print('v%d n %d best %s best gain %.6f S-best %+.6f S-P %+.6f S-C %+.6f S-C A95 %s S-CG %+.6f S-CG A95 %s'%(k,ns[k],winner,r['best'],r['resid'],r['Sraw'],r['S'],band('inc:S|F0'),r['lead'],band('S-CG|F0')))
        data.append(r)
    def summ(key,g):return sum(ns[k]*data[k][key] for k in g)
    def rate(key,g):return summ(key,g)/sum(ns[k] for k in g)
    for key,ln in zip(arms,totrows):
        entry=get(line(ln))
        check('all '+key+' vs cal',rate(key,groups['all']),D(entry['inc_vs_cal']),D('1e-10'))
        check('all '+key+' vs native',rate(key,groups['all'])+rate('B',groups['all']),D(entry['gain']),D('1e-10'))
    check('all S-CG',rate('lead',groups['all']),D(get(line(abscg))['diff']),D('1e-10'))
    for name,g in groups.items():
        n=sum(ns[j] for j in g);nrep=sum(elig[j] for j in g)
        print(model,name,'n',n,'eligible',nrep,'conditional',' '.join('%s=%+.9f'%(key,rate(key,g)) for key in ['B','CG','F','N6','M1','S','Sraw','lead','best','resid','residP']))
        print('contribution on 5858',' '.join('%s=%+.9f'%(key,summ(key,g)/sum(ns)) for key in ['B','CG','S','Sraw','lead','resid']))
        print('S-CG per eligible',float(summ('lead',g)/nrep),'S-N6 per n',float(rate('S',g)-rate('N6',g)),'S-M1 per n',float(rate('S',g)-rate('M1',g)))
    for name,z in zip(['mid','high'],exp):
        print(model,name,'S-CG full precision',rate('lead',groups[name]),'user rounded',z)
    for nm,inds in [('low',range(3)),('high',range(7,10))]:
        print('full-set dominant layers',nm,[(i,'S' if data[i]['residP']>0 else 'other') for i in inds])
    print('hybrid C low, CG mid, S high vs S, descriptive only',float((-summ('S',groups['low'])-summ('lead',groups['mid']))/sum(ns)))
    print('avoidance C low, otherwise S, vs raw',float(rate('B',range(10))+summ('S',groups['rest'])/sum(ns)))
print('No group bands computed. The layer maxima use the observed points and only one named rule per layer shared across fits. Not achievable estimates.')
