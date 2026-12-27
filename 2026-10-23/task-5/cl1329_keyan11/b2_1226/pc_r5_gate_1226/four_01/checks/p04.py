"""Check the consumer itself against raw keys, independent bits and hand labels."""
from collections import Counter
from math import isfinite

def boundary(arm,observed,want,eq):
    eq(arm+'.length',len(observed),len(want))
    for i,val in enumerate(want):
        eq(arm+'.gate.'+str(i),observed[i],val)

def check(raws,rows,used,hand,eq):
    required=tuple(raw['key'] for raw in raws)
    eq('raw.unique',len(set(required)),len(required))
    eq('rows.keys',Counter(r['key'] for r in rows),Counter(required))
    eq('consumer.keys',set(used),set(required))
    bykey={r['key']:r for r in rows}
    for raw in raws:
        key=raw['key']
        tag=key[2]
        ref=hand[tag]
        r=bykey[key]
        eq(tag+'.source',(r['m'],r['h']),ref)
        for i,arm in enumerate(('S','G')):
            score=r['s' if arm=='S' else 'g']
            eq(tag+'.threshold.'+arm,isfinite(score) and score>raw[arm][2],ref[i])
        eq(tag+'.actual',used[key][:2],ref)
        eq(tag+'.same',used[key][:2],(r['m'],r['h']))
        eq(tag+'.group',used[key][2],tag)
    eq('counts',Counter(v[2] for v in used.values()),Counter(hand.keys()))
