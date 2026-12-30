"""One deterministic interface check. No reducers are called."""
from hashlib import sha256
import sys
from pathlib import Path
import json
here=Path(__file__).resolve().parent
common=here.parents[1]/'cl1329_keyan11/range_a04_28d_distance/history_d1.py'
def eq(label,x,y):
    print(label,'observed=',x,'expected=',y,flush=True)
    if type(x) is not type(y) or x!=y:
        raise SystemExit(1)
def pin(label):
    eq(label,sha256(common.read_bytes()).hexdigest(),'7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281')
pin('common.in')
sys.path[:0]=[str(here),str(common.parent)]
import dense_port as p
import history_d1 as h
eq('common.interface',Path(h.__file__).resolve()==common and h is p.h,True)
# Original z,a,m; independent index order m,z,a; independent UTF8 order a,m,z.
z,a,m='toy:z','toy:a','toy:m'
drivers=('toy:eZ','toy:eA','toy:eM')
slots=tuple('toy:s%d'%j for j in range(31))
extras=('toy:oC','toy:oA')
native=(p.Record(z,z,8,drivers[0],'toy:pZ',slots,extras),
        p.Record(a,a,12,drivers[1],'toy:pA',('toy:aOnly',),()),
        p.Record(m,m,3,drivers[2],'toy:pM',(),()))
refs=tuple(p.Record(*r) for r in native)
origin='toy:independent-past:K31'
auth=p.Authority('toy:A04:DenseTNT',('toy:B06:original','toy:B07:verified-join',
                  'toy:B08:two-volumes'),'toy:formal-B:cohort','toy:F0-29',
                  'toy:all-evaluated',refs,((m,3,1),(z,8,2),(a,12,0)),origin)
seconds=tuple(i/10 for i in range(-20,1))
axes='toy:past-only:0-20:m:rad:seconds:anchor-origin'
pad=p.Track(None,(False,)*21,(None,)*21)
def driver(who):
    return p.Track(who,(True,)*21,((0.,0.,None),)*21)
def obj(who,at_anchor=True):
    return p.Track(who,(True,)*20+(at_anchor,),((1.,0.),)*20+
                   (((1.,0.) if at_anchor else None),))
sz=(driver(drivers[0]),)+tuple(obj(s) for s in slots)
sa=(driver(drivers[1]),obj('toy:aOnly'))+(pad,)*30
sm=(driver(drivers[2]),)+(pad,)*31
known='toy:confirmed-K31-anchor-mps'
history=(p.Past(origin,axes,z,z,drivers[0],'toy:pZ',seconds,sz,
                (obj('toy:oC',False),obj('toy:oA')),known,1.),
         p.Past(origin,axes,a,a,drivers[1],'toy:pA',seconds,sa,(),known,0.),
         p.Past(origin,axes,m,m,drivers[2],'toy:pM',seconds,sm,(),None,None))
# Independent action witness uses actual left and right slices. Its supplied
# order must be preserved even where set membership alone is indistinguishable.
witness=tuple(p.Swap('R',slots[i],o,(drivers[0],)+slots[:i]+slots[i+1:]+(o,))
              for i in range(30,-1,-1) for o in extras)
proofs=(p.ActionSet(z,auth.batch,True,witness),
        p.ActionSet(a,auth.batch,True,()),p.ActionSet(m,auth.batch,None,None))
manual=json.loads((here/'manual_dense.json').read_text('utf8'))
def check(label,g=auth,n=native,b=history,q=proofs):
    out=None
    try:
        out=p.adapt(g,n,b,q)
        verdict='ready'
    except p.Stop as exc:
        verdict=str(exc)
    eq(label,verdict,manual.pop(label))
    return out

out=check('ready')
c,windows,menus=out.common()
eq('types',(type(c) is h.Contract,all(type(i) is h.Ref for i in c.ordered),
            all(type(i) is h.Window for i in windows),all(type(i) is h.Menu for i in menus)),
   (True,True,True,True))
eq('scope',(c.domain,c.model,c.tick_s,c.history_n,c.history_only),
   ('WOMD','DenseTNT',.1,21,True))
eq('coordinates',tuple(tuple(v) for v in out.positions),
   ((m,2,0,3,1),(z,0,1,8,2),(a,1,2,12,0)))
eq('aligned',tuple(tuple(i.key for i in seq) for seq in (c.ordered,windows,menus)),
   ((m,z,a),)*3)
eq('identities',tuple(w.ego for w in windows),('toy:eM','toy:eZ','toy:eA'))
eq('missing',out.missing,((m,'anchor_mps'),(m,'qualification')))
eq('no-fill',tuple(w.anchor_mps for w in windows),(None,1.,0.))
eq('physical',tuple(v.pre_count for v in menus),(0,33,1))
eq('no-padding',tuple(len(i.others) for i in windows),(0,33,1))
eq('order',tuple(j[0] for j in windows[1].others)==
   c.ordered[1].roster==slots+('toy:oC','toy:oA'),True)
eq('before-anchor',(windows[1].others[-2][1][19],windows[1].others[-2][1][20]),((1.,0.),None))
eq('no-transform',(windows[1].pose is sz[0].samples, windows[1].seconds is seconds,
                   windows[1].others[-2][1] is history[0].outside[0].samples),(True,True,True))
eq('three-states',(menus[0].legal,len(menus[1].legal),menus[2].legal),(None,62,()))
eq('witness-ends',(menus[1].legal[0],menus[1].legal[-1]),
   (('toy:s30','toy:oC'),('toy:s0','toy:oA')))
eq('witness-order',menus[1].legal==tuple((w.outgoing,w.incoming) for w in witness),True)
def first(items,value):
    return (value,)+items[1:]
def change_b(label,**changes):
    check(label,b=first(history,history[0]._replace(**changes)))
def change_q(label,**changes):
    check(label,q=first(proofs,proofs[0]._replace(**changes)))
check('old',g=auth._replace(branches=('toy:old',)+auth.branches[1:]))
check('view',g=auth._replace(view=None))
check('support',g=auth._replace(support='toy:replaceable-only'))
check('short',n=native[:-1])
check('swap',n=(native[1],native[0],native[2]))
check('lex',g=auth._replace(evaluated=((m,3,0),(z,8,2),(a,12,0))))
check('eval',g=auth._replace(evaluated=auth.evaluated[::-1]))
check('fixed',g=auth._replace(history_origin=None))
check('index',n=first(native,native[0]._replace(superset_index=12)))
check('identity',n=first(native,native[0]._replace(ego=drivers[1])))
check('unknown',q=proofs[:2]+(proofs[2]._replace(actions=()),))
check('span',q=proofs[1:])
change_b('mixed',origin='toy:mixed')
change_b('axis',axes='toy:model-normalized')
change_b('horder',key=a)
change_b('pose',pose='toy:pA')
change_b('future',seconds=seconds[:-1]+(.1,))
change_b('outside',outside=history[0].outside[:1])
change_b('order-pool',outside=history[0].outside[::-1])
change_b('false-speed',speed_origin=None)
change_b('anchor',slots=first(sz,sz[0]._replace(valid=(True,)*20+(False,),
                                                 samples=sz[0].samples[:-1]+(None,))))
change_b('missing-track',outside=first(history[0].outside,pad._replace(identity='toy:oC')))
change_b('mask',slots=first(sz,sz[0]._replace(valid=(1,)+(True,)*20)))
change_b('mask-values',outside=first(history[0].outside,
        history[0].outside[0]._replace(valid=(True,)*21)))
check('padding',b=(history[0],history[1]._replace(slots=sa[:-1]+(obj('toy:extra'),)),history[2]))
change_q('batch',batch='toy:other')
change_q('drop',actions=witness[:-1])
change_q('duplicate',actions=first(witness,witness[1]))
change_q('wrong-kind',actions=first(witness,witness[0]._replace(kind='O')))
change_q('sequence',actions=first(witness,witness[0]._replace(consumed=witness[0].consumed[::-1])))
change_q('unverified',certified=None)
check('missing-wide',q=first(proofs,p.ActionSet(z,auth.batch,None,None)))
missing=check('missing-large',q=(p.ActionSet(z,auth.batch,None,None),proofs[1],proofs[2]))
eq('no-inference',missing.menus[1].legal is None and (z,'qualification') in missing.missing,True)
eq('unvisited',len(manual),0)
pin('common.out')
print('DENSE_ADAPTER_COMPLETE')
