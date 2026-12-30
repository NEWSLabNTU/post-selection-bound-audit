"""Numeric fixtures. No production source or physical measurement is opened."""
import hashlib
import json
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))

def check(tag, got, want):
    print(tag, 'observed',got,'expected',want)
    if got!=want:
        raise AssertionError(tag)
check('source',hashlib.sha256((here/'capacity.py').read_bytes()).hexdigest(),
      'e90ceda30106d43005427a97679005e931730e62fd8f415c726a4a52791a8cb8')
import capacity as c

G=2**30
N=4975485
R=77732002155
S=(3*G-8*2**20,2**20,7*2**20)
Z=(0,0)
def disk(available,quota,carry,dev,control,margin,other=Z):
    return dict(available=available,quota=quota,block=4096,directory=4096,margin=margin,
                liabilities=dict(prior06_07=carry,dev08_ledgers=dev,dev08_work=Z,other=other,overhead=control))
def request(disks,bodies):
    priv='private' in disks
    return dict(mode='private' if priv else 'old',actions=N,disks=disks,
                files={s:(b,*S) for s,b in zip(c.SLOTS,bodies)},
                source='uncompressed_limit' if priv else 'measured')

def reject(title,q,why):
    try:c.decide(q)
    except ValueError as exc: check(title,str(exc),why)
    else:check(title,'accepted',why)

def primary():
    # Test fixture only. Quota is below nominal. Remaining unused commitment is not in the sample.
    nominal=(550*G,5000)
    pending=(2*G,200)
    quota=(514*G,4296)
    def sample(q):
        return request({'private':disk(nominal,q,Z,Z,(32*G,4066),16*G,pending)},[R]*6)
    ref=sample(quota)
    top=c.decide(ref)
    print('private synthetic terms',json.dumps(ref,sort_keys=True))
    print('private result',json.dumps(top,sort_keys=True))
    check('net private',top['volumes']['private']['after_other'],(512*G,4096))
    check('private raw need less pending',top['used']['private'][0]-pending[0],537259008000)
    check('private actual reserve',top['used']['private'][2:],(12496805888,0))
    check('requested usable',top['private_target'],True)
    smaller=c.decide(sample((quota[0]-1,quota[1])))
    check('quota short but raw can fit',(smaller['private_target'],smaller['fit_under_inputs']),(False,True))
    check('one unavailable inode',c.decide(sample((quota[0],quota[1]-1)))['fit_under_inputs'],False)
    reject('unverified quota',sample((None,quota[1])),'unknown or invalid integer')
    # Hypothetical subsequent 08 work on this same device, counted exactly once.
    ref['disks']['private']['liabilities']['dev08_work']=(12496805889,0)
    check('unfunded 08 risk',c.decide(ref)['fit_under_inputs'],False)

def old():
    # Old snapshot unverified quota. Simulate headroom at reported availability, not a clearance.
    base=[(194048991232,231163740),(166958366720,117022553)]
    ledger=(46000000000,1)
    for name,h,e,eq in [('HH',64382402560,43116478464,14628626432),
                        ('HE/EH',53883658240,53615222784,14566481920),
                        ('EE',43384913920,64113967104,13579419648)]:
        disks={k:disk(a,a,(carry,1),ledger,ov,6*G)
               for k,a,carry,ov in zip(('home','evo'),base,(h,e),((32*G,4096),(0,100)))}
        # 1 inode per unresolved class is a tiny artificial test fixture, not an estimate.
        print('old synthetic',name,'bytes/inodes',json.dumps(disks,sort_keys=True))
        doc=request(disks,[eq]*6)
        got=c.decide(doc)
        check('joint max '+name,got['equal_body_limit'],eq)
        check('works at bound '+name,got['fit_under_inputs'],True)
        check('increase all from one common size by 1 B '+name,
              c.decide(request(disks,[eq+1]*6))['fit_under_inputs'],False)
        print('whole volumes',name,got['split'],got['plan'],got['used'])
        for slot in c.SLOTS:
            print('individual',name,slot,'home/evo body ceilings and raw deficits',
                   [(v['slots'][slot]['raw_standalone'],v['slots'][slot]['extra_if_raw'])
                     for v in got['volumes'].values()])
        no_measurement=dict(doc,source='uncompressed_limit')
        reject('no six measured lengths '+name,no_measurement,'length evidence')
        # Two equal totals. One distribution fits, the other cannot fit a single file.
        a=request(disks,[12*10**9]*6)
        b=request(disks,[70*10**9]+[400000000]*5)
        check('pooled trap '+name,(c.decide(a)['fit_under_inputs'],c.decide(b)['fit_under_inputs']),(True,False))
        # A single additional byte on each receipt changes the rounded per-ledger overhead.
        wider=request(disks,[eq]*6)
        for key,files in list(wider['files'].items()):
            wider['files'][key]=(*files[:3],files[3]+1)
        check('larger common receipt '+name,c.decide(wider)['fit_under_inputs'],False)
    print('authority',got['authorization'])

primary()
old()
