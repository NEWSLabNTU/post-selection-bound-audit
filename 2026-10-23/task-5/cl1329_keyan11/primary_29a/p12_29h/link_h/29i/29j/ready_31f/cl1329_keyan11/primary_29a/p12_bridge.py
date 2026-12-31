"""P12 local rehearsal. No reader, file, model, label, log or network API.

run() uses a closed factory. The internal adapter is for ALREADY separated
column projections, never a filter for an opened scoring product. top_m and
cal_m are synthetic extra columns, NOT inferred from mode IDs or utilities.
"""
import hashlib
import numpy as np
import book16 as old

__all__ = ['run']


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def _fold(key):
    return int(hashlib.sha256(('womd-fold-v1|' + key).encode()).hexdigest(),16) % 5


def _fields(row, names):
    require(type(row) is dict and all(type(k) is str for k in row)
            and set(row)==set(names.split()),'columns')


def _roster(slots, outside):
    require(type(slots) is tuple and type(outside) is tuple,'objects')
    live=tuple(x for x in slots if x is not None)
    require(live and slots==live+(None,)*(len(slots)-len(live)),'padding')
    require(all(type(k) in (int,str) and k!='' for k in live+outside),'object-key')
    def key(x):
        try:return str(int(x))
        except ValueError:return str(x)
    objects=tuple(map(key,live+outside))
    require(len(objects)==len(set(objects)),'duplicate-object')
    return live


def _layout(cell, row):
    common='slots outside top_m cal_m'
    if cell=='AutoBot':
        _fields(row,common+' scenario_id fold action_ids')
    elif cell=='Wayformer':
        _fields(row,common+' b7')
    else:
        _fields(row,common+' id index fold actions')
    outs=row['outside']
    ids=_roster(row['slots'],outs)
    n,m=len(ids)-1,len(outs)
    pairs=tuple((i,j) for i in range(1,n+1) for j in range(m))
    if cell=='AutoBot':
        wid=row['scenario_id']
        acts=row['action_ids']
        require(acts and all(type(a) is tuple and len(a)==3 and
                all(type(t) is int for t in a) for a in acts),'action-ids')
        require(acts[0][0]==0 and all(a[0] in (1,2) for a in acts[1:]),'ab-kind')
        rr=tuple(j for j,a in enumerate(acts) if a[0]==2)
        actual=tuple(acts[j][1:] for j in rr)
        require(len(actual)==len(pairs) and set(actual)==set(pairs),'ab-replacements')
        length=len(acts)
    elif cell=='Wayformer':
        wid,size=row['b7']
        require(type(size) is int and m==size and (not m or n==31),'pool')
        length=1+n+n*m
        rr=tuple(range(1+n,length))
        actual=pairs
    else:
        wid=row['id']
        acts=row['actions']
        length=1+2*n+n*m
        require(len(acts)==length and acts[0][0]=='S0' and
                all(a[0]=='D' for a in acts[1:1+n]) and
                all(a[0]=='O' for a in acts[1+n+n*m:]),'T1-block')
        rr=tuple(range(1+n,1+n+n*m))
        require(all(tuple(acts[j])==('R',i,k) for j,(i,k) in zip(rr,pairs)),'T1-order')
        actual=pairs
    require(type(wid) is str and wid,'window')
    fold=_fold(wid)
    if cell!='Wayformer':
        require(type(row['fold']) is int and row['fold']==fold,'fold')
    actions=tuple((ids[i],outs[j]) for i,j in actual)
    return wid,fold,length,rr,actions


def _coords(v,shape,why):
    require(type(v) is np.ndarray and v.dtype==np.float64 and v.shape==shape
            and np.isfinite(v).all(),why)
    return v


def _project(data):
    """Original physical positions retained. No target argument or scalar gain."""
    _fields(data,'cell seed geometry edition rows axis offsets')
    cell=data['cell']
    require(type(cell) is str and cell in old.NAMES,'cell')
    require(type(data['edition']) is str and data['edition']==
            ('B' if cell=='DenseTNT' else 'toy-'+cell),'edition')
    require(type(data['seed']) is int and data['seed'] in range(3),'seed')
    geometry=data['geometry']
    require(type(geometry) is str and geometry in ('axial','plane'),'geometry')
    out=[]
    last=None
    offsets=[0]
    for row in data['rows']:
        wid,fold,length,rr,actions=_layout(cell,row)
        if cell in ('DenseTNT','NDPNet'):
            index=row['index']
            require(type(index) is int and (last is None or index>last),'index')
            last=index
        offsets.append(offsets[-1]+length)
        top=_coords(row['top_m'],(length,30,2),'top-shape')
        cal=_coords(row['cal_m'],(30,2),'cal-shape')
        if geometry=='axial':
            require((top[:,:,1]==0).all() and (cal[:,1]==0).all()
                    and (top==top[:,:1]).all() and (cal==cal[:1]).all(),'axial')
        # Gather by original row, never by rank or by action score.
        delta=(top[list(rr)]-top[0])*1000.
        out.append(dict(key=wid,fold=fold,rows=rr,actions=actions,
                        native=top[0]*1000.,cal=cal*1000.,d=delta))
    ids=tuple(x['key'] for x in out)
    require(ids and ids==data['axis'] and len(set(ids))==len(ids),'order')
    require(data['offsets']==(tuple(offsets) if cell=='AutoBot' else None),'offsets')
    return out


def _toy(cell,seed,geometry):
    """Artificial geometry only. No arm record, target, error or label field."""
    rows=[]
    offsets=[0]
    axis=('toy-left','toy-right','toy-empty')
    for i,wid in enumerate(axis):
        n=31 if cell=='Wayformer' else 2
        slots=tuple(range(100,101+n))
        outside=() if i==2 else (800,) if cell=='Wayformer' else (800,801)
        pairs=[(p,q) for p in range(1,n+1) for q in range(len(outside))]
        row=dict(slots=slots,outside=outside)
        if cell=='AutoBot':
            acts=[(0,0,0)]+[(1,p,0) for p in range(1,n+1)]
            acts.extend((2,p,q) for p,q in reversed(pairs))
            row.update(scenario_id=wid,fold=_fold(wid),action_ids=tuple(acts))
        elif cell=='Wayformer':
            acts=[('S0',)]+[('D',p) for p in slots[1:]]+[('R',p,q) for p,q in pairs]
            row.update(b7=(wid,len(outside)))
        else:
            acts=[('S0',)]+[('D',p) for p in range(1,n+1)]
            acts.extend(('R',p,q) for p,q in pairs)
            acts.extend(('O',p) for p in range(1,n+1))
            row.update(id=wid,index=20+i,fold=_fold(wid),actions=tuple(acts))
        offsets.append(offsets[-1]+len(acts))
        native=np.zeros((30,2))
        native[:,0]=2.+i+seed/8.
        if geometry=='plane':native[:,1]=1.+seed/4.
        top=np.repeat(native[None],len(acts),axis=0)
        top[1:,:,0]-=0.25               # deletion or O must never enter the menu
        for j in range(len(pairs)):
            r=1+n+j
            top[r]=native
            if geometry=='axial':
                top[r,:,0]+=(j+1)/8.
            else:
                # Two nonparallel actions; the leading displacement turns at frame 16.
                top[r,:15,j%2]+=(j+1)/8.
                top[r,15:,1-j%2]+=(j+1)/8.
        cal=native.copy()
        cal[:,0]+=0.5
        row.update(top_m=top,cal_m=cal)
        rows.append(row)
    return dict(cell=cell,seed=seed,geometry=geometry,rows=rows,axis=axis,
                edition='B' if cell=='DenseTNT' else 'toy-'+cell,
                offsets=tuple(offsets) if cell=='AutoBot' else None)


def _length(t):
    return np.hypot(t[...,0],t[...,1]).mean(axis=-1)


def _exercise(data,world):
    require(type(world) is str and world in old.WORLDS,'world')
    clean=_project(data)
    require(data['axis']==('toy-left','toy-right','toy-empty'),'toy-axis')
    axial=data['geometry']=='axial'
    result=[]
    wire=[]
    for i,row in enumerate(clean):
        d=row['d']
        # Targets are created here and only here, after structural validation.
        y=row['cal'].copy()
        if i==0 and world in ('direct','both'):
            y[:15,0]-=250.
            y[15:,0 if axial else 1]-=250.
        if i==1 and world in ('move','both'):
            y+=d[0]
        u=y-row['cal']
        gain=_length(u)-_length(u-d)
        best=max(0.,float(gain.max())) if len(d) else 0.
        result.append(dict(**row,u=u,H_C=best))
        if axial:
            p=float(row['native'][0,0])
            actions=tuple(('replace',j+1,p+float(t[0,0])) for j,t in enumerate(d))
            # Empty representative and donor columns are unused at the projection boundary.
            wire.append((i,row['fold'],1,int(i==0),p,float(row['cal'][0,0]),
                         float(y[0,0]),actions,-1,(),0.))
    if axial:
        back=old.adapt(data['cell'],tuple(wire))
        live=[x for x in result if len(x['d'])]
        require(np.array_equal(back['i'],[0,1]) and
                np.array_equal(back['f'],[x['fold'] for x in live]) and
                np.array_equal(back['d'],[x['d'][:,0,0] for x in live]) and
                np.array_equal(back['u'],[x['u'][0,0] for x in live]),'axial-bridge')
    return tuple(result)


def run(cell,seed,geometry,world,*,ledger='internal',demo=None,target=None):
    """Closed selector. No external rows, strings-as-paths, callbacks or target overrides."""
    require(type(ledger) is str and ledger=='internal','ledger')
    require(demo is None,'demo')
    require(target is None,'target')
    require(type(cell) is str and cell in old.NAMES,'cell')
    require(type(seed) is int and seed in range(3),'seed')
    require(type(geometry) is str and geometry in ('axial','plane'),'geometry')
    require(type(world) is str and world in old.WORLDS,'world')
    return _exercise(_toy(cell,seed,geometry),world)
