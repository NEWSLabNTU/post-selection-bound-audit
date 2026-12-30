from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hand_j import hand, check, reject, T3, seeds, replace, edit, change, deepcopy
from w11_j import subset,combine

args,refs=hand(T3)
b,r,g,p=args
seen=[]
sheet=subset(*args,lambda seed,orig:seen.append((seed,orig)))
check('side by side once',seen==[(seeds[0],refs)],True)
check('first group',tuple(sheet['rows']), (('N1','0'),('N1b','0'),('N2','0'),('N2','1')))
check('heads',tuple(sheet['rows'][k]['metrics']['matched']['point'] for k in T3[:2]),(3.,6.))
check('two eps',tuple(sheet['rows'][k]['metres'] for k in T3[2:]),('0.01','0.1'))
left,right=(sheet['rows'][k]['metrics'] for k in T3[2:])
check('signed own winner',left['R']['point'],-1.)
check('own perturbation denominator',left['R']['A98'],(-1.,-1.))
check('second epsilon',right['R']['point'],1.)
check('H prime point no interval',right['Hprime_over_H'],{'point':2.})
check('empty scene retains native difference',left['absdJ0']['point'],26/6)
check('within undefined counted',left['excluded']['point'],1.)
check('small',left['within'],{'n':4,'point':None,'A98':None,'reason':'small'})
check('within defined',right['within']['point'],.5)
check('same winner excludes empty',right['same']['n'],5)
check('same winner support',right['same']['point'],1.)
check('tie order',left['same']['point'],0.)
check('constant H prime',right['between'],{'point':None,'n':5})


def accept(route=r,groups=g,pairs=p):
    return subset(b,route,groups,pairs,lambda *_:None)


reject('missing group',lambda:accept(groups=g[:-1]),'coverage')
reject('N2 index reversal',lambda:accept(pairs=p[::-1]),'epsilon')
reject('T4 product',lambda:accept(groups=edit(g,0,replace(g[0],product=g[0].product._replace(index='1')))),'product')
reject('original denied',lambda:accept(route=r._replace(main=r.main._replace(usable=False))),'source')
m,o,loc,joint=r.heads[0]
reject('head not original',lambda:accept(route=r._replace(heads=edit(r.heads,0,(m,o,joint,joint)))),'matched')
reject('lost scenario',lambda:accept(pairs=edit(p,1,(p[1][0],p[1][1][:-1]))),'pair_count')
def pair_change(k,v):
    packet=deepcopy(p)
    packet[0][1][0][k]=v
    return accept(pairs=packet)
reject('native substitution',lambda:pair_change('J0_t',20),'pair')
reject('signed gain',lambda:pair_change('g_st',3),'pair')
reject('wrong positive tie',lambda:pair_change('a_t','1|toy:b'),'pair')
reject('mismatched scenario',lambda:pair_change('scenario_id','toy:x'),'pair')
reject('no O',lambda:accept(groups=edit(g,2,change(g[2],0,lambda t:edit(t,2,t[2]+((('O',),1),))))),'length')
reject('one token',lambda:accept(groups=edit(g,3,change(g[3],0,lambda t:edit(t,2,edit(t[2],1,t[2][2]))))),'cell')

single=combine(seeds,[sheet])
check('without step',single['step'],'pending')
check('no partial points',single['means'][T3[3]]['point']['R'],None)
sheets=[sheet]
for s in seeds[1:]:
    arg,_=hand(T3,s)
    sheets.append(subset(*arg,lambda *_:None))
check('complete arithmetic',combine(seeds,sheets)['means'][T3[2]]['point']['R'],-1.)

def component(q):
    return {'point':q,'A98':None if q is None else [q,q]}


def existing():
    # Literal return layout of the existing stage. Opaque middle argument must not be serialized.
    targets={}
    for s in seeds:
        others=[t for t in seeds if s!=t]
        ordinary={'T':component(0.)}
        ordinary.update({'Q_'+t:component(0.) for t in others})
        eps={}
        for key,pt,scale in [('0.01',-1.,1.),('0.1',1.,2.)]:
            entry={'R':component(pt),'Hprime_over_H':scale,'Tprime':component(0.),'Sprime':component(pt)}
            if key=='0.1':
                entry['S']=component(1.)
            entry.update({"Q'_"+t:component(0.) for t in others})
            eps[key]=entry
        targets[s]={'eps':eps,'ordinary':ordinary,'archive_only':False}
    return {'targets':targets},object(),{'integrity_stop':[],'original_implicated':False}


def merged(ret):
    return combine(seeds,sheets,step_return=ret)


out=merged(existing())
first=out['targets'][seeds[0]]
check('original normalized only at second',('S' in first['0.01'],first['0.1']['S']['point']),(False,1.))
check('transferred',(first['0.01']['Sprime']['point'],first['0.1']['Tprime']['point']),(-1.,0.))
check('no component export',set(first['0.01'])=={'Sprime','Tprime'},True)
check('no verdict',out['interpretations'],False)
z=existing()
del z[0]['targets'][seeds[0]]['ordinary']['Q_'+seeds[1]]
reject('one incoming instead of two',lambda:merged(z),'two_sources')
z=existing()
del z[0]['targets'][seeds[1]]['eps']['0.01']["Q'_"+seeds[0]]
reject('perturbed missing',lambda:merged(z),'two_perturbed_sources')
z=existing()
z[0]['targets'][seeds[0]]['eps']['0.01']['R']['point']=1.
reject('step misaligned',lambda:merged(z),'step_alignment')
z=existing()
z[0]['targets'][seeds[0]]['ordinary']['T']=component(1.)
reject('normalized denominator zero',lambda:merged(z),'S')
z=existing()
z[2]['integrity_stop'].append(dict(target=seeds[0],epsilon=.01))
reject('silent integrity failure',lambda:merged(z),'integrity')
for n in ('Sprime','Tprime'):
    z[0]['targets'][seeds[0]]['eps']['0.01'][n]={'status':'integrity stop'}
out=merged(z)
check('integrity stop and retained ordinary',(out['step'],out['targets'][seeds[0]]['T']['point']),('item10_incomplete',0.))
z[2]['original_implicated']=True
check('source hold',merged(z),dict(step='original_integrity_hold',interpretations=False,targets={},means={}))
z=existing()
z[0]['targets'][seeds[2]]['archive_only']=True
reject('failed seed',lambda:merged(z),'two_sources')
arg,_=hand(T3,barren=True)
empty=subset(*arg,lambda *_:check('empty original',True,False))
check('zero H prime',empty['rows'][T3[2]]['metrics']['R']['point'],None)
print('W11 handoff checks ended')
