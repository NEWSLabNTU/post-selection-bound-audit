"""Independent structural oracle for the new NM adapter; never calls a reducer."""
from math import pi
from cases_nm28h import fixture, mutations
from nm28h import adapt_nm
import history_d1 as H

# Independent hand commitments, not derived from the adapter or its output.
KEYS = ('symbol-Z', 'symbol-A', 'symbol-M')
NATIVE = tuple(('u31 u30 u29 u28 u27 u26 u25 u24 u23 u22 u21 u20 u19 u18 u17 u16 '
                'u15 u14 u13 u12 u11 u10 u09 u08 u07 u06 u05 u04 u03 u02 u01').split())
ROSTER = ('b-out',) + NATIVE + ('a-out',)
COVERAGE = (('rec-mint','day-blue'), ('rec-gold','day-pink'), ('rec-mint','day-blue'))
CLOCK = (-2.,-1.9,-1.8,-1.7,-1.6,-1.5,-1.4,-1.3,-1.2,-1.1,-1.,
         -.9,-.8,-.7,-.6,-.5,-.4,-.3,-.2,-.1,0.)
CODES = {
    'view':'full-order', 'full':'full-order', 'sub':'window-support',
    'index':'build-index', 'order':'history-key', 'dup':'duplicate-key',
    'anchor':'history-key', 'record':'day-key', 'day':'day-proof',
    'day-unbound':'day-proof', 'batch':'day-batch',
    'mixed':'pure-history', 'manifest':'input-binding', 'shard':'input-binding',
    'clock':'history-grid', 'ego':'ego-anchor', 'native-mask':'s0-empty',
    'outside-mask':'cand-empty', 'mask-type':'cand-mask', 'axis':'cand-grid',
    'speed':'native-speed', 'pool':'full-pool', 'roster':'pre-cap-roster',
    'ego-count':'pre-cap-size', 'outside-order':'cand-identity',
    'consumed':'outside-identity', 'pad':'occupied-padding',
    'model':'menu-cell', 'window':'menu-key', 'missing-edit':'menu-coverage',
    'self':'R-index', 'pair':'R-identity', 'post':'R-post',
    'unknown-to-empty':'unbound-edits', 'empty-unproved':'unbound-edits',
}


def verify(check):
    sample = fixture()
    c, windows, menus = adapt_nm(*sample)
    check('P1 classes', (type(c) is H.Contract, type(c.ordered) is tuple,
          type(windows) is tuple, type(menus) is tuple, all(type(x) is H.Ref for x in c.ordered),
          all(type(x) is H.Window for x in windows), all(type(x) is H.Menu for x in menus)), (True,)*7)
    check('P1 cell', (c.domain, c.model, c.history_only), ('nuPlan_dev','MTR',True))
    check('P1 build and two streams', tuple(tuple(t.key for t in branch)
          for branch in (c.ordered, windows, menus)), (KEYS, KEYS, KEYS))
    check('P1 ego', tuple((r.ego, w.ego) for r,w in zip(c.ordered, windows)), (('ego','ego'),)*3)
    check('P2 coverage', tuple((r.recording, r.vehicle_day) for r in c.ordered), COVERAGE)
    check('P3 time', (c.history_n, c.tick_s, all(w.seconds == CLOCK for w in windows)), (21,.1,True))
    check('P3 valid positions only', all(w.pose == ((-7,1,pi/2),None)+((0,0,0),)*19
          for w in windows), True)
    check('P3 anchor speed independent', tuple(w.anchor_mps for w in windows), (7.,None,0.))
    check('P3 native and outside', all(
          w.others[0] == ('b-out',(None,(6,2))+(None,)*19) and
          w.others[1] == ('u31',((1,-1),)*20+(None,)) and
          w.others[-1] == ('a-out',((-9,4),)*21) and
          all(w.others[32-j] == ('u%02d'%j, ((32-j,-1),)*21) for j in range(1,31))
          for w in (windows[0], windows[2])), True)
    check('P3 padded slots excluded', windows[1].others == (('red',((1,7),)*21),), True)
    pools = (ROSTER, ('red',), ROSTER)
    check('P4 independent rosters', tuple(r.roster for r in c.ordered) == pools, True)
    check('P4 tracks in roster order', tuple(tuple(p for p,_ in w.others) for w in windows)==pools, True)
    check('P4 original sizes and ego exclusion',tuple(m.pre_count for m in menus),(33,1,33))
    check('P4 native versus external', (tuple(m.selected for m in menus) == (NATIVE,('red',),NATIVE),
          tuple(m.outside for m in menus) == (('a-out','b-out'),(),('a-out','b-out'))), (True,True))
    wanted = tuple(pair for name in NATIVE for pair in ((name,'a-out'),(name,'b-out')))
    check('P5 actual R identities; signed empty; unknown',
          tuple(m.legal for m in menus)==(wanted,(),None),True)
    check('P5 existing menu interface only',tuple(H.eligibility(c,r,m)
          for r,m in zip(c.ordered, menus)),(0,1,2))
    # Failure is accepted only at the designated structural check.
    names = []
    for name, changed in mutations(sample):
        names.append(name)
        try:
            adapt_nm(*changed)
        except H.Invalid as exc:
            decision = str(exc)
        else:
            decision = 'unexpected acceptance'
        check('single change '+name,decision,CODES[name])
    check('case names complete and unique',tuple(names)==tuple(CODES),True)
    check('fixture unchanged',sample==fixture(),True)
    return len(names)
