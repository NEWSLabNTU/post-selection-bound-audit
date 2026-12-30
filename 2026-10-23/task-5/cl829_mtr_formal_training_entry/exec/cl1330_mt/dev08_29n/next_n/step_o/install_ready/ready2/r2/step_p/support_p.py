"""Holder-side joins for 08. Pure memory, no data acquisition or forwarding.
Use only within the original scope, after the keeper authenticates each external
reference. There is no CLI and no attempt to create credentials or sign facts.
"""
from types import SimpleNamespace
from software_p import require, digest, h, canon, load, pinned

CONTACT = '7c9506ee5058e4d5063d129c5b47b72b58430cdaf1cf23768d51f3e33182084e'
TEXT = '291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d'
RECORD = '52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258'
EFFECTIVE = 'bfd8acc3b4d236d53c9af7da1ea8e5d8dc493968e7c897537da11226d1f4500f'
ORDER = 'bc5d60dfa90d4457d85efb4e853c85ccad29d19dbdcb633bd6e454b348f0afb0'
SCOPE = 'nuPlan Signature A / 8.6 / 1-7 / applicable clauses'
COMMON = ('seed','split','purpose','formal_index','checkpoint')
FIVE = ('scorer','eligibility','windows','matched','scene_manifest')
C5 = ('a1','f3_inputs','groups') + FIVE
CODE = ('ordinal_code','canonical_code','formal_reader','index_builder')


def signature(identity):
    """The entire signed file is the version of its embedded declaration.
    No statement contents. The effective receipt is a distinct provenance field.
    """
    require(identity == dict(text=TEXT,record=RECORD,receipt=EFFECTIVE,order=ORDER), 'signature origin')
    return dict(text=TEXT,scope=SCOPE,record=RECORD,declaration=RECORD,complete=True)


def common(t):
    return {k:t[k] for k in COMMON}


def scope(target):
    require(type(target['seed']) is int and target['seed']==20261008 and target['split']=='dev'
            and target['purpose']=='minimum_usability_gate', '08 only')
    for k in ('checkpoint','formal_index','cache_index'):
        digest(target[k])
    require(type(target['formal_count']) is int and target['formal_count']>0, 'formal count')


def registration(raw, pin, role, t):
    # The holder supplies an exact projection of the existing record plus a
    # separately authenticated pin. Its original record version is mandatory.
    b = pinned(raw, pin, role+' pin')
    require(b['role']==role and common(b)==common(t) and type(b['seed']) is int
            and b['rehearsal_list'] is False, role+' scope')
    digest(b['basis'])
    return b


def index_ids(rows, label):
    ids = []
    for r in rows:
        require(h(canon(r['key']))==r['window_id'], label+' key')
        ids.append(r['window_id'])
    require(len(set(ids))==len(ids) and len(ids)>0, label+' duplicates')
    return ids


def formal_index(t, index_raw, header_raw):
    scope(t)
    index = pinned(index_raw,t['formal_index'],'formal index')
    header = pinned(header_raw,index['header_sha256'],'header')
    model = header['model']
    require(header['packing']=='formal' and type(model['seed']) is int
            and model['seed']==t['seed'] and model['checkpoint_sha256']==t['checkpoint']
            and header['cache_sha256']==t['cache_index'], 'formal binding')
    rows = index['windows']
    require(len(index_ids(rows,'formal'))==t['formal_count'], 'formal total')
    return SimpleNamespace(windows=rows,header=header,sha256=t['formal_index'])


def ordinal(t, formal, cache_raw, authority, code):
    cache = pinned(cache_raw,t['cache_index'],'cache index')
    require(authority['cache_index']==t['cache_index'] and authority['code']==code
            and set(code)==set(CODE), 'ordinal provenance')
    ids = index_ids(formal.windows,'formal')
    cached = set(index_ids(cache['windows'],'cache'))
    require(not set(ids).difference(cached), 'cache coverage')
    # The 08 formal ledger supplies the set. Cache-only extras are not evaluation IDs.
    actual = h(canon(sorted(ids,key=lambda wid:wid.encode('utf-8'))))
    require(actual == digest(authority['reference']), 'normalized ordinal')
    return dict(reference=authority['reference'],basis=authority['basis'])


def ids_and_files(req, t, authority, raw, observed):
    require(req['split']=='dev' and req.get('rehearsal_list',False) is False
            and not req.get('fault') and req['formal']['sha256']==t['formal_index'], 'real dev role')
    versions = authority['versions']
    require(set(versions)==set(C5) and set(observed)==set(FIVE), 'roles')
    for k in ('a1','f3_inputs','groups'):
        require(req[k]['sha256']==digest(versions[k])==h(raw[k]), 'file '+k)
    inputs = load(raw['f3_inputs'])
    require(set(inputs['files'])==set(FIVE), 'five roles')
    for k in FIVE:
        pair = inputs['files'][k]
        require(type(pair) is list and len(pair)==2 and type(pair[0]) is str and pair[0]
                and pair==observed[k] and pair[1]==digest(versions[k]), 'input '+k)
    a1 = load(raw['a1'])
    result = dict(a1=a1['identities_sha256'],s03=inputs['a1'],request=req['identities_sha256'])
    require(all(v==digest(authority['identities']) for v in result.values()), 'identities')
    return result


def group_map(formal, manifest_raw, provenance_raw, groups_raw, group, a1):
    require(group['manifest']==a1['versions']['scene_manifest']==h(manifest_raw)
            and group['groups']==a1['versions']['groups']==h(groups_raw)
            and digest(group['provenance'])==h(provenance_raw), 'group versions')
    # Match the approved metadata lookup without calling the rehearsal writer.
    lookup, scenes, joined = {}, {}, {}
    for r in load(manifest_raw)['scenes']:
        pair = (r['recording_id'], int(r['actual_anchor_timestamp_us']))
        sid = str(r['scenario_id'])
        require(scenes.setdefault(pair,sid)==sid, 'ambiguous scene')
    for row in provenance_raw.splitlines():
        if not row.strip():
            continue
        r = load(row)
        key = str(r['scenario_id']),str(r['center_objects_id'])
        require(lookup.setdefault(key,r['group_name'])==r['group_name'], 'ambiguous group')
    for row in formal.windows:
        key = row['key']
        pair = key['recording_id'],key['anchor_us']
        require(pair in scenes and (scenes[pair],key['center_id']) in lookup, 'coverage')
        joined[row['window_id']] = lookup[scenes[pair],key['center_id']]
    require(len(joined)==len(formal.windows) and len(set(joined.values()))==len(joined)
            and canon(joined)==canon(load(groups_raw)), 'reconstructed groups')
    # Bind the exact file bytes, only after full semantic equality. Preserve its serialization.
    return dict(manifest=h(manifest_raw),provenance=h(provenance_raw),reconstructed=h(groups_raw))


def count_check(t, authority, a1, observation):
    number = authority['registered_count']
    require(type(number) is int and 0<number<=t['formal_count'], 'independent count')
    require(authority['a1']==a1['versions']['a1'] and authority['identities']==a1['identities'],
            'count basis')
    size, unique, computed = observation
    require(type(size) is type(unique) is int and size==unique==number, 'metadata count')
    require(computed==a1['identities'], 'metadata identities')
    return number


def prepare(contact_raw, identity, projections, external_pins, decision, decision_pin, raw, observed, original):
    """Return in-memory projections for the same keeper, with no authority.
    original.metadata_only is the approved function bound to the validated original
    gate, windows, matched and canonical_json by the holder. No path arguments.
    observed is an authenticated, current-process measurement, never a reference.
    The original dispatcher compares source bytes to its own external pin.
    """
    x = pinned(contact_raw,CONTACT,'contact')
    require(x['registration']['text']==TEXT, 'candidate pin')
    approved = pinned(decision,decision_pin,'outside decision')
    return _join(x,identity,projections,external_pins,approved,raw,observed,original)


def _join(x, identity, projections, external_pins, approved, raw, observed, original):
    dev, d = x['development'], x['deployment']
    t = dev['target']
    scope(t)
    parts = ('ordinal','a1','groups','count')
    require(set(projections)==set(external_pins)==set(parts), 'four holders')
    o,a,g,c = [registration(projections[k],external_pins[k],k,t) for k in parts]
    require(approved['origins']==external_pins and approved['identity']==identity and
            approved['contact']==CONTACT and approved['tree']==d['tree'] and
            approved['request']==observed['request'], 'outside binding')
    request = digest(approved['request'])
    req = pinned(raw['request'],request,'request')
    require(observed['members']==d['members'] and observed['package']==d['archive']
            and observed['registration']==TEXT and observed['code']==dev['code'], 'code binding')
    require(approved['release'] not in (d['receipt'],d['order'],d['contract'],d['manifest'],d['archive']),
            'approval role')
    formal = formal_index(t,raw['index'],raw['header'])
    order = ordinal(t,formal,raw['cache'],o,observed['code'])
    ids = ids_and_files(req,t,a,raw,observed['files'])
    groups = group_map(formal,raw['scene_manifest'],raw['provenance'],raw['groups'],g,a)
    # Reuse the original metadata algorithm. This never calls load_sources or the scene reader.
    metadata = original.metadata_only(formal,original.windows,original.matched,
                                      original.gate,original.canonical_json)
    n = count_check(t,c,a,metadata)
    measured = dict(C1=dict(package=observed['package'],registration=observed['registration']),
                    C2=dict(cache_index=h(raw['cache']),**observed['code']),
                    C5={**{k:h(raw[k]) for k in ('a1','f3_inputs','groups')},
                        **{k:observed['files'][k][1] for k in FIVE}})
    source = dict(C1=dict(common(t),package=d['archive'],registration=TEXT),
                  C2=dict(common(t),cache_index=o['cache_index'],formal_count=t['formal_count'],**o['code']),
                  C5=dict(common(t),formal_count=t['formal_count'],registered_count=n,**a['versions']))
    issued = dict(request=request,signature=signature(identity),source=source,ordinal=order,
                  deployment=dict(receipt=d['receipt'],tree=d['tree'],release=digest(approved['release'])),
                  support=dict(count_basis=c['basis'],identities=a['identities'],
                               group_provenance=g['provenance'],group_manifest=g['manifest']))
    live = dict(request=request,measured=measured,members=observed['members'],identities=ids,groups=groups)
    return dict(source_bytes=canon(issued),live_bytes=canon(live),
                origins={k:external_pins[k] for k in parts},authorization=False)
