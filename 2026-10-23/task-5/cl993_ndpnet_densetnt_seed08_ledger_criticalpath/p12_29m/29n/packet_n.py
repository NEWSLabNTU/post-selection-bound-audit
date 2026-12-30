"""Reused Dense F0-29 numerical code with common column aliases and type identity."""
from dataclasses import dataclass
from hashlib import sha256
import json
import math
import numpy as np
import r9_n as r9
import intake_h as intake
import common_link as link
from shared_target import _fixed as fixed
def need(test, reason):
    if not test:
        raise ValueError(reason)

SEEDS = (20261006, 20261007, 20261008)
MODEL = 'DenseTNT'
VIEW = 'F0-29'
# Positional aliases for the original 18 context fields, never a new feature order.
COLUMNS = tuple((name, VIEW) for name in (
    *(f'context[{i}]' for i in range(18)), 'N/100', 'L/100', 'speed',
    'x10', 'y10', 'x20', 'y20', 'x30', 'y30', 'sd_x30', 'sd_y30'))
MEMBERS = ('native','cache','features') + tuple(
    f'{s}.{item}' for s in SEEDS for item in ('manifest','index','stream'))

def fields(d, names, err):
    need(type(d) is dict and all(type(k) is str for k in d) and set(d)==set(names.split()), err)


def _object(pairs):
    d = dict(pairs)
    need(len(d) == len(pairs), 'duplicate-key')
    return d


def _constant(_):
    raise ValueError('json-constant')


def read_json(raw):
    return json.loads(raw.decode('utf-8'), object_pairs_hook=_object, parse_constant=_constant)


def rows(raw):
    return [read_json(line) for line in raw.splitlines()]


def sha(x):
    return sha256(x).hexdigest()


def identity(x):
    return sha(r9.r.encode(x))


def is_pin(x):
    return type(x) is str and len(x)==64 and all(c in '0123456789abcdef' for c in x)


def series(x, n):
    return type(x) is list and len(x)==n and all(
        type(v) in (int,float) and math.isfinite(v) for v in x)

def _unique(raw, name, keys, why):
    found = {}
    for row in rows(raw):
        fields(row,keys,why)
        w = row[name]
        need(type(w) is str and w and w not in found, 'coverage')
        found[w] = row
    return found


def roster(plan, data):
    # The three packets are separate projections. In particular the historical
    # branch is NOT a decoder for the original unrestricted history object.
    native = _unique(data['native'],'window_id',
                     'window_id scenario_id roster outside sdc_id anchor pose actions','native-fields')
    cache = _unique(data['cache'],'window_id',
                    'window_id scenario_id status superset_index','cache-fields')
    hist = _unique(data['features'],'id','id fold speed context N L eligible_context history','history-fields')
    need(native and native.keys()==cache.keys()==hist.keys(), 'coverage')
    meta = {}
    for w, r in native.items():
        c, x = cache[w], hist[w]
        ids, out = r['roster'],r['outside']
        need(type(ids) is list and ids and type(out) is list and
             all(type(i) is int for i in ids+out), 'roster')
        n,L = len(ids)-1,len(out)
        need(type(r['sdc_id']) is int and r['sdc_id']==ids[0] and w==r['scenario_id']==c['scenario_id']
             and c['status']=='cached' and type(r['anchor']) is int and r['anchor']==20
             and series(r['pose'],3), 'native')
        need(0<=n<=31 and (not L or n==31) and len(set(ids+out))==1+n+L
             and type(r['actions']) is int and r['actions']==1+2*n+n*L, 'roster')
        need(type(c['superset_index']) is int and c['superset_index']>=0, 'indices')
        h=x['history']
        fields(h, 'slot_ids cand_ids','history-subfields')
        need(h['slot_ids']==ids and h['cand_ids']==out
             and all(type(i) is int for i in h['slot_ids']+h['cand_ids']), 'history-order')
        need(type(x['N']) is int and type(x['L']) is int and (x['N'],x['L'])==(n+L,L)
             and x['eligible_context'] is bool(L), 'counts')
        need(type(x['fold']) is int and x['fold']==r9.r.fold(w)==intake.bridge._fold(w), 'fold')
        need(series([x['speed']],1) and x['speed']>=0, 'speed')
        need(series(x['context'],18), 'context')
        meta[w]=dict(id=w,slots=ids,outside=out,index_number=c['superset_index'],
                     actions=r['actions'],origin=r['pose'][:2],heading=r['pose'][2],
                     speed=x['speed'],context=np.asarray(x['context'],dtype=np.float64),fold=x['fold'])
    need(len({v['index_number'] for v in meta.values()})==len(meta),'indices')
    lexical = {k:i for i,k in enumerate(sorted(meta,key=lambda k:k.encode('utf-8')))}
    axis = tuple(sorted(meta,key=lambda k:meta[k]['index_number']))
    need(axis==plan['axis'], 'axis')
    need(identity([[w,meta[w]['index_number'],lexical[w]] for w in axis])==plan['order_sha'],'order-sha')
    need(identity([[w,meta[w]['fold']] for w in axis])==plan['folds']
         and set(m['fold'] for m in meta.values())==set(range(5)), 'fold-sha')
    anchors = tuple(identity([w,native[w]['sdc_id'],20,native[w]['pose']]) for w in axis)
    need(anchors==plan['anchors'], 'anchors')
    return meta, axis, anchors
def _packet(m, ordinal, z, part, payload, ref, physical, s0_f0):
    w = m['id']
    fields(z, 'window_id start rows physical_sha256 key_sha256 bytes_sha256 full_sha256','index-fields')
    need(type(z['start']) is int and type(z['rows']) is int and
         (z['window_id'],z['start'],z['rows'])==(w,ordinal,m['actions']), 'span')
    need(sha(payload)==z['bytes_sha256'],'slice')
    need(is_pin(z['physical_sha256']) and is_pin(z['full_sha256']) and
         part==(ordinal,m['actions'],z['physical_sha256'],z['bytes_sha256'],z['full_sha256']), 'parts')
    need(r9.key_hash(m,ref['seed'],MODEL,ref['checkpoint'],ordinal)==z['key_sha256'], 'key')
    table = r9.block(payload,m,ordinal,MODEL)
    actions = []
    packet = []
    for (code,label,used,old,new), row in zip(r9.r.physical(m),table,strict=True):
        material = [MODEL,ref['seed'],ref['checkpoint'],w,w,m['slots'][0],20,
                    m['origin']+[m['heading']],label,used,old,new]
        raw = json.dumps(material,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
        physical.update(sha256(raw).digest())
        packet.append((code,row['xy'],row['scores'],int(row['top'])))
        actions.append(code)
    checked,origin,rot,native,X = r9.r.prepare_scene(m,packet,r9.r.MODELS[MODEL])
    # Preserve both blocks only in the original identity check, not in the P12 view.
    s0_f0.update(w.encode()+native.tobytes())
    if m['outside']:
        for name in ('geometry','log'):
            s0_f0.update(X[name].tobytes())
    # All rows have been checked. Only S0 and legitimate replacements enter P12.
    # No call to the old toy adapter, which requires artificial calibration fields.
    ids = intake.bridge._roster(tuple(m['slots']),tuple(m['outside']))
    fold = m['fold']
    n, L = len(ids)-1, len(m['outside'])
    pos = tuple(range(1+n,1+n+n*L))
    pairs = tuple((old,new) for old in ids[1:] for new in m['outside'])
    need(tuple(actions[j] for j in pos)==tuple(('R',i,k) for i in range(1,n+1) for k in range(L))
         and pos==tuple(i for i,a in enumerate(actions) if a[0]=='R'), 'physical-order')
    def top(i):
        _,xy,_,best=checked[i]
        return (xy[best]-origin) @ rot
    s0 = top(0)
    menu = np.asarray([top(i) for i in pos],dtype=np.float64).reshape(-1,30,2)
    base = fixed(s0*1000.)
    delta = fixed((menu-s0)*1000.)
    need(np.isfinite(base).all() and np.isfinite(delta).all(), 'coordinates')
    return intake.Item(w,fold,pos,pairs,base,delta,fixed(X['geometry'])),fixed(s0),fixed(menu)


@dataclass(frozen=True)
class Projection:
    cell: intake.Cell
    view: world.link.View
    s0: np.ndarray
    menus: tuple
