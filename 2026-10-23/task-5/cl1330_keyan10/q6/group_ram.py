"""Planning arithmetic for 243 single-recording days, no data or evaluation.
Envelope for the index-generation phase in scene.paired using PCG64 and
32-bit multiply-high bounded draws, over every possible partition by city.
"""
import numpy as np
N=243
R=10000
z=np.random.PCG64(20261021).random_raw((N*R+512)//2).astype('<u8').view('<u4')
# No window keys, selected cases, outcomes or actual city counts enter.
# Bound rejections for any sequence of n<=243.  A discarded raw word
# must have product low half below 2**32 mod n, hence below n.
rejected=np.zeros(len(z),bool)
for n in range(2,N+1):
    rejected |= (z*np.uint32(n))<np.uint32((1<<32)%n)
if rejected.sum()>512:raise ValueError('raw slack')
# If n<=16, the entire city produces <=160000 indices. If n>16, every
# bucket lies within two adjacent bins of the partition into 16.
# Count all raw words, including those outside the actual city interval.
hist=np.bincount(z>>28,minlength=16)
peak=max(16*R,int((hist[:-1]+hist[1:]).max()))
v=peak*3*4*8
# Allow eight v-sized temporaries, both where arrays, masks, every
# city index, picks, and six complete total/count or result arrays.
total=8*v+2*N*R*8+v//8+N*R*4+peak*4+6*R*3*4*8
print('numpy',np.__version__,'words',len(z),'rejection union',int(rejected.sum()))
print('max draw count envelope',peak,'one array',v,'named bytes with scratch',total)
print('planning only. Not observed server RSS or an assertion of identical builds.')
