"""Administrative verification in the protected supervisor. No source capture or issuer."""
from dataclasses import asdict
import json
import custody2 as base

s, o = base.s, base.origin
wire, need, digest = s.wire, s.need, s.digest


def _exact(obj, names):
    need(type(obj) is dict and set(obj)==set(names.split()),'schema')


def _history(batch, catalog, control, witness):
    """Only independently authenticated, already completed administrative events."""
    need(type(batch) is str and batch.strip() and wire(control)==wire(witness),'two histories')
    _exact(control,'batch checked reserved proofs approved preissue bound')
    need(control['batch']==batch,'batch')
    rows, issues = control['proofs'],control['preissue']
    need(type(rows) is list and type(issues) is list and len(rows)==len(issues)==3,'three')
    serials=[]
    def point(row):
        need(type(row['at']) is int and row['at']>0 and s.valid_hash(row['event']),'event')
        serials.append((row['at'],row['event']))
    for field, flags in [('checked','sources software protection'),
                         ('reserved','exclusive no_targets'),('approved','independent')]:
        row=control[field]
        _exact(row,'at event '+flags)
        need(all(row[k] is True for k in flags.split()),field)
    point(control['checked'])
    point(control['reserved'])
    for seed,row in zip(s.SEEDS,rows):
        _exact(row,'at event seed basis generation pins keys single_capture targets groups old_seals')
        point(row)
        need(type(row['seed']) is int and row['seed']==seed and
             row['basis']==o.basis(seed,catalog[seed]) and row['single_capture'] is True and
             all(row[k] is False for k in ('targets','groups','old_seals')), 'capture')
        pins=row['pins']
        _exact(pins,'roster columns projection')
        need(all(s.valid_hash(h) for h in (row['keys'],row['generation'],*pins.values())),
             'commitment')
        need(row['keys']==rows[0]['keys'] and all(pins[k]==rows[0]['pins'][k]
             for k in ('roster','columns')),'cohort')
    point(control['approved'])
    # Pre-issue receipts can precede projection approval. Neither depends on the binding.
    for seed,item in zip(s.SEEDS,issues):
        _exact(item,'seed issue authorization reservation at independent')
        need(type(item['seed']) is int and item['seed']==seed and type(item['issue']) is str
             and item['issue'].strip() and type(item['at']) is int and item['at']>0
             and item['independent'] is True,'preissue')
    bound=control['bound']
    _exact(bound,'at event plan tickets')
    point(bound)
    need(all(a[0]<b[0] for a,b in zip(serials,serials[1:])) and
         all(item['at']<bound['at'] for item in issues) and
         len(set(h for _,h in serials))==len(serials),'chronology')
    ids=[it[k] for it in issues for k in ('authorization','reservation')]
    need(len(set(ids))==6 and all(s.valid_hash(x) for x in ids) and
         len({it['issue'] for it in issues})==3,'distinct issues')
    return rows,issues,bound


def _match(plan,catalog,control,witness,bindings):
    rows,issues,bound=_history(plan.batch,catalog,control,witness)
    need(type(bindings) is tuple and len(bindings)==len(plan.tickets)==3 and
         bound['plan']==digest(wire(asdict(plan))) and
         wire(bound['tickets'])==wire([asdict(t) for t in plan.tickets]),'complete plan')
    pins = {t.expected_sha256 for t in plan.tickets}
    need(len(pins)==3 and pins.isdisjoint(it[k] for it in issues
         for k in ('authorization','reservation')),'circular')
    proofs=[]
    common=None
    systems=[]
    for seed,t,raw,row,issue in zip(s.SEEDS,plan.tickets,bindings,rows,issues):
        need(t.seed==seed and t.issue==issue['issue'],'ticket order')
        proof=dict(generation=row['generation'],basis=row['basis'],pins=row['pins'],
                   keys=row['keys'],receipt=row['event'])
        b=base._projection(seed,raw,t,plan.runtime,proof)
        c,y=b['common'],b['system']
        source=catalog[seed]
        need(all(c[k]==v for k,v in source['shared']['common'].items()) and
             all(y[k]==v for k,v in source['system'].items()) and
             all(y[k]==issue[k] for k in ('authorization','reservation')) and
             source['historical_index'] not in (t.expected_sha256,y['authorization'],
                                                y['reservation']),'originals')
        need(common is None or common==c,'same batch')
        need(all(y[k]!=other[k] for other in systems for k in s.SYSTEM if k!='projection'),
             'identity reuse')
        common=c
        systems.append(y)
        proofs.append(proof)
    return proofs


def _isolation(link,role):
    """Before launch and again in the fresh child before any snapshot delivery."""
    need(role in ('parent','child'),'side')
    expected=dict(isolated=True,private_channels=True,prior_complete=True,active=True,
                  permitted=[] if role=='parent' else [link.seed],no_inheritance=True)
    for desk in ('control','observer'):
        link.event(desk,'isolation',dict(side=role),expected)


def supervise(plan,seed,*,bindings,original_code,review_bytes,channels,launch):
    need(type(channels) is base.Channels and plan.profile=='BOUND_DEV','domain')
    base.joint._check_roots(plan)
    t=s._plan(plan,seed)
    s._previous(plan,seed)
    catalog=o.references(original_code,review_bytes)
    query=base._Link(plan,t,None,None,channels)
    histories=[]
    for desk in ('control','observer'):
        ans=query.call(desk,'source_history',dict(batch=plan.batch))
        _exact(ans,'event history')
        need(s.valid_hash(ans['event']),'authenticated history')
        histories.append(ans['history'])
    proofs=_match(plan,catalog,*histories,bindings)
    _isolation(query,'parent')
    index=s.SEEDS.index(seed)
    return base.supervise(plan,seed,binding_bytes=bindings[index],proof=proofs[index],
                          channels=channels,launch=launch)


def worker(plan,seed,*,binding_bytes,proof,channels,engine,original_code,review_bytes,receive_one):
    """In a fresh verified single-seed worker. No parent-supplied Snapshot."""
    try:
        link=base._bound(plan,seed,binding_bytes,proof,channels)
        _isolation(link,'child')
        need(wire(s._record(plan,seed,'slot'))==wire(link.scope),'slot')
        entry=link.load('reservation')['entry']
        need(s.valid_hash(entry),'entry')
        link.event('observer','one_transfer',dict(entry=entry,commitment=digest(wire(proof))),
                   dict(seed=seed,exclusive=True,retained=True,unspent=True))
        port=receive_one(seed,entry)
        need(port.seed==seed and port.binding_sha256==link.t.expected_sha256 and
             port.snap.seed==seed,'wrong member')
        base.worker(plan,seed,binding_bytes=binding_bytes,proof=proof,channels=channels,
                    engine=engine,original_code=original_code,review_bytes=review_bytes,port=port)
    except BaseException:
        raise SystemExit(1) from None
