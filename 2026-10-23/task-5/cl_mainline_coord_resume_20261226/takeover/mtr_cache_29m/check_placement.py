"""Supplementary local layout checks. Constructed sizes, no I/O beyond source."""
from dataclasses import replace
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from placement import place,Disk,SLOTS
assert __debug__ and len(sys.argv)==1


def check(name,a,b):
    print(name,'observed',a,'expected',b)
    assert a==b


def reject(name,f,why):
    try:
        f()
    except ValueError as err:
        check(name,str(err),why)
    else:
        check(name,'accepted',why)


g=2**30
d=4096
# Conservative planning caps for 3 side files, floating assumptions to replace by actual lengths.
cap = (4975485*15623, 3*g-8*2**20,2**20,7*2**20)
whole = dict.fromkeys(SLOTS,cap)
check('sidefile estimate total', sum(cap[1:]),3*g)
check('block maximum',cap[0],77732002155)
# The 46 GB reservations are illustrative pending development writes, once per old volume.
home=Disk('home',d,194055577600,10000,46000000000,3000,32*g,4096,6*g,d)
evo=Disk('evo',d,166962868224,10000,46000000000,3000,0,100,6*g,d)
third=Disk('optional',d,320*g,10000,0,0,0,100,4*g,d)
reject('two original volumes',lambda:place(whole,[home,evo]),'no whole-ledger placement')
where,use=place(whole,[home,evo,third])
check('whole counts',[list(where.values()).count(v) for v in ('home','evo','optional')],[1,1,4])
print('illustrative whole plan',where,'[required bytes, required inodes, byte slack, inode slack]',use)
charged=(cap[0]+4095)//4096*4096+3*g+4096
for disk,n in [(home,1),(evo,1),(third,4)]:
    check(disk.identity+' required',use[disk.identity][:2],
          (n*charged+disk.other+disk.overhead+disk.margin,5*n+disk.other_inodes+disk.overhead_inodes))
threshold=use['optional'][0]
reject('third short one',lambda:place(whole,[home,evo,replace(third,free=threshold-1)]),'no whole-ledger placement')
check('no repeat accounting',place(whole,[replace(home,free=home.free-home.other,other=0),evo,third])[1]['home'][2],use['home'][2])
reject('same volume aliases',lambda:place(whole,[third,third]),'duplicate physical volume')
reject('missing certificate',lambda:place({k:v for k,v in whole.items() if k!=SLOTS[1]},[home,evo,third]),'six ledgers and volumes required')
# Fabricated small sizes demonstrate the conditional compressed branch, not evidence for a ratio.
fake=dict.fromkeys(SLOTS,(27*g,*cap[1:]))
where,use=place(fake,[home,evo])
check('conditional two volumes',sorted(list(where.values()).count(v) for v in ('home','evo')),[3,3])
print('fabricated compressed example',where,'[required bytes, required inodes, byte slack, inode slack]',use)
# Six identical 5-inode ledgers cannot be fitted if one inode is missing on the only drive.
single=Disk('new',d,512*g,4096,0,0,32*g,4066,16*g,d)
z=place(whole,[single])[1]['new']
check('single 512GiB inclusive directories',z,(537258983424+6*4096,4096,12496830464-6*4096,0))
reject('inode short one',lambda:place(whole,[replace(single,inodes=4095)]),'no whole-ledger placement')
reject('missing reservation',lambda:replace(single,other=None),'missing or invalid integer')
print('complete')
