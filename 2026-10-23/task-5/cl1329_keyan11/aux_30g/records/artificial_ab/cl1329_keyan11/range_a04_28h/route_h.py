"""28H. Plan against synthetic field descriptors only. No payloads or I/O."""
from dataclasses import dataclass, fields
import re

def require(ok, code):
    if not ok:
        raise ValueError(code)

def exact(x, cls):
    require(type(x) is cls and set(vars(x)) == {f.name for f in fields(cls)}, 'schema')

def symbol(s):
    return type(s) is str and bool(re.fullmatch(r'@[A-Za-z0-9_]+',s))

@dataclass(frozen=True)
class Scope:
    domain: str
    model: str
    batch: str
    view: str
    order: str
    pool: str

@dataclass(frozen=True)
class Proof:
    # Independently supplied flags, not inferred from agreement of totals.
    ordered: bool
    main_view: bool
    all_windows: bool
    full_pool: bool
    history_only: bool
    anchor_source: bool
    legal_basis: bool

@dataclass(frozen=True)
class Offer:
    scope: Scope
    source: str
    path: str
    definition: str
    binding: str        # symbolic identity of the projected field
    receipt: bool
    proof: Proof

@dataclass(frozen=True)
class Choice:
    reuse: tuple         # (logical field, producer, original path)
    pending: tuple       # (logical field, tuple of reasons)
    missing: tuple       # required but not offered
    gaps: tuple          # omissions at intake, even if no offers arrived

def validate(s):
    exact(s,Scope)
    require(type(s.model) is str and type(s.domain) is str and
            ((s.domain=='WOMD' and s.model in ('AutoBot','NDPNet','Wayformer','MTR','DenseTNT'))
             or (s.domain=='nuPlan_dev' and s.model in ('AutoBot','Wayformer','MTR'))),'cell')
    require(all(symbol(v) for v in (s.batch,s.order,s.pool)),'scope')
    if s.domain=='WOMD' and s.model in ('AutoBot','NDPNet'):
        require(s.view==('F0-29' if s.model=='NDPNet' else 'F0'),'view')
    else:
        require(symbol(s.view) or s.view in ('F0','F0-29'),'view')  # supplied registry, no inferred default

def absent(p):
    exact(p,Proof)
    require(all(type(b) is bool for b in vars(p).values()),'proof')
    return tuple(k for k,b in vars(p).items() if not b)

COARSE=('le14','15-31','gt31')
FINE=('32-44','45-64','65+')
STATUS=('all','eligible','no','unknown')
SUPPORT=('all','all_eligible','near','near_eligible')
METRICS=('speed','long_peak','brake','yaw_abs','lateral_peak','nearest_last','nearest_min','pool_count')
SPEED='windows|non_ego_pre|anchor_mps|[0,.5),[.5,5),[5,inf),missing'
LAST=('paired_centres_anchor_only','object_last_valid_to_fixed_origin')
MINIMUM=('paired_centres_history_including_anchor','object_valid_to_fixed_origin')

def catalog(s):
    """A unit is an indivisible typed field or vector. Dotted path uses source axis labels."""
    validate(s)
    dev=s.domain=='nuPlan_dev'
    routes={}
    def put(source,path,logical,meaning,needs=()):
        require((source,path) not in routes,'duplicate-definition')
        routes[source,path]=(logical,meaning,needs)
    for group in SUPPORT:
        req=tuple(k for k,on in (('legal_basis',group.endswith('eligible')),
                                  ('anchor_source',group.startswith('near'))) if on)
        for name in ('n','pool_x_status','speed_x_peak','speed_x_peak_ge')+METRICS:
            key=group+'.'+('metrics.' if name in METRICS else '')+name
            need=set(req)
            if name=='pool_x_status':need.add('legal_basis')
            if name.startswith('speed'):need.add('anchor_source')
            meaning={'nearest_last':LAST[dev],'nearest_min':MINIMUM[dev]}.get(name,name)
            basis=('actual' if dev else 'coarse')+'|'+group+'|'+meaning
            if group.startswith('near'):basis+='|anchor_mps<.05'
            if name in METRICS:basis+='|own_valid+missing'+('|top1' if dev else '')
            put('28D01',key,key,basis,tuple(sorted(need)))
    if not dev:
        # Complete metric and coverage bundles are distinct from the speed-bin vector.
        for axis in COARSE:
            for status in STATUS[:2]:
                root='by_womd_count.'+axis+'.'+status+'.'
                for name in ('n','pool_x_status','speed_x_peak','speed_x_peak_ge')+METRICS:
                    sub=('metrics.' if name in METRICS else '')+name
                    _,definition,needs=routes['28D01',('all' if status=='all' else 'all_eligible')+'.'+sub]
                    if name=='speed':
                        sub+='.valid+q+speed_bins_share'
                        definition=status+'|anchor_mps|valid+q+speed_bins_share'
                    put('28D01',root+sub,root+sub,axis+'|'+definition,needs)
    for axis in (('actual',) if dev else COARSE+FINE):
        for status in STATUS:
            logical='count.'+axis+'.'+status
            needs=('anchor_source',)+(() if status=='all' else ('legal_basis',))
            meaning=SPEED+'|'+axis+'|'+status
            if dev:
                put('28E','counts.actual.*.'+status,logical,meaning,needs)
                continue
            if axis in COARSE and status in STATUS[:2]:
                path='by_womd_count.'+axis+'.'+status+'.metrics.speed.speed_bins_n+missing'
                put('28D01',path,logical,meaning,needs)
            elif axis in COARSE:
                tag=('0-14','15-31','32+')[COARSE.index(axis)]
                put('28E','counts.coarse_no_unknown.'+tag+'.'+status,logical,meaning,needs)
            else:
                put('28E','counts.inside_gt31.'+axis+'.'+status,logical,meaning,needs)
            if s.model in ('AutoBot','NDPNet'):
                put('A32','models.'+s.model+'.'+axis+'.'+status,logical,meaning,needs)
    return routes

def choose(target,proof,offers):
    """No matching by values. D/E before A32. No common-cube or decile aliases."""
    routes=catalog(target)
    gaps=absent(proof)
    require(type(offers) is tuple,'offers')
    need={v[0] for v in routes.values()}
    waiting={}
    picks={}
    for o in offers:
        exact(o,Offer)
        validate(o.scope)
        require(o.scope==target,'scope')
        require(type(o.path) is str and type(o.source) is str and
                (o.source,o.path) in routes,'route')
        key,meaning,extra=routes[o.source,o.path]
        require(type(o.definition) is str and o.definition==meaning,'definition')
        require(symbol(o.binding) and type(o.receipt) is bool,'binding')
        causes=(set(gaps)|set(absent(o.proof))) & (
            {'ordered','main_view','all_windows','full_pool','history_only'}|set(extra))
        if not o.receipt:causes.add('independent-receipt')
        if causes:
            waiting.setdefault(key,set()).update(causes)
            continue
        if key in picks:
            require(picks[key].binding==o.binding,'conflicting-fields')
            if picks[key].source!='A32':continue
        picks[key]=o
    held=tuple((k,tuple(sorted(waiting[k]))) for k in sorted(waiting.keys()-picks.keys()))
    chosen=tuple((k,picks[k].source,picks[k].path) for k in sorted(picks))
    return Choice(chosen,held,tuple(sorted(need-picks.keys()-waiting.keys())),gaps)
