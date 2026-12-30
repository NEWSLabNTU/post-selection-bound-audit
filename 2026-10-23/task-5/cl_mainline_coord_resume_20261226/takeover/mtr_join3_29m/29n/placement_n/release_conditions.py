"""29N portable arithmetic scenarios. Never reads a ledger or a site.
The #12823 base is after dev06/07 copies and before any dev08 copy.
Return credits are counterfactual, never changes or authorizations.
"""
from hashlib import sha256
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0,str(here))
if sha256((here/'capacity.py').read_bytes()).hexdigest()!='e90ceda30106d43005427a97679005e931730e62fd8f415c726a4a52791a8cb8':
    raise RuntimeError('source')
import capacity as c

BASE=(194048991232,166958366720)
INODES=(231163740,117022553)
CONTROL=(268435456,0)
WORK={'HH':(64382402560,43116478464),
      'HE/EH':(53883658240,53615222784),
      'EE':(43384913920,64113967104)}
G=1<<30
N=4975485
BODY=N*c.UNIT
DEV8=(46000000000,46000000000)
NIL=(0,0)
RAW=(BODY,)*6
RESERVES=(38*G,6*G)
SIDES=(3212836864,1048576,7340032)

def pair(a):
    if len(a)!=2 or not all(type(n) is int and n>=0 for n in a):
        raise ValueError('byte pair')
    return tuple(a)

def charge8(state):
    # Neither unmade files nor files written then returned are a credit.
    if state in ('unmade-uncommitted','made-returned'):
        return NIL
    if state=='pending-or-retained':
        return DEV8
    raise ValueError('dev08 state')

def external_need(counts):
    if sum(pair(counts))!=6:
        raise ValueError('six slots')
    unit=80953233408
    return tuple(res + n * unit for n,res in zip(counts,RESERVES))

def run(credit,work,d8,more=NIL,bodies=RAW):
    """Hypothesis based on the old fixed snapshot, no quota inference.
    credit is an illustration for the four old copies only. Work and more
    include charges not yet reflected in BASE. For an updated observed sample
    use capacity.py directly with zero credit and updated outstanding amounts.
    """
    vals=tuple(map(pair,(credit,work,more)))
    current=tuple(a+b for a,b in zip(BASE,vals[0]))
    disks={}
    for i,d in enumerate(('home','evo')):
        # Inode charges for the development classes are artificial placeholders.
        p={'prior06_07':(work[i],int(work[i]>0)),
           'dev08_ledgers':(charge8(d8)[i],int(charge8(d8)[i]>0)),
           'dev08_work':(more[i],int(more[i]>0)),
           'other':NIL,'overhead':((32*G,4096),(0,100))[i]}
        disks[d]={'available':(current[i],INODES[i]),'quota':(current[i],INODES[i]),
                  'liabilities':p,'block':4096,'directory':4096,'margin':6*G}
    if len(bodies)!=6:
        raise ValueError('six sizes')
    # The previous module requires six lengths. These are test numbers only.
    z=c.decide({'source':'measured','mode':'old','actions':N,'disks':disks,
                'files':{name:(n,*SIDES) for name,n in zip(c.SLOTS,bodies)}})
    room=tuple(v['stage'][0] for v in z['volumes'].values())
    nfit=tuple(r//80953233408 for r in room)
    return dict(free_before_dev=current,after_all_fixed=room,raw_count=nfit,
                equal_body=z['equal_body_limit'],equal_split=z['split'],
                plan=z['plan'],used=z['used'],fits=z['fit_under_inputs'],
                explicit_fiction=True,authorization=z['authorization'])
