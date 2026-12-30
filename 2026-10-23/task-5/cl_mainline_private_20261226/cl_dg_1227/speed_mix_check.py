"""Window-weighted sums of the layer means in table B3-3 (file named below); nuPlan counts typed from QUESTION.md 2026-12-20 lines 18-20."""
import re,sys
import numpy as np
T={};cur=None
for s in open(sys.argv[1],encoding="utf-8"):
    if s.strip() in("**NDPNet**","**AutoBot**"): cur=s.strip("* \n")
    if re.match(r"\| v\d \|",s) and cur:
        c=[x.strip() for x in s.split("|")[1:-1]]
        T.setdefault(cur,[]).append([float(c[1])]+[float(re.match(r"-?[\d.]+",x).group()) for x in c[2:10]])
for k in T:
    A=np.array(T[k]);n=A[:,0];N6,S,d=A[:,5],A[:,7],A[:,8]
    for nm,q in(("S-CG",d),("S-N6",S-N6)):
        lo=(n[:3]*q[:3]).sum();al=(n*q).sum()
        print(f"{k} {nm} low3={lo/n[:3].sum():.3f} other7={(al-lo)/n[3:].sum():.3f} all={al/n.sum():.3f} low3_share_of_total={lo/al:.3f} low3_window_share={n[:3].sum()/n.sum():.3f}")
