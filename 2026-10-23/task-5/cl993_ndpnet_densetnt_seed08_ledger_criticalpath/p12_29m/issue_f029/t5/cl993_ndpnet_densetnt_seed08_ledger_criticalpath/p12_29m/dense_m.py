"""DenseTNT B adapter for 29M. Offline synthetic input only.

project accepts a separately supplied scope record and closed, no-label
in-memory projections. The caller's record is NOT a live credential. There
is no path, open-on-demand handle, truth/score provider or fit callback.
The only I/O by this module is verification/import of ordinary source.
"""
from dataclasses import dataclass, field
from hashlib import sha256
import json
import math
from pathlib import Path
import sys

HOME = Path(__file__).resolve().parents[2]
SOURCES = (
    ("cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/r9_input.py",
     "f1f19dbf0a33db89cd7f1d5eeb80161b122938149b7c5f2b7e4d281552782bb1"),
    ("cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/primitives.py",
     "dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb"),
    ("cl1329_keyan11/primary_29a/p12_29h/link_h/29i/worlds_i.py",
     "72f42af3a60cce1e199b0b2458e73047da31b59ae00d0adb7fb6db05f9cd4d5d"),
    ("cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py",
     "6f07deed957843fea9b9605b99ada3461649d6a9fc74aa17c1d74206cd686a48"),
    ("cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py",
     "a946a57367f14263ff8c672d2ac843c4bcf5f3f32a40698bf8391b9c13b31f59"),
    ("cl1329_keyan11/primary_29a/p12_29h/intake_h.py",
     "6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf"),
    ("cl1329_keyan11/primary_29a/p12_bridge.py",
     "d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"),
    ("cl1329_keyan11/primary_29a/shared/shared_target.py",
     "1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361"),
    ("cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
     "cb9981fd6265331430d94e32728da9851cdb1c24dea5d9fffa79c0a18be72612"),
    ("cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
     "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"),
)


def need(test, reason):
    if not test:
        raise ValueError(reason)


def _load_sources():
    """Load only the common generator stack and R9 primitives. No supervisor."""
    files = {}
    for rel, pin in SOURCES:
        p = HOME / rel
        need(sha256(p.read_bytes()).hexdigest() == pin, 'software')
        mod = sys.modules.get(p.stem)
        need(mod is None or Path(mod.__file__).resolve() == p, 'module-origin')
        files[p.stem] = p
    sys.path[:0] = [str(files[key].parent) for key in ('r9_input','worlds_i')]
    import r9_input
    import worlds_i
    import intake_h
    for name, p in files.items():
        need(Path(sys.modules[name].__file__).resolve() == p, 'module-origin')
    need(worlds_i.link.shared is intake_h.shared, 'common-identity')
    return r9_input, worlds_i, intake_h


r9, world, intake = _load_sources()
import numpy as np
fixed = world._fixed
SEEDS = (20261006, 20261007, 20261008)
MODEL = 'DenseTNT'
VIEW = 'F0-29'
# Positional descriptions of primitives.features, not a newly fitted schema.
COLUMNS = (tuple((f'context_{i}','T1-context') for i in range(18)) +
           (('N/100','count'),('L/100','count'),('speed','original')) +
           tuple((f'top_{j}_{a}','m') for j in (9,19,29) for a in 'xy') +
           (('std_29_x','m'),('std_29_y','m')))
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


def preflight(plan, supplied):
    fields(plan, 'scope model edition view batch members ledgers axis order_sha folds anchors', 'scope')
    need((plan['scope'],plan['model'],plan['edition'],plan['view']) ==
         ('29M-synthetic',MODEL,'B',VIEW) and is_pin(plan['batch']), 'scope')
    roots = plan['members']
    for x in (roots,supplied):
        fields(x, ' '.join(MEMBERS), 'member-set')
    baselines = plan['ledgers']
    need(type(baselines) is tuple and len(baselines)==3, 'seed-order')
    for s,ref in zip(SEEDS,baselines):
        fields(ref,'seed checkpoint attempt footer_sha physical parts S0_F0_sha','ledger')
        need(type(ref['seed']) is int and ref['seed']==s, 'seed-order')
        need(all(is_pin(ref[k]) for k in ('checkpoint','footer_sha','physical','S0_F0_sha'))
             and type(ref['attempt']) is str and ref['attempt'] and type(ref['parts']) is tuple, 'ledger')
    need(len({ref['checkpoint'] for ref in baselines})==3, 'seed-weights')
    # Validate ALL roles, types and isolation claims before digesting any.
    snapshot = supplied.copy()
    for k in MEMBERS:
        v = roots[k]
        need(type(v) is tuple and len(v)==3 and v[:2]==(plan['batch'],'independent-no-label')
             and is_pin(v[2]), 'member-source')
        b = snapshot[k]
        if k.endswith('.stream'):
            need(type(b) is tuple and b and all(type(part) is bytes and part for part in b), 'member-type')
        else:
            need(type(b) is bytes and b, 'member-type')
    # Pre-parse byte commitment; none of these are real signed proofs.
    for k in MEMBERS:
        data = snapshot[k]
        h = sha256()
        for part in data if type(data) is tuple else (data,):
            h.update(part)
        need(h.hexdigest()==roots[k][2], 'first-read')
    return snapshot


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


def _branch(plan, data, ref, meta):
    seed = ref['seed']
    manifest = read_json(data[f'{seed}.manifest'])
    fields(manifest, 'model seed file source stream_sha256 index_sha256 bytes rows row_bytes windows footer_sha256',
           'manifest-fields')
    blocks = data[f'{seed}.stream']
    count = sum(m['actions'] for m in meta.values())
    need(type(manifest['seed']) is int and (manifest['model'],manifest['seed'],manifest['file'])==
         ('densetnt',seed,f'densetnt_{seed}_first30.bin') and
         all(type(manifest[k]) is int for k in ('bytes','rows','row_bytes','windows')) and
         (manifest['rows'],manifest['bytes'],manifest['row_bytes'],manifest['windows'])==
         (count,count*2933,2933,len(meta)) and sum(map(len,blocks))==count*2933 and
         manifest['stream_sha256']==plan['members'][f'{seed}.stream'][2] and
         manifest['index_sha256']==plan['members'][f'{seed}.index'][2] and
         manifest['footer_sha256']==ref['footer_sha'], 'manifest')
    # A minimal projected source anchor. No alternate writer or CL1156 stream.
    need(manifest['source']==dict(batch=plan['batch'], checkpoint_sha256=ref['checkpoint'],
                                  attempt=ref['attempt']), 'origin')
    index = rows(data[f'{seed}.index'])
    need(len(index)==len(meta)==len(blocks)==len(ref['parts']),'coverage')
    return index,blocks


def _packet(m, ordinal, z, part, payload, ref, physical, s0_f0, *, modes=None, frames=None):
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
    if frames is not None:
        need(w not in frames,'duplicate-frame')
        frames[w]=(m['index_number'],origin,rot,m['slots'],m['outside'])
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
    if modes is not None and pos:
        # Output from this exact prepare_scene call, in the local metre frame.
        k0 = checked[0][3]
        need(w not in modes and checked[0][0][0]=='S0' and 0 <= k0 < 6
             and native.shape==(6,30,2) and np.isfinite(native).all()
             and np.array_equal(native[k0]*1000.,base),'retained-S0')
        modes[w] = dict(M6=fixed(native),k0=k0)
    delta = fixed((menu-s0)*1000.)
    need(np.isfinite(base).all() and np.isfinite(delta).all(), 'coordinates')
    return intake.Item(w,fold,pos,pairs,base,delta,fixed(X['geometry'])),fixed(s0),fixed(menu)


@dataclass(frozen=True)
class Projection:
    cell: intake.Cell
    view: world.link.View
    s0: np.ndarray
    menus: tuple
    acts: object = field(default=None,repr=False,compare=False)
    frames: object = field(default=None,repr=False,compare=False)


def project(plan, members):
    """Check physical B order once and return a separate T1 evaluation axis."""
    data = preflight(plan,members)
    meta, axis, anchors = roster(plan,data)
    groups = []
    first = {}
    for j,ref in enumerate(plan['ledgers']):
        idx,blocks = _branch(plan,data,ref,meta)
        physical, s0_f0 = sha256(), sha256()
        start = 0
        group = {}
        for w,z,part,buf in zip(meta,idx,ref['parts'],blocks,strict=True):
            rec,s0,menu = _packet(meta[w],start,z,part,buf,ref,physical,s0_f0)
            start += z['rows']
            group[w] = rec
            if j==0:
                first[w] = s0,menu
        need(physical.hexdigest()==ref['physical'],'physical')
        need(s0_f0.hexdigest()==ref['S0_F0_sha'],'B4')
        ordered = tuple(group[w] for w in axis)
        if groups:
            for a,b in zip(groups[0],ordered,strict=True):
                need((a.key,a.fold,a.positions,a.actions)==(b.key,b.fold,b.positions,b.actions)
                     and np.array_equal(a.x[:21],b.x[:21]), 'pair')
        groups.append(ordered)
    live = tuple(i for i,r in enumerate(groups[0]) if r.positions)
    need(live and tuple(s%100 for s in SEEDS)==(6,7,8) and
         tuple(f'{s%100:02d}' for s in SEEDS)==intake.TAGS, 'live')
    cell = intake.Cell(MODEL,COLUMNS,axis,live,tuple(groups))
    view = world.link.View(MODEL,VIEW,COLUMNS,axis,anchors)
    return Projection(cell,view,fixed(np.stack([first[w][0] for w in axis])),
                      tuple(first[w][1] for w in axis))


@dataclass(frozen=True)
class Source:
    """Dense version of the pre-fit common interface. One use of each world."""
    cell: intake.Cell
    view: world.link.View
    s0: np.ndarray
    e: np.ndarray
    A: np.ndarray
    B: np.ndarray
    place: np.ndarray
    _used: set = field(default_factory=set,init=False,repr=False,compare=False)

    def bank(self, code):
        worlds = dict(world.ORDER)
        need(type(code) is str and code in worlds,'world')
        need(code not in self._used,'consumed')
        self._used.add(code)
        tag = worlds[code]
        need(self.cell.keys==self.view.axis and self.view.name==VIEW and
             self.cell.name==self.view.cell==MODEL and self.cell.columns==self.view.columns==COLUMNS,
             'view')
        def generate(cell, mode):
            need(cell is self.cell and mode==tag, 'generator-scope')
            y = world.rounded(self.s0+self.e+('A' in code)*self.A+('B' in code)*self.B)*1000.
            return tuple(zip(cell.keys,self.view.pins,y,strict=True))
        bank = intake.shared(self.cell,tag,generate)
        need(tuple(t[1] for t in bank)==self.view.pins,'anchors')
        return bank


def basis(projection):
    """Exact first-seed S0/R trajectories in local metres, not reconstructed from mode IDs."""
    cell = projection.cell
    x = np.stack([r.x for r in cell.records[0]])
    need(cell.name==MODEL and projection.view.name==VIEW and x.shape==(len(cell.keys),29), 'view')
    name,axis,metres,size,push = world.CONFIG
    need(name=='before06','before06')
    e = np.stack([world.noise(name,k,metres,axis) for k in cell.keys])
    a,b,where = world.signals(name,axis,size/1000,push,x,x[:,20],projection.s0,projection.menus)
    where = np.frombuffer(where.tobytes(),dtype=where.dtype)
    return Source(cell,projection.view,projection.s0,fixed(e),fixed(a),fixed(b),where)


def measured(plan, members, report):
    """Only the prefix of measured_next._job, ending before fit-combine.

    The tuple for each world is three references to one shared bank, in original
    seed order. The result is strictly local. No report contains a row or key.
    """
    need(type(report) is dict and not report,'new-report')
    meter = world.link.Meter()
    with meter.measure(report):
        with meter.stage('read'):
            projection = project(plan,members)
        with meter.stage('project-and-draw'):
            src = basis(projection)
            del projection
            ids = world.link.paired_h.schedule(len(src.cell.keys))
            world.link.paired_h.schedule_ok(ids,len(src.cell.keys))
            ids.setflags(write=False)
        pairs = []
        for code,_ in world.ORDER:
            with meter.stage(code+'/generate'):
                bank = src.bank(code)
                pairs.append((code,(bank,)*len(src.cell.records)))
        return src,ids,tuple(pairs)
