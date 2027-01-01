"""DenseTNT P12 projected records. Raw bytes only from an admitted, supervised reader.
See read_joint.bind. No path, loader, model output file API, or live credential here.
"""
import json
import re
from hashlib import sha256
import numpy as np
import dense_m as m
from anchor_n import pin, ident, strict, sha, require as check

# Public mechanics and literal contract. Do not take these names from a payload.
KEYS = dict(native='window_id scenario_id roster outside sdc_id anchor pose actions',
            cache='window_id scenario_id status superset_index',
            features='id fold speed context N L eligible_context history',
            history='slot_ids cand_ids')
MANIFEST = 'model seed file source stream_sha256 index_sha256 bytes rows row_bytes windows footer_sha256'
INDEX_ROW = 'window_id start rows physical_sha256 key_sha256 bytes_sha256 full_sha256'

def compact(x):
    return json.dumps(x,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode('utf8')

def member_pins(c, a):
    expected=dict(a.SHARED)
    for k in a.SEEDS:
        e=c['ledgers'][k]
        for ext,field in [('manifest','manifest_sha'),('index','index_sha'),('stream','payload')]:
            expected[k+'.'+ext]=e[field]
    check(tuple(expected)==m.MEMBERS and all(pin(x) for x in expected.values()),'role-map')
    return expected

def b4_sources(c,a):
    # All nine are independently bound BEFORE open. Their bytes must still match B4.
    evidence={}
    for k in a.SEEDS:
        evidence[k+'.manifest']=c['anchors'][k]
        evidence[k+'.index']=c['intakes'][k]
        evidence[k+'.stream']=c['ledgers'][k]['readback_sha']
    return evidence

def scope(c,a,release):
    # The trusted keeper supplies this externally authenticated projection before any product
    # opens. No acceptance receipt is required. Unknown roles, self-vouching, or missing
    # independent whole-file evidence fail closed, including all shared inputs.
    m.fields(release,'operation first close isolation members schemas view','permit')
    check((release['operation'],release['first'],release['close'],release['isolation'])==
          ('P12-DenseTNT-B-F0-29',a.TAG,a.CLOSE_IDENT,'no-label-no-provider'),'route')
    roots=release['members']
    expected=member_pins(c,a)
    m.fields(roots,' '.join(m.MEMBERS),'role-set')
    proofs=b4_sources(c,a)
    for role,want in expected.items():
        rec=roots[role]
        m.fields(rec,'content disposition proof','member-authority')
        check(rec['disposition']=='independent-unlabelled' and pin(rec['proof'])
              and rec['proof']!=want,'classification')
        check(rec['content']==want,'T1-source')
        if role in proofs:
            check(rec['proof']==proofs[role],'B4-provenance')
    schemas=release['schemas']
    m.fields(schemas,' '.join(KEYS),'schemas')
    for role,keys in KEYS.items():
        names=schemas[role]
        check(type(names) is list and all(type(x) is str and x for x in names) and
              len(names)==len(set(names)) and set(keys.split())<=set(names),'registered-schema')
        check(not any(re.search(r'(?:^|_)(?:gt|label[s]?|truth|future|target[s]?|error[s]?|action_ade|mode_ade|score[s]?|demonstration)(?:_|$)',x.lower())
                      for x in names),'forbidden-column')
    return expected,schemas

def lines(raw):
    # One line at a time. Particularly important for the historical features.
    start=0
    while start<len(raw):
        end=raw.find(b'\n',start)
        if end==-1:
            end=len(raw)
        yield strict(raw[start:end])
        start=end+1

def select(obj,role,schemas):
    check(type(obj) is dict and set(obj)==set(schemas[role]),'unregistered-column')
    return {k:obj[k] for k in KEYS[role].split()}

def shared_fields(member,role,schemas):
    projected=[]
    for item in lines(member):
        obj=select(item,role,schemas)
        if role=='features':
            obj['history']=select(obj['history'],'history',schemas)
        projected.append(obj)
    return projected

def shared_axis(data,c,a):
    ns,cs,hs=(data[x] for x in ('native','cache','features'))
    check(len(ns)==len(cs)==len(hs)==a.NWIN, 'windows')
    native={x['window_id']:x for x in ns}
    cache={x['window_id']:x['superset_index'] for x in cs}
    folds={x['id']:x['fold'] for x in hs}
    check(len(native)==a.NWIN and set(cache)==set(native)==set(folds),'axes')
    check(all(type(i) is int and 0<=i<a.SUPERSET for i in cache.values()),'superset')
    axis=tuple(sorted(cache,key=cache.__getitem__))
    lexical={k:i for i,k in enumerate(sorted(native,key=lambda w:w.encode('utf8')))}
    order=ident([[w,cache[w],lexical[w]] for w in axis])
    fhash=ident([[w,folds[w]] for w in axis])
    # Rebuild the rebound identity; no opening the original journal rows.
    for k in a.SEEDS:
        e=c['ledgers'][k]
        b=dict(seed=int(k),intake=c['intakes'][k],S0_F0_sha=e['S0_F0_sha'],
               order=order,folds=fhash,reference=a.REFERENCE)
        check(ident(b)==e['readback_sha'],'B4-order-folds')
    pins=tuple(ident([w,native[w]['sdc_id'],20,native[w]['pose']]) for w in axis)
    plan=dict(axis=axis,order_sha=order,folds=fhash,anchors=pins)
    # Only T1's exact field subset enters the existing row validator.
    small={role:b''.join(compact(x)+b'\n' for x in seq) for role,seq in data.items()}
    meta,axis,pins=m.roster(plan,small)
    check(tuple(meta)==tuple(native) and len(meta)==a.NWIN and
          sum(bool(v['outside']) for v in meta.values())==a.LIVE and
          sum(v['actions'] for v in meta.values())==a.N,'coverage')
    return meta,axis,pins

def header(k,manifest,ix,c,a,meta):
    e=c['ledgers'][k]
    obj=strict(manifest)
    m.fields(obj,MANIFEST,'manifest-schema')
    check(all(type(obj[f]) is int for f in ('seed','bytes','rows','windows','row_bytes')) and
          (obj['model'],obj['seed'],obj['file'],obj['rows'],obj['windows'],obj['row_bytes'],obj['bytes'])==
          ('densetnt',int(k),a.FIXED[k+'.stream'].name,a.N,a.NWIN,a.ROWB,a.N*a.ROWB),'manifest')
    check((obj['stream_sha256'],obj['index_sha256'],obj['footer_sha256'])==
          (e['payload'],e['index_sha'],e['footer_sha']),'manifest-binding')
    source=obj['source']
    check(ident(source)==c['anchors'][k] and type(source['seed']) is int and
          (source['seed'],source['checkpoint_sha256'],source['attempt'],source['native'],source['actions'])==
          (int(k),a.WEIGHTS[k],a.B1_ATTEMPT[k],a.INDEX,a.ACT),'B1-origin')
    check(e['checkpoint']==a.WEIGHTS[k] and pin(source['close']['physical']),'checkpoint')
    idx=list(lines(ix))
    check(len(idx)==len(meta),'B-index')
    start=0
    parts=[]
    for w,z in zip(meta,idx,strict=True):
        m.fields(z,INDEX_ROW,'index-schema')
        check(type(z['start']) is int and type(z['rows']) is int and
              (z['window_id'],z['start'],z['rows'])==(w,start,meta[w]['actions']),'index-order')
        check(all(pin(z[f]) for f in ('physical_sha256','bytes_sha256','full_sha256','key_sha256')),
              'index-digest')
        parts.append([start,z['rows'],z['physical_sha256'],z['bytes_sha256'],z['full_sha256']])
        start+=z['rows']
    footer=dict(source=source,parts=parts,stream_sha256=e['payload'],bytes=a.N*a.ROWB)
    check(start==a.N and sha(compact(footer))==e['footer_sha'],'footer')
    return idx,parts,source['close']['physical']

def product(k,meta,axis,h,chunks,c,a,*,modes=None,frames=None):
    idx,parts,target=h
    physical=sha256()
    basis=sha256()
    ref=dict(seed=int(k),checkpoint=a.WEIGHTS[k])
    group={}
    first={}
    for w,z,part,block in zip(meta,idx,parts,chunks,strict=True):
        rec,s0,menu=m._packet(meta[w],z['start'],z,tuple(part),block,ref,physical,basis,modes=modes,frames=frames)
        group[w]=rec
        if k==a.SEEDS[0]:
            first[w]=s0,menu
    check(physical.hexdigest()==target,'B-physical')
    check(basis.hexdigest()==c['ledgers'][k]['S0_F0_sha'],'B4-feature')
    return tuple(group[w] for w in axis),first

def assemble(c,a,release,fetch,expected_view,*,retain_modes=False):
    expected,schemas=scope(c,a,release)
    consumed=[]
    def take(key,sizes=()):
        check(key==m.MEMBERS[len(consumed)],'one-pass')
        consumed.append(key)
        chunks=fetch(key,sizes)
        check(type(chunks) is tuple and chunks and all(type(b) is bytes and b for b in chunks),'bytes')
        if sizes:
            check(tuple(map(len,chunks))==sizes,'stream-size')
        else:
            check(len(chunks)==1,'one-member')
        h=sha256()
        for chunk in chunks:
            h.update(chunk)
        check(h.hexdigest()==expected[key],'member-bytes')
        return chunks if sizes else chunks[0]
    data={k:shared_fields(take(k),k,schemas) for k in ('native','cache','features')}
    meta,axis,pins=shared_axis(data,c,a)
    del data
    view=m.world.link.View(m.MODEL,m.VIEW,m.COLUMNS,axis,pins)
    check(view==expected_view,'view-order-anchor')
    check(type(retain_modes) is bool,'retention-option')
    acts={} if retain_modes else None
    frames={} if retain_modes else None
    records=[]
    for k in a.SEEDS:
        info=header(k,take(k+'.manifest'),take(k+'.index'),c,a,meta)
        sizes=tuple(z['rows']*a.ROWB for z in info[0])
        # Digest a single seed in original physical order before interpreting any of its rows.
        modes={} if retain_modes else None
        group,geometry=product(k,meta,axis,info,take(k+'.stream',sizes),c,a,modes=modes,
                               frames=frames if not records else None)
        if retain_modes:
            tag=k[-2:]
            check(k=='202610'+tag and tag not in acts and
                  set(modes)=={r.key for r in group if r.positions},'retained-order')
            acts[tag]={i:modes[w] for i,w in enumerate(axis) if group[i].positions}
        if records:
            for x,y in zip(records[0],group,strict=True):
                check((x.key,x.fold,x.positions,x.actions)==(y.key,y.fold,y.positions,y.actions)
                      and np.array_equal(x.x[:21],y.x[:21]),'paired')
        else:
            first=geometry
        records.append(group)
    check(tuple(consumed)==m.MEMBERS and len(records)==3,'complete')
    live=tuple(i for i,r in enumerate(records[0]) if r.positions)
    check(len(live)==a.LIVE,'live-axis')
    cell=m.intake.Cell(m.MODEL,m.COLUMNS,axis,live,tuple(records))
    return m.Projection(cell,view,m.fixed(np.stack([first[w][0] for w in axis])),
                        tuple(first[w][1] for w in axis),acts=acts,
                        frames=tuple(frames[w] for w in axis) if retain_modes else None),expected_view
