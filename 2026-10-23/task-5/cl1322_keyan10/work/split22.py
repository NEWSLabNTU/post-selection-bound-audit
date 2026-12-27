from c22 import *
d0,d1=85069283328,30887596032
d1-=8896417792+512000000
floor=[32000000000,17000000000]
cap=[(free-floor[d]-512000000-5858*4095)//5845 for d,free in enumerate((d0,d1))]
N=3299254
lo,hi=max(0,N-cap[1]),min(N,cap[0])
target=min(hi,max(lo,(N+cap[0]-cap[1])//2))
assert min(cap)>0 and sum(cap)>=N+65536
assert target==N
print("Illustration, no new competing writes. Not site admission or index read.")
print("D0 and D1 after reserving 07 payload and 512 MB",d0,d1)
print("D1-only 08 threshold",floor[1]+512000000+19296333824)
print("capacities in actions",cap,"D0 bounds and target",lo,hi,target)
print("all D0 feasible since full set reachable; residuals",d0-floor[0]-512000000-19296333824,d1-floor[1]-512000000)
print("Before either PLAN or a new index read reassess commitments, actual loads, peak, floors and any need for approved alternative.")
