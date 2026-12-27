from context9 import *
# Static arithmetic only. No live data, placement, copy or vote on entry.
N=3299254
width=5845
outrows=[('obs','copies','pending_training','root_target_rows','vol_1_left_before_rounding_B','to_20GB_B','basis')]
for k in ['YS00','YT00']:
    f0,f1=[int(row(k,i).split()[3]) for i in (15,16)]
    for c in [3,2]:
        def cap(f,leave,train):
            return (f-leave-train-512000000-c*5858*4095)//(c*width)
        a,b=cap(f0,30000000000,0),cap(f1,15000000000,896234890)
        lo=max(0,N-b);hi=min(N,a)
        assert lo<=hi
        target=min(hi,max(lo,(N+a-b)//2))
        left=f1-(N-target)*c*width
        outrows.append((k,c,True,target,left,left-20000000000,'Free bytes proxy. Before exact window placement and peak. Quota not certified.'))
        if k=='YS00' and c==3:assert left==19242545554
        print(k,c,target,left,left-20000000000)
tab('work/volumes.tsv',outrows)
