"""Original coordinator memory only. No I/O, registration, lease creation,
test, fallback, service, execution, or resource defaults. Do not import the
planning example. Use the already authenticated original operator projections.
"""
import hashlib
import json

EVENT = 'b01faecfadcaed37044773a428971cb131beef403f0f893c5e74b05a9a2c9e26'
OWNER = 'aaa216b6e4dc8b6c129a557554d48b14fc43b9cf1c7a064c81ac0c8992d6a11d'
OFF = 'cb79ea61a8992450516029dbb4a0a6e56de596f2575812879d4b742a41e53d49'
LOADER = '509f7601164692b3972308e00858bbf29f17418cc94c85daeb5fc5fcb3caf681'
RUN = 'HP07-a02'
GRANT = '694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6'
MANIFEST = '39da87332db3f41ec41969823d8b5d146c74e3365f4bb14425ce97d3295d6996'
FIXED = dict(target='241', executor='01a26fb4-fe0d-71a1-9379-297cee1e1da9',
    objects_sha256='972992bd15dfe7d9ddc016853db5f8ec2da56fe6fcb0204076ff1c01e36642ef',
    pins_sha='a410cd23ec7207a75df7b911f739a54103620238d2b618f3bec1c67f064900ae',
    plan_sha='394c3c1755b5f1b2d80558b4abe174cb93201698a1158a5b3dd3970128414053',
    reviews=['e32966df65da021864d2828f156dfeb4e8f59b435861e186f20fb56cf2c62485',
             'c9e5cfeaf6bcc8a7168a962d78fbefa6e25d830e3e0a854cb11c8097eed92d96',
             'db8ff696a2d90b56a193d62da53a892664e5f72d65c9990e8508de1f46f4ffae',
             '0015160ab905b3dcacab73cd6f1eacc81e56f1ae9ff4a2f83083f028984bcde1'])
DECISIONS = dict(
    lifetime_decision='d5e73c88931ceda0b9821fc7b35fd49b0cfce24bbc09eb7d52220c48382939dd',
    bytes_decision='2441bfab72f3310e7d4eb49bbd8389ba9a1da5480fcc4012ddb945bde0c09d1c')
COMMON = 'authenticated run grant manifest host uid boot quota_basis runtime_basis domain_basis source_conflicts'
SITE = 'valid_from_ns valid_until_ns binaries gpu_uuid gpu_index compute_pids controls limits'
SCHEDULE = 'assigned order_resolved exit_restricted uninterrupted start_ns end_ns full_run_ns fd_room concurrent net release_basis'
PHASES = set('cache0 load1 load2 load3 cpu3 weight1 pair1 send1 weight2 pair2 send2 weight3 pair3 send3 audit3'.split())


def need(ok):
    if not ok:
        raise ValueError('HP07 HOLD before P')


def take(source, names):
    return {k:source[k] for k in names.split()}


def fixed(row, fields):
    for k,v in fields.items():
        if k in row:
            need(row[k] == v)


def wire(o):
    return json.dumps(o, ensure_ascii=True, allow_nan=False, sort_keys=True,
                      separators=(',',':')).encode('ascii')


def unique(pairs):
    need(len(pairs)==len(dict(pairs)))
    return dict(pairs)


def check_raw(raw, pin):
    need(type(raw) is bytes and hashlib.sha256(raw).hexdigest()==pin)


def project(site, schedule, costs):
    """Create unsigned projections BEFORE the coordinator binds the exact bytes.
    site and schedule carry independently verified original fields. costs is
    the approved portion of that same assessment, including supported limits
    for the actual process and actual phases. No proof inferred from amounts.
    If originals already exist, use arguments directly and preserve their bytes.
    """
    common = take(site, COMMON)
    need(common['authenticated'] is True and schedule['authenticated'] is True)
    need(wire(common)==wire(take(schedule, COMMON)))
    need((common['run'],common['grant'],common['manifest'])==(RUN,GRANT,MANIFEST))
    need(type(common['source_conflicts']) is int and common['source_conflicts']==0)
    need(schedule['assigned']==RUN and schedule['uninterrupted'] is True)
    need(schedule['order_resolved'] is True and schedule['exit_restricted'] is True)
    need(site['controls']['peak_bounds_supported'] is True)
    need(site['controls']['effective_limits'] is True)
    need('mtr06_accepted' not in site['controls'])
    need(site['controls']['mtr06_resource_clear'] is True and site['controls']['gpu0_released'] is True)
    need(site['compute_pids'] in ([],()))
    fixed(site,FIXED)
    fixed(site['evidence'],DECISIONS)
    evidence = take(site['evidence'],'technical_review origin_admission mtr_accept_release original_domain')
    need(set(site['evidence']) <= (set(evidence)|set(DECISIONS)))
    need(schedule['release_basis']==evidence['mtr_accept_release'])
    need(not {'release_pin','sha256','pc_prelog','admission_sha256'}.intersection(set(site)|set(schedule)))
    values = take(costs,'planned cpu allowance gpu')
    extra = take(costs,'fd_peak extra')
    fixed(site,values)
    fixed(schedule,extra)
    for mapping in (schedule['net'],schedule['concurrent'],extra['extra']):
        need(set(mapping)==PHASES)
    left = dict(common,**FIXED,**take(site,SITE),**values,evidence=dict(evidence,**DECISIONS))
    right = dict(common,**take(schedule,SCHEDULE),**extra)
    # No hashes of the two envelopes inside themselves. No PC prefix yet.
    return wire(left), wire(right)


def arguments(event_source, loader, owner, pc_off, site_raw, schedule_raw,
              site_pin, schedule_pin, lease):
    """Return the six positional arguments for the already pinned
    event241_r2.hp07. The original coordinator supplies the two independent
    authenticated pins and real lease. Its own lease.confirmed is called
    exactly once in accept24_split, never here. No code loaded by this unit.
    """
    for raw,pin in ((event_source,EVENT),(loader,LOADER),(owner,OWNER),(pc_off,OFF),
                    (site_raw,site_pin),(schedule_raw,schedule_pin)):
        check_raw(raw,pin)
    site,schedule = (json.loads(raw,object_pairs_hook=unique)
                     for raw in (site_raw,schedule_raw))
    for row in (site,schedule):
        need(row['authenticated'] is True)
        need(not {'release_pin','sha256'}.intersection(row))
    need(schedule['end_ns']<=min(site['valid_until_ns'],lease.until_ns))
    need(site['controls']['peak_bounds_supported'] is True)
    originals = dict(owner=owner, site=site_raw, schedule=schedule_raw)
    return loader,originals,site_pin,schedule_pin,lease,pc_off
