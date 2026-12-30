from math import sqrt
import numpy as np
from pathlib import Path
from hashlib import sha256
import sys
print('numpy', np.__version__, 'Python',sys.version)
print('4 types with probability 1/4. Duplicate equally within each of five folds, all seeds and both speed groups; 30 identical frames. First coordinate only. Synthetic teacher equals target, cheap arms identically zero.')
print('Refit w >= 0 with absolute error. Enumerate all breakpoints. Independent verification by sum of piecewise slopes.')
s=np.array([1.,1.,0.,0.])
e=1/sqrt(20)
for name,z in [('scaled',(1+sqrt(.1))*s),('dispersed',np.array([1+e,1-e,e,e]))]:
 print(name,'actions',z)
 im=1-np.sum((s-z)**2)/np.sum(s**2)
 print('imitation',im,'expected 0.9')
 ws=[0.]+sorted(set(v/x for x,v in zip(z,s) if x>0))
 l=lambda w:np.mean(abs(s-w*z))
 losses=[l(w) for w in ws]
 opt=ws[int(np.argmin(losses))]
 rec=1-l(opt)/l(0)
 print('candidate weights',ws,'mean absolute losses',losses)
 print('best weight',opt,'recovery',rec,'expected analytic',1. if name=='scaled' else (1-e)/(1+e))
 slopes=[np.mean(np.sign((x+y)/2*z-s)*z) for x,y in zip(ws,ws[1:]+[ws[-1]+1]) if x!=y]
 print('slope intervals',slopes,'expect negative then positive')
 print('fixed weight shortfall E|s-z|',l(1),'weighted shortfall',l(opt),'baseline',l(0))
print('A single group with two types of unit motion and two zero motions; a perfect predictor in the class is allowed by the prior. Both imperfect students are functions of type alone. No learned weights or real examples accessed.')
for p in [r'cl_mainline_private_20261226\cl_dg_1227\speed_mix_check.py',r'cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md']:
 print('background',p,sha256(Path(p).read_bytes()).hexdigest())