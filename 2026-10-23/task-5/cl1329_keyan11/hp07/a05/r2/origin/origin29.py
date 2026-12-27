"""Pure in-memory projection for the original scheduler. No access or reservation."""
import hashlib,json

def need(x):
    if not x:raise ValueError('HP07-a05 hold before commit')

def digest(b):
    need(type(b) is bytes and b)
    return hashlib.sha256(b).hexdigest()

def assemble(*,offer,holder,common,live_site,live_schedule,allocation,other_ram,
             costs,inputs,**receipt):
    """inputs is the coordinator-verified inputs29 module. other_ram maps each
    other scheduled commitment to its complete per-phase incremental bytes.
    Empty is only for a scheduler-confirmed absence of future commitments.
    net excludes current use. HP07 growth belongs in costs only.
    """
    need(digest(holder)=='5a4e2888937a15341dc69f16e2481ec61131d041e05a3ff5645eb8ee2d3f28cd')
    h=json.loads(holder)
    need(digest(offer)==h['offer'])
    o=json.loads(offer)
    need({k:digest(v) for k,v in common.items()}==h['common'])
    need(digest(receipt['a01'])==o['k6_originals'][0] and digest(receipt['a02'])==o['k6_originals'][1])
    need(allocation['authority']==h['authority'] and allocation['run']==h['run'])
    need(all(live_site.get(k,v)==v for k,v in o['site_identity'].items()))
    site=dict(o['site_identity'],**live_site)
    need(site['source_conflicts']==h['known_reported_source_conflicts']==live_schedule['source_conflicts'])
    need(site['authenticated'] is live_schedule['authenticated'] is True)
    need(site['controls']['peak_bounds_supported'] is True)
    need(type(other_ram) is dict and h['holder'] not in other_ram)
    concurrent=dict(h['holder_other_ram_increment'])
    for name,row in other_ram.items():
        need(type(name) is str and name.strip() and set(row)==set(concurrent))
        for k,n in row.items():
            need(type(n) is int and n>=0)
            concurrent[k]+=n
    need(live_schedule.get('concurrent',concurrent)==concurrent)
    schedule=dict(live_schedule,concurrent=concurrent)
    calc=inputs.budget(costs,schedule['net'],concurrent)
    need(calc['required']<=allocation['reserve_bytes']<=site['limits']['ram']['available'])
    need(calc['gpu_required']<=site['limits']['gpu']['free'])
    return inputs.project(site=site,schedule=schedule,costs=costs,allocation=allocation,
                          common=common,**receipt)
