"""Offline checks. Use the four preserved administrative byte counts only."""
from pathlib import Path
from hashlib import sha256
from itertools import product
import re
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
def check(tag,obs,exp):
    print(tag,'observed',obs,'expected',exp)
    if obs!=exp:
        raise AssertionError(tag)

check('program',sha256((here/'release_conditions.py').read_bytes()).hexdigest(),
      'b22308282000802e8d727aa18cbee5428d6b4ca6d2b0f306c511f757f168310a')
import release_conditions as r
raw=(here/'records/copied_lines.txt').read_bytes()
check('copied excerpt',sha256(raw).hexdigest(),
      'c9e395b16a6948eefc0ba45e39d5f0e9ad179ac414e0c29bb49b2df6d86af355')
pat=r'^COPIED prod_(formal|certificate)_s0([67]) shards 2915 kept 0 bytes (457[0-9]+)$'
records=re.findall(pat,raw.decode('ascii'),re.MULTILINE)
check('four bytes rows', (len(records),len({(a,b) for a,b,_ in records})),(4,4))
old=tuple(int(s) for _,_,s in records)
check('total logical bytes',sum(old),183005033708)
check('independent rounded charge',
      sum((x+4095)//4096*4096 for x in (r.BODY,*r.SIDES,4096)),80953233408)
need=r.external_need((3,3))
returns=tuple(n-b for n,b in zip(need,r.BASE))
check('full 3+3 thresholds',need,(283661889536,249302151168))
check('3+3 credits needed',returns,(89612898304,82343784448))
check('pooled demand',sum(need),532964040704)
print('all splits, in order H/E, minimum net increase above snapshot to stage raw six')
for count in range(7):
    req=r.external_need((count,6-count))
    print('split',count,6-count,tuple(max(x-y,0) for x,y in zip(req,r.BASE)))

no='unmade-uncommitted'
back='made-returned'
still='pending-or-retained'
zero=r.NIL
def stage(tag,credit,work=zero,s8=back,extra=zero,fits=False):
    if sum(credit)>sum(old):
        raise ValueError('no post-snapshot credit')
    row=r.run(credit,work,s8,extra)
    print(tag,'illustrative old credits',credit,'work',work,'dev08',s8,
          'further costs',extra,'table',row)
    check(tag+' full-body fit and authority',(row['fits'],row['authorization']),(fits,False))
    return row
try:stage('bad credit',(sum(old),92000000000))
except ValueError as ex:check('unlanded extra credit',str(ex),'no post-snapshot credit')
else:raise AssertionError('double credit')
check('08 full cycle same fixed base charge as no 08',r.charge8(back),r.charge8(no))
check('08 still charged once',r.charge8(still),(46000000000,46000000000))
states=set()
for loc in product((0,1),repeat=4):
    by=tuple(sum(b for b,i in zip(old,loc) if i==d) for d in (0,1))
    counts=tuple(loc.count(i) for i in (0,1))
    states.add((counts,by))
for counts,credit in sorted(states):
    # Independent integer arithmetic across 0+6,...,6+0.
    feasible=[i for i in range(7) if all(a+b>=n for a,b,n in zip(r.BASE,credit,r.external_need((i,6-i))))]
    check('administrative allocation '+str(counts)+' '+str(credit),feasible,[3] if counts==(2,2) else [])
    row=stage('post-return '+str(counts),credit,fits=counts==(2,2))
    if counts==(2,2):
        check('after release split',row['equal_split'],(3,3))
        stage('four dev controls stay',credit,r.CONTROL,fits=True)
        stage('08 both still held',credit,s8=still)
        for key,carry in r.WORK.items():
            stage('work remains '+key,credit,carry)
check('distinct allocation amounts',len(states),9)
stage('no old credit, dev workspace free',zero)
stage('exact net thresholds',returns,fits=True)
stage('home short by one byte',returns,extra=(1,0))
stage('evo short by one byte',returns,extra=(0,1))
print('conditional study only. No copy release, site use or codec invocation.')
