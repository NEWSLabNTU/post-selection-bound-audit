from math import comb,ceil
from pathlib import Path
import json,random
n=718
seed=2026121506
p=random.Random(seed).sample(range(n),n)
k=ceil(0.01*n)
m=next(i for i in range(1,n+1) if 20*comb(n-k,i)<=comb(n,i))
with (Path(__file__).parent/'sample82.json').open('x') as f:json.dump(dict(seed=seed,N=n,draw=p[:32],k=k,m=m,false_negative=comb(n-k,m)/comb(n,m)),f,sort_keys=True)
print(seed,p[:32],k,m,comb(n-k,m)/comb(n,m))
