"""29A, first dev gate only. Pure in-memory review; no I/O or launch branch.
The authorized holder authenticates each source, actual times and every file
before projecting it. Input labels, hashes and Booleans cannot do that here.
"""
STEP = '01_s06_f3'
SEED = 20261006
USE = 'minimum_usability_gate'
ROLES = ('request','worker','launch','spec','probe','bindings')
VOLS = ('home','evo')


class Block(Exception):
    pass


def require(ok, why):
    if not ok:
        raise Block(why)


def _scope(obj, final):
    keys = {'step','seed','purpose'} | ({'issue','lease'} if final else set())
    require(type(obj) is dict and set(obj) == keys and
            (obj['step'],obj['seed'],obj['purpose']) == (STEP,SEED,USE)
            and type(obj['seed']) is int, 'first_scope')


def _log(admin, sample, keeper):
    meta = sample['log_meta']
    fields = ('real','dev','inode','length','writable')
    require(set(meta) == set(fields) | {'regular'} and meta['regular'] is True and
            admin.text(meta['real']) and admin.amount(meta['length']) and
            admin.amount(meta['inode']) and meta['inode'] and
            admin.amount(meta['dev']) and meta['writable'] is True, 'log_file')
    f = {k:meta[k] for k in fields}
    require(f == keeper['station_log'], 'log_target')
    return f


def _sample(admin, desk, sample, keeper, final):
    """Two comparable captures on the same two devices, never a collection API."""
    required = {'scope','origin','rounds','log_meta','control_dev'}
    require(set(sample) == required | ({'runtime','request'} if final else set()), 'sample_fields')
    _scope(sample['scope'], final)
    require(keeper['scope'] == sample['scope'] and admin.text(sample['origin']), 'sample_scope')
    before, after = sample['rounds']
    for point in (before, after):
        require(set(point) == {'at_ns','parents'} and admin.amount(point['at_ns']) and
                set(point['parents']) == set(VOLS), 'pair')
    require(0 < before['at_ns'] < after['at_ns'], 'time')
    parents = {}
    for name in VOLS:
        a, b = (point['parents'][name] for point in (before, after))
        for p in (a,b):
            require(set(p) == {'resolved','writable','searchable','directory','dev','device_id',
                                'unambiguous','bavail','frsize','sectors'} and
                    p['resolved'] == desk.PARENTS[name] and p['writable'] is True and
                    p['searchable'] is True and p['directory'] is True, 'parent')
            require(p['unambiguous'] is True and admin.text(p['device_id']) and
                    all(admin.amount(p[k]) for k in ('dev','bavail','frsize','sectors')) and
                    p['frsize'] > 0, 'device_evidence')
        require((a['dev'],a['device_id']) == (b['dev'],b['device_id']), 'changed_device')
        require(b['sectors'] >= a['sectors'], 'counter')
        parents[name] = dict(resolved=b['resolved'],writable=True,dev=b['dev'],device_id=b['device_id'],
                             free=b['bavail']*b['frsize'],writes=(b['sectors']-a['sectors'])*512)
    require(admin.amount(sample['control_dev']), 'control')
    return dict(parents=parents,control_dev=sample['control_dev'],station_log=_log(admin,sample,keeper),
                scope=sample['scope'],origin=sample['origin'],time_ns=after['at_ns'])


def preview_06(admin, desk, sample, costs):
    """Before a request exists. No issuer, reservation, history, or permit here."""
    a = _sample(admin, desk, sample, costs, False)
    v = admin.volumes(desk.PARENTS, a, costs)
    # 'fresh' only lets the existing arithmetic operate on this one sample pair.
    # No output field confers fresh_at_handoff. A separate live check is mandatory.
    choice = desk.volumes({'fresh':True, 'volumes':v}, 'f3')
    return dict(kind='PC_LAYOUT_ONLY',primary=choice,backup=next(k for k in VOLS if k != choice),
                volume_terms=v,interval_ns=tuple(c['at_ns'] for c in sample['rounds']))


def review_06(admin, desk, row, reviewed, environment, keeper, sample, initial,
              approved, received, checks, historical, current):
    """Final projection only. Exceptions always mean no handoff.
    approved/received are independent administrative projections of the same
    release and file readback. historical/current are a separate later input.
    """
    scope = reviewed['scope']
    _scope(scope, True)
    require(row['previous'] == 'custodian_initial' and row['mode'] == 'f3' and
            reviewed['parents'] == desk.PARENTS, 'first')
    require(sample['scope'] == scope == initial['scope'] == checks['scope'], 'scope')
    actual = _sample(admin, desk, sample, keeper, True)
    actual.update(request=sample['request'],runtime=sample['runtime'])
    part = admin.project(row, reviewed, environment, keeper, actual)
    require(part['kind'] == 'PC_PARTIAL_ONLY' and part['step'] == STEP and
            part['issue'] == scope['issue'], 'projection')
    require(initial['sha256'] == reviewed['previous_pin'] and initial['head'] == part['prior_head']
            and initial['pc_log_id'] == keeper['pc_log_id'] and
            initial['custodian'] == keeper['custodian'], 'initial_identity')
    for obj in (approved,received):
        require(obj['scope'] == scope and set(obj['pins']) == set(ROLES) and
                all(admin.digest(h) for h in obj['pins'].values()), 'six_pins')
    require(admin.text(approved['recipient']) and approved['recipient'] == received['recipient']
            and approved['recipient'] == checks['recipient'], 'recipient')
    require(approved['pins'] == received['pins'] and approved['pins']['request'] == part['request']
            and approved['pins']['probe'] == row['probe_bytes_sha256'], 'readback')
    require(approved['owner_pin'] == received['owner_pin'] == reviewed['owner_pin'], 'gate_ref')
    require(approved['runtime'] == received['runtime'] == part['expected_runtime'], 'spec_runtime')
    v = part['volumes']
    state = dict(volumes=v,fresh=reviewed['fresh_at_handoff'])
    primary = desk.volumes(state, 'f3')
    backup = next(k for k in VOLS if k != primary)
    targets = dict(destination=desk.PARENTS[primary]+'/'+STEP,backup=desk.PARENTS[backup]+'/'+STEP,
                   log=part['log'])
    require(approved['targets'] == received['targets'] == targets, 'layout')
    for st in (historical,current):
        require(type(st) is dict and set(st) == {'path','size','mtime_s'} and
                admin.text(st['path']) and admin.amount(st['size']) and
                type(st['mtime_s']) is int, 'history_fields')
    # desk.review calls its own history() and volumes(), with an empty prior-step archive.
    for field in ('detached','external_witness','owner_scope','owner_checked','all_dependencies_verified',
                  'pending','log_reconciled'):
        state[field] = checks[field]
    for field in ('exclusive','womd_clear','unused','in_flight'):
        state[field] = keeper[field]
    def triple(obj):
        return tuple(obj['pins'][k] for k in ROLES[:3])
    state.update(stat=current,primary=primary,approved_final=triple(approved),readback=triple(received),
                 gate_pin=approved['owner_pin'],current_pin=reviewed['owner_pin'])
    return desk.review(0,state,[],[dict(seed=SEED,h5=historical)])
