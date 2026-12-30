"""PC-only ingress for an externally authenticated administrative projection.
No station client, file reader, payload collector, reservation, or launch entry.
Only receive()'s redacted result can leave the engineering desk.
"""
import copy
import hashlib
import json

TEMPLATE = '0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6'
SCOPE = dict(step='01_s06_f3', seed=20261006, purpose='minimum_usability_gate')
RECEIVER = 'MTR nuPlan 118 原岗'
KINDS = ('disks','runtime_observed','runtime_expected','initial','log_meta','costs')


class Hold(Exception):
    pass


def need(ok, why):
    if not ok:
        raise Hold(why)


def fields(obj, names, why):
    need(type(obj) is dict and set(obj) == set(names.split()), why)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def bind(template, originals):
    """Use ordinary preloaded PC candidate bytes only, never follow a path."""
    need(digest(template) == TEMPLATE, 'template')
    draft = json.loads(template)
    need(set(originals) == set(draft['bindings']), 'original_set')
    for name, expected in draft['bindings'].items():
        need(digest(originals[name]) == expected, 'original_bytes')
    need(draft['state'] == 'PC_ONLY_UNISSUED' and draft['scope'] == SCOPE and
         draft['recipient'] == RECEIVER and set(draft['sources']) == set(KINDS) and
         draft['independent'] == dict.fromkeys(KINDS) and
         all(draft[k] is None for k in ('holder_authority','dispatch','permit','lease','issue',
                                         'request_bytes','send')), 'unissued')
    pre = json.loads(originals['PREFLIGHT_241.in.json'])
    row = json.loads(originals['BINDINGS_0607.in.json'])['sequence'][0]
    ext = json.loads(originals['01_s06_f3.in'])
    spec = ext['spec_template']
    need(pre['bindings']['sha256'] == draft['bindings']['BINDINGS_0607.in.json'] and
         pre['bindings']['witness_sha256'] == draft['bindings']['witness.py'] and
         row['extension']['sha256'] == draft['bindings']['01_s06_f3.in'] and
         row['previous'] == 'custodian_initial' and all(row[k] == v for k,v in SCOPE.items()) and
         ext['step'] == spec['step'] == SCOPE['step'] and spec['seed'] == SCOPE['seed'] and
         spec['mode'] == 'f3' and spec['split'] == 'dev', 'scope')
    # References only. The independent administrative material is still absent.
    return dict(parents=pre['scope_only']['parents'], control=spec['control'], bundle=spec['bundle'],
                interpreter=pre['scope_only']['interpreter'], channel=pre['host_role'],
                first=pre['first_on_host_if_authorized'])


def source_part(route, kind, origin, read):
    """Review-only callback boundary for the two machine-side projections.
    This module supplies no reader. No reader may be attached on this PC except
    synthetic functions. Original channel, policy and authorizations stay upstream.
    """
    if kind == 'disks':
        body = read(dict(route['parents']),route['control'])
    elif kind == 'runtime_observed':
        # Future separately authorized measure(bundle) in the original worker environment.
        body = read(route['bundle'])
    else:
        raise Hold('not_a_measurement')
    return dict(scope=dict(SCOPE),recipient=RECEIVER,kind=kind,origin=origin,body=body)


def _ingress(admin, key, packet, reference):
    # reference comes from a different, authenticated holder, never this packet.
    # receipt is the source document digest. projection is the admin.pin of the packet.
    if packet is None or reference is None:
        return None
    fields(reference,'receipt projection origin group','reference_fields')
    need(admin.text(reference['group']), 'group')
    fields(packet,'scope recipient kind origin body','packet_fields')
    need(packet['recipient'] == RECEIVER and packet['kind'] == key and
         packet['scope'] == SCOPE and type(packet['scope']['seed']) is int, 'route')
    need(admin.text(packet['origin']) and packet['origin'] == reference['origin'] and
         admin.digest(reference['receipt']) and admin.pin(packet) == reference['projection'], 'binding')
    need(type(packet['body']) is dict, 'body')
    return copy.deepcopy(packet)


def _disks(admin, route, p):
    fields(p, 'control control_dev rounds', 'disk_fields')
    need(p['control'] == route['control'] and admin.amount(p['control_dev']) and p['control_dev'] > 0,
         'control')
    need(type(p['rounds']) is list and len(p['rounds']) == 2, 'rounds')
    # This phase is deliberately independent of log identity, custody, and costs.
    out = []
    for point in p['rounds']:
        fields(point,'at_ns parents','point')
        need(admin.amount(point['at_ns']) and point['at_ns'] > 0, 'clock')
        fields(point['parents'],'home evo','parents')
        parents = {}
        for role in ('home','evo'):
            r = point['parents'][role]
            fields(r,'resolved directory writable searchable st_dev underlying f_bavail f_frsize write_sectors',
                   'device_fields')
            need(r['resolved'] == route['parents'][role] and all(r[k] is True for k in
                 ('directory','writable','searchable')), 'parent')
            # The holder supplies the complete set of physical devices, not partition labels.
            need(type(r['underlying']) is list and len(r['underlying']) == 1 and
                 admin.text(r['underlying'][0]), 'physical')
            need(all(admin.amount(r[k]) for k in ('st_dev','f_bavail','f_frsize','write_sectors'))
                 and r['st_dev'] > 0 and r['f_frsize'] > 0, 'counts')
            parents[role] = dict(resolved=r['resolved'],directory=True,writable=True,searchable=True,
                 dev=r['st_dev'],device_id=r['underlying'][0],unambiguous=True,bavail=r['f_bavail'],
                 frsize=r['f_frsize'],sectors=r['write_sectors'])
        a,b = parents['home'],parents['evo']
        need(a['dev'] == p['control_dev'] and a['dev'] != b['dev'] and
             a['device_id'] != b['device_id'], 'topology')
        out.append(dict(at_ns=point['at_ns'],parents=parents))
    need(out[0]['at_ns'] < out[1]['at_ns'], 'clock')
    for role in ('home','evo'):
        a,b = [r['parents'][role] for r in out]
        need(a['dev'] == b['dev'] and a['device_id'] == b['device_id'] and a['sectors'] <= b['sectors'],
             'counter_source')
    return dict(rounds=out,control_dev=p['control_dev'])


def _runtime(admin, route, obj):
    fields(obj,'host versions python modules','runtime_fields')
    fields(obj['versions'],'python numpy h5py','versions')
    need(admin.text(obj['host']) and all(map(admin.text,obj['versions'].values())) and
         set(obj['modules']) == set(admin.MODULES) and obj['python']['path'] == route['interpreter'],
         'environment_fields')
    for m in [obj['python'], *obj['modules'].values()]:
        fields(m,'path real sha256','origin_fields')
        need(admin.text(m['path']) and admin.text(m['real']) and admin.digest(m['sha256']), 'origin')
    return obj


def _initial(admin, p, authority, origin):
    # No credential object, log excerpt, log path lookup or allocation enters this interface.
    if authority is None:
        return None
    fields(authority,'recipient custodian pc_log_id origin evidence group','authority_fields')
    fields(p,'custodian pc_log_id pc_head station_head station_log','initial_fields')
    need(authority['recipient'] == RECEIVER and authority['origin'] == origin and
         admin.digest(authority['evidence']) and all(admin.text(p[k]) and p[k] == authority[k]
         for k in ('custodian','pc_log_id')), 'holder')
    for key in ('pc_head','station_head'):
        h = p[key]
        fields(h,'last length prefix','head_fields')
        need(admin.amount(h['last']) and admin.amount(h['length']) and admin.digest(h['prefix']), 'head')
    need(p['pc_head'] == p['station_head'], 'heads')
    _meta(admin,p['station_log'])
    need(p['station_log']['length'] == p['pc_head']['length'], 'length')
    return p


def _meta(admin, m):
    fields(m,'real dev inode length writable','meta_fields')
    need(admin.text(m['real']) and admin.amount(m['dev']) and m['dev'] > 0 and
         admin.amount(m['inode']) and m['inode'] > 0 and admin.amount(m['length']) and
         m['writable'] is True, 'metadata')


def receive(admin, desk, entry, route, packets, independent, holder_authority=None):
    """Call with any one component, or join previously authenticated components.
    Missing sources are never backfilled. A malformed component stops that submission.
    All original receipt authentication and lifetime decisions remain external.
    """
    need(route['parents'] == desk.PARENTS, 'original_parents')
    need(set(packets) <= set(KINDS) and set(independent) <= set(KINDS), 'unexpected_kind')
    x = {k:_ingress(admin,k,packets.get(k),independent.get(k)) for k in KINDS}
    result = dict.fromkeys((*KINDS,'runtime_match','log_match','layout'))
    def mark(key):
        result[key] = 'STRUCTURE_ONLY'
    if x['disks']:
        disk = _disks(admin,route,x['disks']['body'])
        mark('disks')
    for k in ('runtime_observed','runtime_expected'):
        if x[k]:
            _runtime(admin,route,x[k]['body'])
            mark(k)
    a,b = x['runtime_expected'],x['runtime_observed']
    if a and b:
        need(independent['runtime_expected']['group'] == independent['runtime_observed']['group'],
             'runtime_group')
        need(independent['runtime_expected']['receipt'] != independent['runtime_observed']['receipt'],
             'same_receipt')
        env = dict(scope=SCOPE,origin=a['origin'],runtime=a['body'])
        # The full packet has already been independently pinned above. This is only
        # its reduced representation for the existing admin_link comparison.
        review = dict(scope=SCOPE,env_pin=admin.pin(env),host=a['body']['host'],python=route['interpreter'])
        admin.runtime_reference(env,review,dict(origin=b['origin'],runtime=b['body']))
        result['runtime_match'] = 'PAIR_ONLY'
    initial = None
    if x['initial']:
        if holder_authority is not None:
            need(holder_authority['group'] == independent['initial']['group'], 'authority_group')
        initial = _initial(admin,x['initial']['body'],holder_authority,x['initial']['origin'])
        if initial:
            mark('initial')
    if x['log_meta']:
        m = x['log_meta']['body'].copy()
        need(m.pop('regular',None) is True, 'regular')
        _meta(admin,m)
        mark('log_meta')
        if initial:
            need(independent['initial']['group'] == independent['log_meta']['group'], 'log_group')
            need(x['initial']['origin'] != x['log_meta']['origin'] and
                 independent['initial']['receipt'] != independent['log_meta']['receipt'], 'same_metadata')
            need(m == initial['station_log'], 'file_identity')
            result['log_match'] = 'PAIR_ONLY'
    if x['costs']:
        c = x['costs']['body']
        fields(c,'charges_complete charges','cost_fields')
        need(c['charges_complete'] is True and type(c['charges']) is list and c['charges'], 'cost_source')
        for r in c['charges']:
            fields(r,'obligation dev kind total reflected','charge_fields')
            need(admin.text(r['obligation']) and admin.amount(r['dev']) and r['dev'] > 0 and
                 r['kind'] in ('promise','shared','log') and admin.amount(r['total']) and
                 admin.amount(r['reflected']) and r['reflected'] <= r['total'], 'amount')
        mark('costs')
    # Explicitly do not wait for environment to preview a disk layout. The holder
    # must authenticate that the components describe the same administrative batch.
    if result['log_match'] and x['costs'] and x['disks']:
        need(len({independent[k]['group'] for k in ('disks','costs','initial','log_meta')}) == 1,
             'layout_group')
        sample = dict(**disk,scope=SCOPE,origin=x['disks']['origin'],log_meta=x['log_meta']['body'])
        costs = dict(**c,scope=SCOPE,station_log=initial['station_log'])
        layout = entry.preview_06(admin,desk,sample,costs)
        need(layout['kind'] == 'PC_LAYOUT_ONLY','layout')
        result['layout'] = dict(kind='PC_LAYOUT_ONLY',primary=layout['primary'],backup=layout['backup'])
    return dict(step=SCOPE['step'],recipient=RECEIVER,review=result)
