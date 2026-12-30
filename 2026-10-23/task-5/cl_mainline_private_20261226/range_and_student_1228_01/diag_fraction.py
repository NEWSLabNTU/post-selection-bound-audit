from itertools import product
from fractions import Fraction as Q
import numpy as np
for y in product((-1,1),repeat=5):
 a=np.array(y,float)
 print(y, 'out-of-fold raw', a[1:].mean(), np.mean([np.delete(a,[0,f]).mean() for f in range(1,5)]), 'two exclusions fraction', sum(Q(sum(y[1:])-y[f],3) for f in range(1,5))/4, 'target fraction',Q(sum(y[1:]),4))