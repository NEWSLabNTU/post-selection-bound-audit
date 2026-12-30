from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hand_j import hand, check, reject, T4, seeds, replace, edit, change
from w13_j import curves,display

args,refs=hand(T4)
b,access,p,g=args
got=[]
sheet=curves(*args,lambda seed,orig:got.append((seed,orig)))
check('paired original',got==[(seeds[0],refs)],True)
check('one original row',all(x is y for x,y in zip(got[0][1],refs)),True)
check('curve indices',tuple((r['method'],r['index'],r['metres']) for r in sheet['rows'].values()),
      (('N1','1','0.3'),('N1','2','1.0'),('N1','3','3.0'),('N1b','1','0.3'),('N1b','2','1.0'),('N1b','3','3.0')))
check('display',sheet['display_only'],True)
v=sheet['rows']['N1','1']['metrics']
check('zero extended P',v['P']['point'],35/6)
check('nominal band',v['P']['A98'],(35/6,35/6))
check('ratio of means',v['rho']['point'],(35/6)/(15/6))
check('mean of per-scene signed gain',v['signed']['point'],(5*(16/1023))/6)
check('worst',v['worst']['point'],10/6)
check('matching N1',v['matched']['point'],3.)
check('matching N1b',sheet['rows']['N1b','1']['metrics']['matched']['point'],6.)
check('constant ranks',v['spearman'],dict(point=None,n=5))
check('summary only',set(v)=={'P','rho','matched','worst','signed','spearman'},True)

def run(m=p,gs=g,base=b):
    return curves(base,access,m,gs,lambda *_:None)
reject('small arm',lambda:run(edit(p,0,p[0]._replace(index='0'))),'named_scope')
reject('N2 arm',lambda:run(edit(p,0,p[0]._replace(method='N2'))),'named_scope')
reject('late packet',lambda:run(p[:-1]),'coverage')
reject('missing packet',lambda:run(gs=g[:-1]),'coverage')
reject('duplicate scope',lambda:run(edit(p,0,p[1])),'named_scope')
reject('wrong access',lambda:run(gs=edit(g,0,replace(g[0],access='toy:other'))),'product')
reject('wrong seed',lambda:run(base=replace(b,seed=seeds[1])),'product')
reject('order',lambda:run(gs=edit(g,0,change(g[0],0,lambda t:edit(t,0,99)))),'order')
reject('ADE NaN',lambda:run(gs=edit(g,0,change(g[0],0,lambda t:edit(t,2,edit(t[2],0,(t[2][0][0],float('nan'))))))),'ade')
reject('late matrix',lambda:run(base=replace(b,draws=b.draws[:-1])),'draws')
sheets=[sheet]
for seed in seeds[1:]:
    arg,_=hand((T4[0],),seed)
    sheets.append(curves(*arg,lambda *_:None))
merged=display(seeds,sheets)
check('all three',merged[T4[0]]['point']['P'],35/6)
check('missing no subset mean',merged[T4[1]]['point']['P'],None)
check('missing names',merged[T4[1]]['missing'],seeds[1:])
check('no mean band',set(merged[T4[0]])=={'missing','point'},True)
reject('duplicate seed',lambda:display(seeds,[sheet,sheet]),'sheet')
check('separate access',display(seeds,[]) [T4[0]]['point'],None)
arg,_=hand((T4[3],),glitch=True)
st=curves(*arg,lambda *_:None)['rows'][T4[3]]['metrics']
check('empty draw ratio retains point',(st['rho']['point'],st['rho']['undefined'],st['rho']['A98']),((35/6)/(15/6),1,None))
check('matched empty draw',st['matched']['undefined'],1)
arg,_=hand((T4[0],),barren=True)
m=curves(*arg,lambda *_:check('unexpected row',True,False))['rows'][T4[0]]['metrics']
check('no candidates',(m['matched']['n'],m['signed']['point'],m['rho']['point']),(0,0.,None))
print('W13 handoff checks ended')
