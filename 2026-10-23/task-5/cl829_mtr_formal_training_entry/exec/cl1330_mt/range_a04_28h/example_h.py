"""Fixed fictitious fields for the MTR 28H route only. No shared computations."""
from dataclasses import replace
from mtr_projection_h import Receipt, Original, Fields, Track

MEMBERS=tuple('seat'+str(n) for n in range(1,32))
ALL=('beta',)+MEMBERS+('alpha',)
SEATS=('car',)+MEMBERS
PAIR_RECEIPT=tuple(p for k in MEMBERS for p in ((k,'alpha'),(k,'beta')))
CLOCK=tuple(-2000+i*100 for i in range(21))
BEGIN=(True,)+(False,)*20
END=(False,)*20+(True,)
BOTH=(True,)+(False,)*19+(True,)
EGO=Track('car',BOTH,((-2,0),)+(None,)*19+((0,0),))
INNER=tuple(Track(key,END,(None,)*20+((i,3),)) for i,key in enumerate(MEMBERS))
ALPHA=Track('alpha',END,(None,)*20+((5,6),))
BETA=Track('beta',BEGIN,((7,8),)+(None,)*20)
ANGLE=((0,1),)+(None,)*19+((0,1),)
SOURCE = Receipt('WOMD','MTR','violet',True,True,True,True,(
    Original('z','lake',2,2,'car',ALL,SEATS,('alpha','beta'),PAIR_RECEIPT),
    Original('a','hill',5,0,'car',('seat1',),('car','seat1')+(None,)*30,(),()),
    Original('m','isle',9,1,'car',ALL,SEATS,('alpha','beta'),None)))
KEYS = (((0,None,None),) + tuple((1,j,None) for j in range(1,32)) +
        tuple((2,j,c) for j in range(1,32) for c in (0,1)))
FIRST=Fields('violet','z','lake',2,2,ALL,(EGO,)+INNER,(ALPHA,BETA),
             CLOCK,ANGLE,(3,4),KEYS)
SECOND=Fields('violet','a','hill',5,0,('seat1',),
              (EGO,INNER[0])+(None,)*30,(),CLOCK,ANGLE,None,((0,None,None),(1,1,None)))
LAST=Fields('violet','m','isle',9,1,ALL,(EGO,)+INNER,(ALPHA,BETA),
            CLOCK,ANGLE,(0,0),KEYS)
FIELDS=(FIRST,SECOND,LAST)


def mutations():
    def ref(j, **change):
        rows=SOURCE.ordered
        return replace(SOURCE,ordered=rows[:j]+(replace(rows[j],**change),)+rows[j+1:]), FIELDS
    def data(j, **change):
        return SOURCE, FIELDS[:j]+(replace(FIELDS[j],**change),)+FIELDS[j+1:]
    yield 'E01', (replace(SOURCE,independent=False),FIELDS)
    yield 'E02', (replace(SOURCE,full=False),FIELDS)
    yield 'E03', (replace(SOURCE,primary=False),FIELDS)
    yield 'E04', (replace(SOURCE,history_only=False),FIELDS)
    yield 'E05', (SOURCE,(SECOND,FIRST,LAST))
    yield 'E06', ref(1,key='z')
    yield 'E07', data(1,batch='orange')
    yield 'E08', data(1,source_pos=6)
    yield 'E09', data(0,ranking=('alpha',)+MEMBERS+('beta',))
    yield 'E10', ref(0,roster=ALL[:-1])
    yield 'E11', data(0,outside=(BETA,ALPHA))
    yield 'E12', data(0,actions=KEYS[:-1])
    yield 'E13', data(0,actions=KEYS[:32]+((2,0,0),)+KEYS[33:])
    yield 'E14', ref(0,signed_pairs=())
    yield 'E15', data(0,outside=(replace(ALPHA,xy=None),BETA))
    yield 'E16', data(0,outside=(ALPHA,replace(BETA,valid=None)))
    yield 'E17', data(0,millis=CLOCK[:-1]+(100,))
    yield 'E18', data(0,actions=None)
    yield 'E19', data(0,outside=(ALPHA,replace(BETA,xy=(None,)*21)))
    yield 'E20', ref(0,slots=('car',None)+MEMBERS[1:])
    yield 'E21', data(0,outside=(None,BETA))
    yield 'E22', data(0,actions=KEYS[:32]+((2,1,2),)+KEYS[33:])
    yield 'E23', data(1,actions=((0,None,None),(2,1,None)))
    yield 'E24', ref(1,slots=('other','seat1')+(None,)*30)
