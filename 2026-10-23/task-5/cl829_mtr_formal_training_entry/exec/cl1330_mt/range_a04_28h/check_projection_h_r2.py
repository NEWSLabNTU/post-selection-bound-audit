"""One local verification. Pass in recorded hashes of this verifier, plan, and plan receipt."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import sys

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
SHARED=ROOT/'cl1329_keyan11/range_a04_28d_distance'
PLAN=HERE/'PLAN_MTR_ROUTE_28H_r2.md'
RECEIPT=HERE/('CLAIMS_'+PLAN.stem+'.txt')
EXPECTED = (
    'missing original-order','missing all-windows','missing primary-view',
    'missing isolated-history','reject order','reject duplicate-key','reject batch',
    'reject source-id','reject rank','reject full-pool','reject outside-id',
    'reject action-cover','reject action-key','reject signed-menu','missing outside-xy',
    'missing outside-mask','reject clock','keep unknown','missing outside-xy',
    'reject slots','missing outside-history','reject action-key','reject action-key','reject ego')
checks=0

def eq(label, got, expect):
    global checks
    print(label,'observed=',repr(got),'expected=',repr(expect),flush=True)
    if got != expect:
        raise SystemExit(2)
    checks+=1


def bindings(phase):
    for p,want in (
            (Path(__file__),sys.argv[1]),(PLAN,sys.argv[2]),(RECEIPT,sys.argv[3]),
            (HERE/'casebook_h.tsv','36386ef1f0b597a88ed8c801638bc14e5142b168f51c66436f2f435b387dc78b'),
            (HERE/'example_h.py','42e91bd4e4664351867eefd66ac5531048e1efbba3d7b67a8a21249da4cd0d07'),
            (HERE/'mtr_projection_h.py','8d1113f0663d6bc5777d701fcc2b4ec96155c4742012dfbfc77f26204f5417b8'),
            (SHARED/'history_d1.py','7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281')):
        eq(phase+' '+p.name,sha256(p.read_bytes()).hexdigest(),want)


print('PC',datetime.now().astimezone().isoformat())
bindings('before')
lines=RECEIPT.read_text('utf-8-sig').splitlines()
eq('gate tail',lines[-1],'RESULT: PASS')
eq('gate bound',[s for s in lines if s.startswith('draft sha256 after fill:')],
   ['draft sha256 after fill: '+sys.argv[2]])
sys.path[:0]=[str(HERE),str(SHARED)]
import history_d1 as api
import mtr_projection_h as adapter
import example_h as ex
for mod,dest in ((api,SHARED),(adapter,HERE),(ex,HERE)):
    eq('import '+mod.__name__,Path(mod.__file__).resolve(),dest/(mod.__name__+'.py'))


def states(result):
    return tuple(('yes','no','unknown')[api.eligibility(result.contract,ref,menu)]
                 for ref,menu in zip(result.contract.ordered,result.menus))


out=adapter.adapt(ex.SOURCE,ex.FIELDS)
c,history,menus=out
eq('cell and history grid',(c.domain,c.model,c.history_n,c.tick_s,c.history_only),
   ('WOMD','MTR',21,0.1,True))
eq('reference order',tuple(r.key for r in c.ordered),('z','a','m'))
eq('window order',tuple(r.key for r in history),('z','a','m'))
eq('menu order',tuple(r.key for r in menus),('z','a','m'))
eq('slot and outside membership',tuple((m.pre_count,len(m.selected),m.outside) for m in menus),
   ((33,31,('alpha','beta')),(1,1,()),(33,31,('alpha','beta'))))
seats=tuple('seat%d'%j for j in range(1,32))
ranked=('beta',)+seats+('alpha',)
eq('all rosters',tuple(r.roster for r in c.ordered),(ranked,('seat1',),ranked))
eq('full pool in original order',tuple(tuple(k for k,t in w.others) for w in history),
   (ranked,('seat1',),ranked))
eq('replacement pairs',menus[0].legal,
   tuple(('seat%d'%(i//2+1),('alpha','beta')[i%2]) for i in range(62)))
eq('no vs unknown',(menus[1].legal,menus[2].legal),((),None))
eq('eligibility labels',states(out),('yes','no','unknown'))
eq('missing route',out.missing,('menu','anchor-speed'))
eq('native speed only',tuple(w.anchor_mps for w in history),(5.0,None,0.0))
eq('times',history[0].seconds,tuple(n/10 for n in range(-20,1)))
eq('ego pose',history[0].pose,((-2,0,0.0),)+(None,)*19+((0,0,0.0),))
eq('beta leaves early',history[0].others[0][1],((7,8),)+(None,)*20)
eq('alpha last valid',history[0].others[-1][1],(None,)*20+((5,6),))
eq('inner slot track',history[0].others[1],('seat1',(None,)*20+((0,3),)))
print('BASE and TIME accepted')
seen=[]
for name,fields in ex.mutations():
    seen.append(name)
    try:
        test=adapter.adapt(*fields)
    except adapter.Missing as gap:
        got='missing '+str(gap)
    except api.Invalid as conflict:
        got='reject '+str(conflict)
    else:
        got='unexpected accept'
        if name=='E18':
            eq('E18 identity',(test.contract==c,test.history==history,test.menus[1:]==menus[1:]),(True,True,True))
            eq('E18 labels',states(test),('unknown','no','unknown'))
            eq('E18 report',test.missing,('menu','anchor-speed'))
            if test.menus[0].legal is None:got='keep unknown'
    eq(name,got,EXPECTED[len(seen)-1])
eq('exact cases',seen,['E%02d'%i for i in range(1,25)])
bindings('after')
print('end PC',datetime.now().astimezone().isoformat(),'checks',checks,'base=1 single-edits=24 PASS')
