"""The student's true miss of the conditional mean, with the redraws' own noise made small: prior_share.py with 800 redraws a window in place of 80. Made-up data only.
python prior_share_exact.py N: N batches a world"""
import os
import sys
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); f = os.path.join(here, 'prior_share.py'); src = open(f).read(); assert src.count('R = 80;') == 1
S = {'__name__': 'ps', '__file__': f}; exec(compile(src.replace('R = 80;', 'R = 800;'), 'ps', 'exec'), S); 

def one(j): return S['one'](j)


if __name__ == '__main__':
    from multiprocessing import Pool
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    with Pool(2) as pool:
        for name in ('own .3', 'own .2', 'a product of two prior features, .2'):
            q = pool.map(one, [(name, i) for i in range(N)]); a = lambda k: np.mean([o[k] for o in q])
            print("%s, %d batches: loss gap %.2f mm; mean length of the student's true miss %.2f mm, root mean square with the redraws' noise taken off %.2f mm; charged without labels %.1f mm" % (name, N, a('gap'), a('budget'), a('miss'), a('charge')), flush=True)
