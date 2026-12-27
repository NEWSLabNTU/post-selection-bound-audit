"""Unrun, in-memory fixture. Inject the reviewed numpy and wfledger.history.
No data arguments, model, RNG, filesystem, real identity, credentials or device.
"""
def rows():
    for i in range(101):
        outside = 0 if i == 100 else 1+i//25
        occupied = 31 if outside else 1
        key = dict(recording_id=f'SYNTH_ONLY_{i:03d}',anchor_us=2000000,center_id='ego')
        yield i,key,occupied,outside


def census_inputs(census):
    """Mock post-enumeration inputs, not evidence for the DB or AutoBot reader."""
    left, right, reference = [], [], []
    for i,k,_,_ in rows():
        key=census.key(k['recording_id'],k['anchor_us'],k['center_id'])
        left.append(dict(key=key,sid=f'{i:016x}',start=0,bits=[1]*30))
        right.append(dict(key=key,sid=f'{i:016x}',start=0,bits=[1]*30))
        reference.append(key)
    return left,right[::-1],reference


def windows(np, history):
    """Four positive-L strata plus a compact two-slot window, with distinct histories."""
    for i,key,n,L in rows():
        ids=['ego']+[f'a{j:02d}' for j in range(1,n+1)]
        native=dict(obj_trajs=np.zeros((32,21,39),np.float32),
                    obj_trajs_mask=np.zeros((32,21),bool),
                    obj_trajs_pos=np.zeros((32,21,3),np.float32),
                    obj_trajs_last_pos=np.zeros((32,3),np.float32),
                    map_polylines=np.zeros((384,30,29),np.float32),
                    map_polylines_mask=np.zeros((384,30),bool),
                    track_index_to_predict=np.array(0,np.int64))
        native['map_polylines'][0,:,0]=np.arange(30,dtype=np.float32)
        native['map_polylines'][0,:,3]=1
        native['map_polylines_mask'][0]=True
        pool={}
        for j,name in enumerate(ids+[f'z{a:02d}' for a in range(L)]):
            row={field:np.zeros_like(native[field][0]) for field in history.AGENT_FIELDS}
            track=row['obj_trajs']
            track[:,0]=j+(np.arange(21,dtype=np.float32)-20)/8
            track[:,1]=i/16
            track[:,3:6]=[4,2,1]
            row['obj_trajs_mask'][:]=True
            row['obj_trajs_pos'][:]=track[:,:3]
            row['obj_trajs_last_pos'][:]=track[-1,:3]
            if j<=n:
                for field in row:
                    native[field][j]=row[field]
            pool[name]=row
        w=history.build_window(key,key.copy(),f'SYNTH_DAY_{i:03d}','original',
                               ids+[None]*(31-n),native,pool)
        if len(w.actions)!=1+n*(1+L):
            raise ValueError('fixture action count')
        yield w
