"""HP07-a01 administrative projections only. No I/O, lease, callback invocation or launch."""
import hashlib
import json

PINS = ('03f7569936c9a10f33a35bb8c4f7f65def2d9f638127cab1103837a5c5eb3bcd',
        'b675386dfbb1ed6c18c7884bb0347506241f16a85a5f13108029bdd50cdaaaa7')
PAYLOAD = dict(cache0=4242080040,load1=27236946232,load2=50184503724,
               load3=73132061216,cpu3=73084752516,
               weight1=73012488468,pair1=74599901844,send1=73116535668,
               weight2=50146822992,pair2=51734236368,send2=50250870192,
               weight3=27281157516,pair3=28868570892,send3=27385204716,
               audit3=4415492040)

def need(v):
    if not v:
        raise ValueError('HP07-a01 hold before receiver')

def amount(v):
    need(type(v) is int and v>=0)
    return v

def total(rows):
    need(type(rows) is dict and all(type(k) is str and k.strip() for k in rows))
    return sum(map(amount,rows.values()))

def budget(costs,net,concurrent):
    need(set(net)==set(concurrent)==set(costs['extra'])==set(PAYLOAD))
    need(set(costs['cpu'])=={'6','7','8'})
    strict=74832956439+total(costs['planned'])+sum(map(total,costs['cpu'].values()))+1
    phase={k:p+amount(costs['extra'][k])+1 for k,p in PAYLOAD.items()}
    floor=max(107045211160,strict,max(phase.values()))
    free={k:amount(net[k])-amount(concurrent[k]) for k in PAYLOAD}
    return dict(required=floor,phase=phase,available=free,
                margin={k:n-floor for k,n in free.items()},
                gpu_required=max(19327352833,total(costs['gpu'])+1))

def disk_record(site,schedule,*,unreflected,site_net_caps):
    total(unreflected)
    total(site_net_caps)
    need(site['run']==schedule['run']=='HP07-a01' and site['boot']==schedule['boot'])
    need(amount(schedule['start_ns'])<amount(schedule['end_ns']))
    record={k:schedule[k] for k in ('run','boot','start_ns','end_ns')}
    record.update(unreflected=unreflected,site_net_caps=site_net_caps)
    return json.dumps(record,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')

def project(*,site,schedule,costs,allocation,unreflected,site_net_caps,commitments_pin,
            a01,a02,common,authenticate,retain,adjudicate):
    # Original parent supplies the actual observations and independently bound disk pin.
    for b,h in zip((a01,a02),PINS):
        need(type(b) is bytes and hashlib.sha256(b).hexdigest()==h)
    need(set(common)=={'device','inputs','environment'})
    need(all(type(b) is bytes and b for b in common.values()))
    need(all(callable(f) for f in (authenticate,retain,adjudicate)))
    need('mtr06_accepted' not in site['controls'] and 'mtr_accept_release' not in site['evidence'])
    need('release_basis' not in schedule and site.get('quota_basis')==schedule.get('quota_basis'))
    need(site['limits'].get('disk',{})=={})
    need(amount(schedule['k6_overlap_bytes'])==amount(schedule['k6_status']['active_including_replacements'])==0)
    need(allocation['exclude_k6_until']=='Registry.close')
    b=budget(costs,schedule['net'],schedule['concurrent'])
    need(b['required']<=amount(allocation['reserve_bytes'])<=min(b['available'].values()))
    raw=disk_record(site,schedule,unreflected=unreflected,site_net_caps=site_net_caps)
    need(hashlib.sha256(raw).hexdigest()==commitments_pin)
    return dict(site=site,schedule=schedule,costs=costs,allocation=allocation,
                commitments=raw,commitments_pin=commitments_pin,a01=a01,a02=a02,
                common=common,authenticate=authenticate,retain=retain,adjudicate=adjudicate)
