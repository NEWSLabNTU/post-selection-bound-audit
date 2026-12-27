"""Arithmetic only for the reviewer's new paper examples. No external inputs."""
from fractions import Fraction as F
from collections import Counter

def avg(xs):
    return sum(xs, F(0)) / len(xs)

# Constant collinear offsets in mm. S chooses from the actual replacements.
u = 5
menu = (1, 4)
winner = min(menu, key=lambda d: abs(4 - d))
def gain(x, d):
    return abs(u-x) - abs(u-x-d)
def fixed(x):
    return gain(x, winner)
print('Selected key position', menu.index(winner), 'displacement', winner)
print('S alone, fixed after correction, oracle after correction', fixed(0),fixed(4),max(gain(4,d) for d in (0,)+menu))
assert (fixed(0), fixed(4), max(gain(4,d) for d in (0,)+menu)) == (4,-2,1)
for name, mask, target in [('CG',(1,0,1),(0,F(-4,3))),('N6',(0,1,0),(2,F(-2,3)))]:
    xs=[fixed(4*bit) for bit in mask]
    both=[x*bit for x,bit in zip(xs,mask)]
    print(name, xs, both, 'means', avg(xs),avg(both))
    assert (avg(xs),avg(both)) == target
# Read off the independent hand table. Slot 4 is replaceability.
table={'A':(1,1,1,1),'B':(2,0,4,1),'C':(0,0,0,1),'D':(0,0,0,0),'E':(3,0,3,1)}
for sample,expected in [('ABCDE',(6,1,8,4)),('AABDE',(7,2,9,4)),('AABDD',(4,2,6,3))]:
    n=Counter(sample)
    values=tuple(sum(n[k]*r[j] for k,r in table.items()) for j in range(4))
    assert values==expected
    a,overlay,upper,eligible=values
    print(sample,'amounts, H, eligible',values,'all',F(a,len(sample)),F(overlay,len(sample)),
          'eligible',F(a,eligible),F(overlay,eligible),'S/H',F(a,upper))
# Pre-write reference held apart. Earliest maximizer wins.
arms=('C','CG','N1','N2','N3','N4','N5','N6')
before=(1,3,1,1,1,1,1,3)
after=(1,2,1,1,1,1,1,3)
choice=lambda a: arms[a.index(max(a))]
print('pre-write reference',choice(before),'post-write damaged',choice(after))
assert choice(before)=='CG' and choice(after)=='N6'
print('Paper examples verified. No experimental results or authorization.')
