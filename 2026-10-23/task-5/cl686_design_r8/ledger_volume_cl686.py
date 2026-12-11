# Bytes needed to keep xy of the first 30 frames as float32 per action, for 6 kept modes vs all 64 queries.
# Action counts are read from the stored output of count_forwards_cl684.py (not typed here).
import re,sys
t=open(sys.argv[1],encoding='utf-8').read()
n=int(re.search(r'NUPLAN_DEV K=31 batch=128 \{"actions": (\d+)',t).group(1))
w=int(re.search(r'WOMD K=31 batch=128 \{"actions": (\d+)',t).group(1))
for name,a in (('NUPLAN_DEV',n),('WOMD',w)):
    for q in (6,64):
        b=a*q*30*2*4
        print('%s actions=%d queries=%d bytes=%d GiB=%.1f'%(name,a,q,b,b/2**30))
