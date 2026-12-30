"""29L independent hand expectations. No imports from any producer or fixture."""
# Four columns in each count: slow, middle, fast, missing. Rows: all, yes, no, unknown.
Z = [0,0,0,0]
VECTORS = {
    'le14':  [[2,0,0,0], Z, [2,0,0,0], Z],
    '15-31': [[0,1,0,1], Z, [0,1,0,1], Z],
    'gt31':  [[2,1,2,1],[2,0,1,1], Z,[0,1,1,0]],
    '32-44': [[1,1,1,0],[1,0,1,0], Z,[0,1,0,0]],
    '45-64': [[1,0,1,0],[1,0,0,0], Z,[0,0,1,0]],
    '65+':   [[0,0,0,1],[0,0,0,1], Z, Z],
}
OLD = ('count.15-31.all','count.65+.eligible')
PENDING = (('near_eligible.metrics.brake',('independent-receipt',)),)
GAPS = ('anchor-speed','menu')
# Overall count, speed vector and distance statistics (n,missing,median,threshold counts).
COVER = {
    'all': (10,[4,2,2,2], (6,4,10,[1,2,4,6]), (8,2,2,[6,7,8,8])),
    'all_eligible': (4,[2,0,1,1], (3,1,5,[1,2,2,3]), (4,0,1.5,[3,4,4,4])),
    'near': (3,[3,0,0,0], (2,1,3.5,[1,2,2,2]), (2,1,1.5,[2,2,2,2])),
    'near_eligible': (2,[2,0,0,0], (2,0,3.5,[1,2,2,2]), (2,0,1.5,[2,2,2,2])),
}
DIST_Q = {
    'nearest_last':[2,2.15,2.75,6.25,10,17.5,20,20,20],
    'nearest_min':[1,1,1,1,2,2.75,8.25,9.65,10],
}
CROSS = [[0,0,2,0],[1,0,2,0],[2,4,0,2]]
HEAT = [[4,0,0,0,0,0],[2,0,0,0,0,0],[1,0,0,0,1,0],[1,0,0,0,0,1]]
GE = [Z,Z,[1,1,1,1],Z]
SPLIT = {'valid':1, 'q':[0.5]*9, 'speed_bins_share':[0,1,0]}
# The target layout is specified separately from the common catalog.
def names():
    targets = set()
    for g in (*COVER, *('by_womd_count.'+k+'.'+s for k in ('le14','15-31','gt31')
                       for s in ('all','eligible'))):
        for name in ('n','pool_x_status','speed_x_peak','speed_x_peak_ge'):
            targets.add(g+'.'+name)
        for name in ('speed','long_peak','brake','yaw_abs','lateral_peak','nearest_last',
                     'nearest_min','pool_count'):
            suffix = '.valid+q+speed_bins_share' if g.startswith('by_') and name=='speed' else ''
            targets.add(g+'.metrics.'+name+suffix)
    for k in VECTORS:
        for s in ('all','eligible','no','unknown'):
            targets.add('count.'+k+'.'+s)
    return targets
