"""A04 29Q5. Convert already isolated, authorized in-process reader returns.
No data file, reader callback, job, credential or export interface. The independent
batch scope, ordered contract, alias bindings and proof must come from custody.
"""
from dataclasses import dataclass, replace
from importlib import import_module
from pathlib import Path
from math import atan2, hypot, isfinite
from hashlib import sha256
import sys


def require(cond, why):
    if not cond:
        raise ValueError(why)


def num(x):
    return type(x) in (int,float) and isfinite(x)


@dataclass(frozen=True)
class BIndex:
    """One independently matched native B record. IDs include ego in slot zero.
    The slot and outside IDs correspond positionally to the independent Ref.
    """
    key: str
    superset_index: int
    pose: tuple
    slot_ids: tuple
    cand_ids: tuple
    ordered_members: tuple  # independent original aliases, ego then all non-ego IDs


@dataclass(frozen=True)
class BOrder:
    """Already joined B membership, not a ticket. No synthesized seed receipts."""
    scope: object
    batch: str
    history_origin: str
    native: tuple        # tuple[BIndex,...]
    evaluated: tuple     # (key, original superset index, lexical rank) per evaluated window


def _centres(data, prefix, ids):
    """Only the masked 21-by-39 isolated projection from the existing Slice contract."""
    slot = prefix == 's0'
    width = 32 if slot else len(ids)
    grid, masks = (data[prefix+k] for k in ('_obj_trajs','_obj_trajs_mask'))
    require(type(grid) is type(masks) is tuple and len(grid)==len(masks)==width,'track-axis')
    tracks=[]
    for j,(track,mask) in enumerate(zip(grid,masks)):
        require(type(track) is type(mask) is tuple and len(track)==len(mask)==21 and
                all(type(v) is bool for v in mask) and any(mask)==(j<len(ids)),'occupancy')
        ego=slot and j==0
        points=[]
        for t,(v,ok) in enumerate(zip(track,mask)):
            require(type(v) is tuple and len(v)==39,'column-axis')
            allowed=((0,1,32,33,34) if ego else (0,1,32)) if ok else ()
            require(all(x is None or k in allowed for k,x in enumerate(v)),'isolation')
            if not ok:
                points.append(None)
                continue
            require(num(v[32]) and abs(v[32]-(t-20)/10)<=1e-10,'clock')
            require(num(v[0]) and num(v[1]),'position')
            if not ego:
                points.append(v[:2])
                continue
            sn,cs=v[33:35]
            if sn is None and cs is None:
                yaw=None
            else:
                require(num(sn) and num(cs) and hypot(sn,cs)>0,'heading')
                yaw=atan2(sn,cs)
            points.append((v[0],v[1],yaw))
        if j<len(ids):
            tracks.append(tuple(points))
    return tuple(tracks)


def _swaps(api, row, ref, batch):
    """Use every supplied physical witness and its consumed sequence. Never infer yes."""
    witness=row.swaps
    if witness is None:
        return None
    require(type(witness) is api.Witness and witness.key==ref.key and witness.batch==batch
            and type(witness.pairs) is tuple,'witness')
    slots,outside=row.roster,row.outside
    n,m=len(slots)-1,len(outside)
    require(len(witness.pairs)==n*m,'coverage')
    result=[]
    for k,pair in enumerate(witness.pairs):
        require(type(pair) is tuple and len(pair)==4,'swap')
        tag,consumed,old,new=pair
        i,j=divmod(k,m)
        require(type(old) is type(new) is int and tag==f'R:{i+1}:{j}' and
                (old,new)==(slots[i+1],outside[j]),'pair-order')
        require(type(consumed) is tuple and all(type(x) is int for x in consumed)
                and consumed==slots[:i+1]+slots[i+2:]+(new,),'consumed')
        result.append((ref.roster[i],ref.roster[n+j]))
    return tuple(result)


@dataclass(frozen=True)
class _Backend:
    report: object
    increment: object
    check: object


@dataclass(frozen=True)
class Bridge:
    history: object
    route: object
    native: object
    _backend: _Backend

    def _bind(self,target,source,proof):
        r=self.route
        r.validate(target)
        r.validate(source)
        require(target==source,'source-scope')
        require((target.domain,target.model)!=('WOMD','MTR'),'existing-mtr-port')
        require(not set(r.absent(proof)) & {'ordered','main_view','all_windows','full_pool','history_only'},
                'unproven-source')
        if target.model=='DenseTNT':
            require(target.view=='F0-29','dense-view')

    def _triple(self,target,original,inputs,proof):
        """Accept the independently checked history_d1 tuple, never a mixed reader."""
        h=self.history
        require(type(inputs) is tuple and len(inputs)==3,'reader-return')
        c,windows,menus=inputs
        h.exact(original,h.Contract)
        h.exact(c,h.Contract)
        dev=target.domain=='nuPlan_dev'
        require((c.domain,c.model)==(target.domain,target.model) and c==original and
                c.history_only is True and original.history_only is True,'original-contract')
        require(type(c.ordered) is type(windows) is type(menus) is tuple and
                len(c.ordered)==len(windows)==len(menus)>0,'all-windows')
        seen=set()
        for ref,w,m in zip(c.ordered,windows,menus):
            h.exact(ref,h.Ref)
            h.exact(w,h.Window)
            h.exact(m,h.Menu)
            require(ref.key not in seen and ref.key==w.key==m.key and ref.ego==w.ego and
                    (m.domain,m.model)==(target.domain,target.model),'original-order')
            seen.add(ref.key)
            require((h.text(ref.recording) and h.text(ref.vehicle_day)) if dev else
                    (ref.recording is None and ref.vehicle_day is None),'coverage-links')
            require(type(ref.roster) is tuple and ref.ego not in ref.roster and
                    h.unique(ref.roster) and type(w.others) is tuple and
                    tuple(v[0] for v in w.others)==ref.roster and
                    type(m.pre_count) is int and m.pre_count==len(ref.roster),'pool-order')
            require(proof.anchor_source or w.anchor_mps is None,'unbound-anchor')
            require(proof.legal_basis or m.legal is None,'unbound-menu')
        return inputs

    def convert_b(self,target,source,proof,original,index,rows):
        """Convert an independently bound formal-B projected Slice sequence to the
        ordinary tuple. This method neither accepts nor creates a toy Authority.
        """
        self._bind(target,source,proof)
        h,api=self.history,self.native
        require(target.model=='DenseTNT' and api is not None,'B-only')
        h.exact(original,h.Contract)
        require((original.domain,original.model)==('WOMD','DenseTNT') and
                original.history_only is True and original.history_n==21 and
                original.tick_s==.1,'B-contract')
        require(type(index) is BOrder and index.scope==source and type(index.batch) is str and index.batch and
                type(index.history_origin) is str and index.history_origin,'B-origin')
        require(type(rows) is type(index.native) is type(index.evaluated) is type(original.ordered) is tuple
                and len(rows)==len(index.native)==len(index.evaluated)==len(original.ordered)>0,'B-span')
        by_key={}
        for expected,row in zip(index.native,rows):
            require(type(expected) is BIndex and type(row) is api.Slice and
                    type(row.window_id) is str and row.window_id==row.scenario_id==expected.key and
                    row.window_id not in by_key and type(row.superset_index) is int and
                    type(expected.superset_index) is int and row.superset_index==expected.superset_index
                    and row.superset_index>=0,'B-native-order')
            require(type(row.anchor) is int and row.anchor==20 and type(row.pose) is tuple
                    and len(row.pose)==3 and all(map(num,row.pose)) and row.pose==expected.pose,'B-pose')
            ids,cand=row.roster,row.outside
            require(type(ids) is type(cand) is tuple and 1<=len(ids)<=32 and (not cand or len(ids)==32)
                    and type(row.sdc_id) is int and row.sdc_id==ids[0] and
                    all(type(x) is int for x in ids+cand+expected.slot_ids+expected.cand_ids)
                    and len(set(ids+cand))==len(ids+cand) and (ids,cand)==(expected.slot_ids,expected.cand_ids),
                    'B-pool')
            by_key[row.window_id]=(expected,row)
        ranks={k:i for i,k in enumerate(sorted(by_key,key=lambda v:v.encode('utf8')))}
        windows,menus=[],[]
        previous=-1
        for ref,coord in zip(original.ordered,index.evaluated):
            h.exact(ref,h.Ref)
            require(ref.key in by_key,'B-eval-key')
            expected,row=by_key[ref.key]
            require(type(expected.ordered_members) is tuple and
                    expected.ordered_members==(ref.ego,)+ref.roster,'B-alias-order')
            require(type(coord) is tuple and len(coord)==3 and type(coord[1]) is type(coord[2]) is int
                    and coord==(ref.key,row.superset_index,ranks[ref.key]) and row.superset_index>previous,
                    'B-eval-order')
            previous=row.superset_index
            data=row.past
            require(type(data) is dict and set(data)=={'id','pose','N','L','origin','speed','history'}
                    and data['origin']==index.history_origin and data['id']==ref.key
                    and data['pose']==row.pose,'history-binding')
            m,n=len(row.roster)-1,len(row.outside)
            require(type(data['N']) is type(data['L']) is int and (data['N'],data['L'])==(m+n,n)
                    and len(ref.roster)==m+n,'B-count')
            speed=data['speed']
            require(speed is None or (proof.anchor_source and num(speed) and speed>=0),'anchor')
            block=data['history']
            require(type(block) is dict and set(block)=={'slot_ids','cand_ids','s0_obj_trajs',
                    's0_obj_trajs_mask','cand_obj_trajs','cand_obj_trajs_mask'} and
                    (block['slot_ids'],block['cand_ids'])==(row.roster,row.outside)
                    and all(type(v) is int for v in block['slot_ids']+block['cand_ids']),'history-order')
            slots=_centres(block,'s0',row.roster)
            outside=_centres(block,'cand',row.outside)
            require(slots[0][-1] is not None and slots[0][-1][:2]==(0,0),'ego-anchor')
            tracks=tuple(zip(ref.roster,slots[1:]+outside))
            windows.append(h.Window(ref.key,ref.ego,tuple((t-20)/10 for t in range(21)),slots[0],speed,tracks))
            legal=_swaps(api,row,ref,index.batch)
            menus.append(h.Menu(ref.key,'WOMD','DenseTNT',m+n,ref.roster[:m],ref.roster[m:],legal))
        return self._triple(target,original,(original,tuple(windows),tuple(menus)),proof)

    def summarize(self,target,source,proof,original=None,inputs=None,*,offers=(),reused=None,
                  status=None,base=None,increment=None):
        """Single in-process handoff. Only provide an existing base or increment
        authenticated for this same scope. No supplied layer is regenerated.
        """
        self._bind(target,source,proof)
        r=self.route
        if inputs is not None:
            self._triple(target,original,inputs,proof)
            if any(m.legal is None for m in inputs[2]):
                proof=replace(proof,legal_basis=False)
        choice=r.choose(target,proof,offers)
        missing=set(choice.missing)
        producers={src for (src,path),(key,definition,deps) in r.catalog(target).items()
                   if src!='A32' and key in missing and not set(choice.gaps).intersection(deps)}
        if inputs is not None and base is None and '28D01' in producers:
            base=self._backend.report(*inputs)
        if inputs is not None and increment is None and '28E' in producers:
            # If only 28E is absent, prior descriptors cannot replace the intact base.
            require(type(base) is dict,'intact-base')
            increment=self._backend.increment(*inputs,base)
        return self._backend.check(target,proof,source=source,offers=offers,reused=reused,
                                   status=status,base=base,increment=increment)


def link(*,dense=False):
    """Bind existing ordinary modules in the calling process. No paths for data."""
    here=Path(__file__).resolve().parent
    data=(here/'records'/'sources.txt').read_bytes()
    require(sha256(data).hexdigest()=='8f2365d56f32a82841a283db92665d436c19cee8a6bfa3cfbbde9d37888c9988','manifest')
    lines=data.decode('utf8').splitlines()
    paths={}
    for n in [17,18,19,20,26]+([25,22] if dense else []):
        file,h=lines[n-1].split()
        path=here.parents[6]/file
        require(sha256(path.read_bytes()).hexdigest()==h,'module-digest')
        paths[n]=path
    saved=sys.path[:]
    try:
        sys.path[:0]=list(dict.fromkeys(str(p.parent) for p in paths.values()))
        modules={}
        for i,p in paths.items():
            mod=import_module(p.stem)
            require(Path(mod.__file__).resolve()==p.resolve(),'module-location')
            modules[i]=mod
        return Bridge(modules[17],modules[20],modules.get(22),
                      _Backend(modules[18].report,modules[19].increment,modules[26].check_cell))
    finally:
        sys.path[:]=saved

