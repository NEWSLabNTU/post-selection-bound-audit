"""Holder-side joins for 08. Pure memory, no data acquisition or forwarding.
Use only within the original scope, after the keeper authenticates each external
reference. There is no CLI and no attempt to create credentials or sign facts.
"""
from types import SimpleNamespace
from software_08 import require, digest, h, canon, load, pinned

OLD_CONTACT = '7c9506ee5058e4d5063d129c5b47b72b58430cdaf1cf23768d51f3e33182084e'
TEXT = '291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d'
RECORD = '52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258'
EFFECTIVE = 'bfd8acc3b4d236d53c9af7da1ea8e5d8dc493968e7c897537da11226d1f4500f'
ORDER = 'bc5d60dfa90d4457d85efb4e853c85ccad29d19dbdcb633bd6e454b348f0afb0'
SCOPE = 'nuPlan Signature A / 8.6 / 1-7 / applicable clauses'
COMMON = ('seed','split','purpose','formal_index','checkpoint')
FIVE = ('scorer','eligibility','windows','matched','scene_manifest')
C5 = ('a1','f3_inputs','groups') + FIVE
CODE = ('ordinal_code','canonical_code','formal_reader','index_builder')


# Source identities locate existing 08 inputs only. They do not sign the release.
ADMIN = {
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/MAP_08_ADMIN.json": "a2de390f40bf2bbd91f56ad162087f01b284ce7af157233f5d553013be41a402",
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/records/IDENTITY_08_LINK.json": "48040b538ee30ff67cd7403bdd0b6f9828f1742f95dc0e2daf76fc56b9c68d0d",
    "cl1332_mtr_nuplan_118/dev08_29m/ORDER_08.in.json": "0ef91878945e1eb6cbcd351dfdaf17a9f8b86f9a43f257d258f29e9483448c0c",
    "cl1332_mtr_nuplan_118/dev08_29m/PACKING_08.in.json": "6c2112db4a62528cf5f65f5e0a16e3f6a1584da7a35bbc93e9b774a64c7041db",
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/SIGNATURE_LINK_29P.json": "45d8e145b600bcb9dcab34a7ebec1a531f216955270af055315a7188285b3536",
    "cl1332_mtr_nuplan_118/run_dev08_118_pc01/REPORT_DEV08_I01_r2.md": "25f2cf3b11bf8a3aeefd027020cdccf67a42107baa5a3ada3c00fa0a1b319e77"
}
TARGET = {
    "cache_index": "7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d",
    "checkpoint": "1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db",
    "formal_count": 2915,
    "formal_index": "cbf95aeb7f077289c711ac6d39c41cd71e3d46015b3206e5447878c0f60688eb",
    "purpose": "minimum_usability_gate",
    "seed": 20261008,
    "split": "dev"
}
I01 = {
    "header": "0f8a9a0f7949196f5416743bd8a221fdb25a6e7a7e4fdc2aab984481cbeca631",
    "ledger": "a477d4be81d4795f40a9545426a737cc1e4dba45ce239d11274f7f9493c31962",
    "inputs_receipt": "0952008ba99688557ccc135dd862c76064be8edb5bade8db440287cb77b98504",
    "rank_reconstruction": "809bd92dc585d176f980444d0b3f2422981c6f136710066fd46862b80f12b418",
    "certificate": "22b3767f4a9393efb99485bf788def69a9f7b8cb97335655dab059fc2e817e98"
}
OLD_BINDING = 'af875d0eab5f22258b2bd0a464eaabccd47ca4a0cceda302dcd2d63ba3231447'


def sources08(fetch):
    """Only the named administrative texts. Keep both dispositions separate."""
    docs = {}
    for name,pin in ADMIN.items():
        raw = fetch(name)
        require(h(raw)==pin, 'administrative version')
        if name.endswith('.json'):
            docs[name.rsplit('/',1)[1]]=load(raw)
    ref=docs['IDENTITY_08_LINK.json']
    identity=docs['SIGNATURE_LINK_29P.json']['identity']
    require(ref['map_sha256']=='a2de390f40bf2bbd91f56ad162087f01b284ce7af157233f5d553013be41a402' and
            ref['C1']['PLAN_SHA']==ref['C1']['registration_sha256']==identity['text'] and
            ref['source_bytes_fragment']['signature']['record']==identity['record'] and
            ref['receipt']==dict(name='CLAIMS_SIGNATURE_A_NUPLAN_2.txt',sha256=identity['receipt']),
            'registration identity')
    signature(identity)
    return dict(identity=identity,target=dict(TARGET),i01=dict(I01),
                order=docs['ORDER_08.in.json'],packing=docs['PACKING_08.in.json'])


def binding_member(original, *, root, real_h5, real_sha):
    """Only an independently verified 08 release may supply the three values.
    Never derive them from the proposed request or another seed. Return source only."""
    from pathlib import PurePosixPath
    require(h(original)==OLD_BINDING, 'original 08 binding')
    for p in (root,real_h5):
        require(type(p) is str and p.startswith('/') and not p.startswith('//') and
                p!='/' and '..' not in PurePosixPath(p).parts and str(PurePosixPath(p))==p
                and not any(ord(c)<32 for c in p), 'release location')
    head=original.split(b'def __getattr__',1)[0]
    return head + ('from pathlib import Path\nROOT = Path(%r)\nREAL_H5 = Path(%r)\nREAL_SHA = %r\n'
                   % (root, real_h5, digest(real_sha))).encode('utf-8')



def released_join(original, prior_contact, contact_raw, contact_pin, original_binding, *, root, real_h5, real_sha):
    """Bind the existing one-shot source to a separately issued 08 deployment.
    Supply the same verified 08 locations as for binding_member, not station readings.
    No import, installation, access or replay of the earlier receipt.
    """
    from pathlib import PurePosixPath
    require(h(original)=='ef462df9f0c33371fdc6c2132cfb23183779571635b040cf2c5c0a6fb454e5a4', 'join source')
    member=binding_member(original_binding,root=root,real_h5=real_h5,real_sha=real_sha)
    old=pinned(prior_contact,OLD_CONTACT,'original contact')
    fresh=pinned(contact_raw,contact_pin,'08 release contact')
    scope(fresh['development']['target'])
    require(fresh['development']['code']==old['development']['code'] and
            fresh['registration']==old['registration'], 'original definition')
    d,before=fresh['deployment'],old['deployment']
    require(d['host']==before['host'] and type(d['number']) is int and d['number']>0 and
            d['number']!=before['number'] and d['job']!=before['job'] and
            all(type(d[k]) is str and d[k] for k in ('job','installation','destination')),
            'independent deployment')
    root=PurePosixPath(d['destination'])
    require(root.parent==PurePosixPath(before['destination']).parent and root.name not in ('','.','..')
            and str(root)==d['destination'] and d['destination']!=before['destination'],'new root')
    members=dict(before['members'])
    members['mtr_binding.py']=h(member)
    require(h(member)!=OLD_BINDING and d['members']==members and h(canon(members))==d['tree'],
            'only released 08 binding may differ')
    names=('archive','manifest','contract','request','order','receipt','verifier')
    anchors={k:digest(d[k]) for k in names}
    require(all(anchors[k]!=before[k] for k in ('archive','manifest','request','receipt')),
            'new release credentials')
    src=original.decode('utf-8')
    start=src.index('ANCHORS = {')
    end=src.index('TEXT = ',start)
    src=src[:start]+'ANCHORS = '+repr(anchors)+'\n'+src[end:]
    src=src.replace("ROOT="+repr(before['destination']),"ROOT="+repr(str(root)))
    src=src.replace("number=12846,job='MT08SW29O01',host=HOST,destination=ROOT,installation='source-only'",
                    "number=%r,job=%r,host=HOST,destination=ROOT,installation=%r" %
                    (d['number'],d['job'],d['installation']))
    src=src.replace(OLD_BINDING,h(member))
    src=src.replace("    x=unpack(payload,pin,'contact pin')",
                    "    exact(pin,%r,'08 release contact')\n    x=unpack(payload,pin,'contact pin')" % contact_pin)
    return src.encode('utf-8')


def signature(identity):
    """The entire signed file is the version of its embedded declaration.
    No statement contents. The effective receipt is a distinct provenance field.
    """
    require(identity == dict(text=TEXT,record=RECORD,receipt=EFFECTIVE,order=ORDER), 'signature origin')
    return dict(text=TEXT,scope=SCOPE,record=RECORD,declaration=RECORD,complete=True)


def common(t):
    return {k:t[k] for k in COMMON}


def scope(target):
    require(target==TARGET, 'I01 original target')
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


# Version in C73 of SUPP01_NUPLAN_DEV_PRECHECK_HISTORY_20261226_r3
# and in both r3 manifests. Only common source roles may cross the seed boundary.
DEV_SOURCE = '56e7527fdb2db98f58fb2b1314dccbd59bfa53d8f5ec675986c7ba85ef1a9af9'


def common_files08(s03, approved_files):
    """The holder authenticates applicability to 08 separately. No old A1 or index."""
    shared = pinned(s03, DEV_SOURCE, 'development source version')
    files = shared['files']
    require(set(files) == set(FIVE) | {'references','cl149'}, 'original source roles')
    selected = {k:files[k] for k in FIVE}
    require(selected == approved_files, '08 development source correspondence')
    # software_08.bind covers cl149. Its load_ego_scorer checks both scorer
    # and reference_predictors in the same directory on the actual load.
    return dict(files=selected, scene_root=shared['scene_root'])


def prior08(s03, *, approved_files, windows, matched, gate):
    """241 only. Use the already authenticated 08 dev source views returned by
    gate.read_window_list and gate.read_matched, in original file order.
    Return the upstream count and A1 input in memory, never a receipt or pin.
    The independent count record and the A1 product are still required by prepare.
    """
    inputs = common_files08(s03, approved_files)
    ids = []
    for row in windows:
        rec = row['recording_id']
        if rec not in matched:
            continue
        require(matched[rec] == row['vehicle_day'], 'registered vehicle day')
        ids.append(gate.identity(row))
    require(ids and len(ids) == len(set(ids)), 'empty or repeated development identity')
    inputs['a1'] = h(gate.canonical_json([list(i) for i in ids]).encode('utf-8'))
    return len(ids), inputs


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


def prepare(contact_raw, identity, projections, external_pins, decision, decision_pin, raw, observed, original, *, contact_pin):
    """Return in-memory projections for the same keeper, with no authority.
    original.metadata_only is the approved function bound to the validated original
    gate, windows, matched and canonical_json by the holder. No path arguments.
    observed is an authenticated, current-process measurement, never a reference.
    The original dispatcher compares source bytes to its own external pin.
    """
    require(contact_pin!=OLD_CONTACT, '08 live release required')
    x = pinned(contact_raw,contact_pin,'contact')
    require(x['registration']['text']==TEXT, 'candidate pin')
    approved = pinned(decision,decision_pin,'outside decision')
    return _join(x,identity,projections,external_pins,approved,raw,observed,original,contact_pin)


def _join(x, identity, projections, external_pins, approved, raw, observed, original, contact_pin):
    dev, d = x['development'], x['deployment']
    t = dev['target']
    scope(t)
    parts = ('ordinal','a1','groups','count')
    require(set(projections)==set(external_pins)==set(parts), 'four holders')
    o,a,g,c = [registration(projections[k],external_pins[k],k,t) for k in parts]
    require(approved['origins']==external_pins and approved['identity']==identity and
            approved['contact']==contact_pin and approved['tree']==d['tree'] and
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
    doc = load(raw['a1'])
    for key in ('eval_windows','windows'):
        if key in doc:
            require(type(doc[key]) is int and doc[key]==n, 'A1 vs independent registration')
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
