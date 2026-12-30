"""New common six-window example, encoded once per native producer in memory.
The two legal witnesses are format-specific. There are no actual data dependencies.
"""
# Hand layout in evaluation order. rank is the lexical rank, not the row index.
# label, rank, pre-cut non-ego count, independent speed, only object frame, nearest x
TABLE = (('z',5,14,0.,19,-1.), ('a',0,31,.5,19,-1.), ('m',3,32,.045,20,2.),
         ('b',1,45,5.,20,10.), ('y',4,65,None,20,6.), ('c',2,15,.05,20,4.))
NATIVE = (2,5,3,0,4,1)
# Independent hand declarations for the complete physical R grids.
SPLIT = ((14,0),(31,0),(31,1),(31,14),(31,34),(15,0))
POSE = (0.,0.,0.)
HISTORY = 'toy:independent-past:K31'
BATCH = 'toy:formal-B:cohort'
PRIOR = {'count.gt31.all':[1,0,1,1]}
STATUS = [[0,0,1,0],[1,0,2,0],[2,3,0,0]]


def key(i):
    return 'toy:q4:'+TABLE[i][0]


def positions(i, member):
    _,_,n,_,frame,x = TABLE[i]
    xy = [None]*21
    if member == 0:
        xy[18] = (-3. if i==3 else -4.,0.)
        xy[19] = None if i==1 else (-2.,0.)
        xy[20] = (0.,0.)
    elif member is not None:
        # The last ranked actor is the closest. In high bands it sits outside the slots.
        xy[frame] = (x if member==n else 30.,0.)
    return tuple(xy)


def credentials(port):
    r = port.route
    proof = r.Proof(True,True,True,True,True,True,True)
    if port.model == 'MTR':
        s = r.Scope('WOMD','MTR','@Q4','F0','@assessed','@precut')
    else:
        s = r.Scope('WOMD','DenseTNT','@formalB','F0-29','@B4order','@K31pre')
    path = 'by_womd_count.gt31.all.metrics.speed.speed_bins_n+missing'
    name,definition,_ = r.catalog(s)['28D01',path]
    if name != 'count.gt31.all':
        raise ValueError('old-count-axis')
    old = r.Offer(s,'28D01',path,definition,'@count_'+port.model,True,proof)
    return s,proof,(old,)


def mtr_batch(port):
    mt = port.adapter
    source = port.route.Scope('WOMD','MTR','@Q4','F0','@assessed','@precut')
    refs, fields = [],[]
    def label(j): return 'actor'+str(j)
    for i,(_,rank,n,speed,_,_) in enumerate(TABLE):
        m,k = SPLIT[i]
        roster = tuple(label(j) for j in range(1,n+1))
        slots = tuple(label(j) for j in range(m+1))+(None,)*(31-m)
        outside = tuple(label(m+1+j) for j in range(k))
        signed = tuple((label(a),label(b)) for a in range(1,m+1) for b in range(m+1,n+1))
        refs.append(mt.Original(key(i),key(i),2*i+3,rank,label(0),roster,slots,outside,signed))
        def track(j):
            xy=positions(i,j)
            return mt.Track(label(j),tuple(p is not None for p in xy),xy)
        inside = tuple(track(j) for j in range(m+1))+(None,)*(31-m)
        candidates = tuple(track(j) for j in range(m+1,n+1))
        actions = ((0,None,None),)+tuple((1,j,None) for j in range(1,m+1))
        actions += tuple((2,j,c) for j in range(1,m+1) for c in range(k))
        heading = tuple(None if p is None else (0.,1.) for p in positions(i,0))
        velocity = None if speed is None else (speed,0.)
        fields.append(mt.Fields('@Q4',key(i),key(i),2*i+3,rank,roster,inside,candidates,
                                tuple(range(-2000,1,100)),heading,velocity,actions))
    receipt = mt.Receipt('WOMD','MTR','@Q4',True,True,True,True,tuple(refs))
    return port.producer.Batch(source,receipt,tuple(fields))


def dense_track(i,j):
    frames, mask = [],[]
    for t,p in enumerate(positions(i,j)):
        f = [None]*39
        mask.append(p is not None)
        if p is not None:
            f[0],f[1]=p
            f[32]=(t-20)/10
            if j==0:
                f[33:35]=[0.,1.]
        frames.append(tuple(f))
    return tuple(frames),tuple(mask)


def dense_rows(port):
    api, dp = port.producer, port.adapter
    def label(j): return 'toy:o'+str(j)
    refs, rows = [],[]
    for i in NATIVE:
        _,_,n,speed,_,_ = TABLE[i]
        m,k=SPLIT[i]
        refs.append(dp.Record(key(i),key(i),2*i+3,label(0),
                              'toy:pose:0x0.0p+0,0x0.0p+0,0x0.0p+0',
                              tuple(label(j) for j in range(1,m+1)),
                              tuple(label(m+1+j) for j in range(k))))
        slots=tuple(range(min(n,31)+1))
        cand=tuple(range(32,n+1))
        h={'slot_ids':slots,'cand_ids':cand}
        for tag,ids in [('s0',slots+(None,)*(32-len(slots))),('cand',cand)]:
            pairs=[dense_track(i,j) for j in ids]
            h[tag+'_obj_trajs']=tuple(x for x,y in pairs)
            h[tag+'_obj_trajs_mask']=tuple(y for x,y in pairs)
        data=dict(id=key(i),pose=POSE,N=n,L=k,origin=HISTORY,speed=speed,history=h)
        actions=tuple((f'R:{slot}:{c}',slots[:slot]+slots[slot+1:]+(incoming,),outgoing,incoming)
                      for slot,outgoing in enumerate(slots[1:],1) for c,incoming in enumerate(cand))
        rows.append(api.Slice(key(i),key(i),0,20,POSE,slots,cand,2*i+3,data,
                              api.Witness(key(i),BATCH,actions)))
    eval_order=tuple((key(i),2*i+3,row[1]) for i,row in enumerate(TABLE))
    authority=dp.Authority('toy:A04:DenseTNT',
                           ('toy:B06:original','toy:B07:verified-join','toy:B08:two-volumes'),
                           BATCH,'toy:F0-29','toy:all-evaluated',tuple(refs),eval_order,HISTORY)
    return authority,tuple(rows)

