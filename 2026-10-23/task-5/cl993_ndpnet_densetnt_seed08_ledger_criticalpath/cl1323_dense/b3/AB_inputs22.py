"""In-memory argument assembly in the authenticated original domain, outside AB.
No CLI, network, file I/O, signing, journal, registration, subprocess, or offer.
Inputs must come from the responsible original operators. Never relay private drafts.
Use with the independently verified AB directory already on the original import path.
"""
from pathlib import PurePosixPath
from parent14 import A,I,B,PY,FOLLOW as AUTH14,cmdline
from registry_ab import OWNER,REQUEST,DECISION,SCOPE
from profile13 import FOLLOW,PROFILE,ROUTE,LIMITS,ident,need,pinned
from bridge.admission import PINS,ROLE
from bridge.controller import ROOT,KEYS
from bridge.reader import CACHE,FEATURES,NATIVE,CACHE_SHA,FEATURES_SHA
from bridge.transfer import WEIGHTS,SEEDS,SIZE,INDEX,sha
from entry_ab import HOSTS

AB='dc464252458fc69766e3397cb2f4cff56d9eb732f1a60d9e74ccbf35302debd6'
NAS='c6bfcde91f505b63eb28115d93fcb83c7aa25ce3e2ff4ae7d781cacee720efef'
SCHEDULE='6be6c02de0f3e1036f3feb5e1c33168160f970cfb282dbb38a8788261e91c988'
HISTORICAL=14291
TIMING=4*HISTORICAL+4*3600
ROUND=((SIZE+4095)//4096)*4096
COMMON=('scope','host_identity','attempt','review','authority','chain','environment',
        'evidence','B1_closes','B2_close_admin','same_build','original_retained')
def subset(d,fields):
    return {k:d[k] for k in fields}
def positive(*ns):
    need(all(type(n) is int and n>0 for n in ns))
def merge(src,**values):
    need(all(k not in src or src[k]==v for k,v in values.items()))
    return dict(src,**values)

def layout(manifest,role,code_root,journal):
    """Can precompute before handoff. No touch of the named paths."""
    need(role in (A,I,B) and sha(manifest)==AB)
    for path in (code_root,journal):
        p=PurePosixPath(path)
        need(p.is_absolute() and '..' not in p.parts and str(p)==path)
    need(code_root!=journal and not journal.startswith(code_root+'/'))
    files={}
    for row in manifest.decode('ascii').splitlines():
        h,n=row.split('  ')
        pinned(h)
        files[code_root+'/'+n]=h
    need(len(files)==34)
    worker=[PY[role],'-I','-B',code_root+'/parent14.py',role]
    return dict(role=role,root=code_root,journal=journal,files=files,code=ident(files),
                entry=files[code_root+'/entry_ab.py'],worker=worker,command=cmdline(worker),
                parent=worker+[journal],parent_command=cmdline(worker+[journal]),
                dossier=journal+'/DenseTNT-LAB-'+role+'-dossier')

def budget(readings,new_commitments,overhead,through,expiry,issue_by,now,timing_pin,seconds=TIMING):
    """Fresh authenticated dual observations for the same NAS home, supplied at handoff.
    Keep overhead and commitments on the right side exactly once."""
    need(set(readings)=={A,I} and type(new_commitments) is int and new_commitments>=0)
    positive(overhead,seconds)
    need(overhead>=10**9 and seconds>=TIMING and now<issue_by<=expiry-seconds)
    need(expiry<=through and expiry-now<=86400)
    pinned(timing_pin)
    for role,x in readings.items():
        need(x['host']==ROLE[role] and x['user']=='thsxw' and x['domain_verified'] is True)
        positive(x['available'])
        pinned(x['receipt'])
        need(x['observed']<=now and x['applicable_until']>=expiry)
    effective=min(x['available'] for x in readings.values())
    competing=10**12+new_commitments
    need(effective>=51420000000+overhead+competing)
    quota=dict(owner=NAS,schedule=SCHEDULE,readings=readings,added=new_commitments,
               overhead=overhead,through=through,expiry=expiry)
    return dict(scope=ROUTE,through=through,expiry=expiry,effective=effective,overhead=overhead,
                competing=competing,quota_and_load=ident(quota),all_three_seconds=seconds,
                timing_evidence=timing_pin),quota

def basis(order_sha,folds):
    pinned(order_sha);pinned(folds)
    return dict(model='DenseTNT',roster=INDEX,cache_sha=CACHE_SHA,features_sha=FEATURES_SHA,
                native=str(NATIVE),cache=str(CACHE),features=str(FEATURES),
                order_sha=order_sha,folds=folds)

def plan(layout,approved,closes,*,pairs=None,origin=None,space=None,accepted=None,reference=None):
    """Each end constructs its own plan. Exchange authenticated plan digests only."""
    r=layout['role']
    need(set(closes)==set(KEYS))
    for k,v in closes.items():
        need(v['family']==approved['B1_closes'] and v['outer_rc']==int(k=='20261006'))
        need(v['B1_rc']==v['B2_rc']==0 and v['B1_readback'] is v['B2_independent'] is True)
        need(v['B1_build']==v['B2_build'])
        for h in ('B1_build','anchor','B1_receipt','B2_admin'):pinned(v[h])
    p=dict(subset(approved,COMMON),stage=r,host=ROLE[r],root=ROOT,code=layout['code'],
           entry=layout['entry'],route=ROUTE,model='DenseTNT',seeds=list(SEEDS),pins=PINS,
           weights={str(s):WEIGHTS[s] for s in SEEDS},anchors={k:v['anchor'] for k,v in closes.items()})
    if r==B:
        need(p['scope']=='unlabelled-inputs-only' and accepted['summary']['no_hold'] is True)
        need(set(accepted['summary']['acks'])==set(KEYS))
        need(reference==basis(reference['order_sha'],reference['folds']))
        need(set(approved['intakes'])==set(KEYS))
        for v in approved['intakes'].values():pinned(v)
        return dict(p,basis=ident(reference),intakes=approved['intakes'],
                    independent_code=layout['files'][layout['root']+'/bridge/reader.py'])
    need(set(pairs)==set(KEYS) and len(set(pairs.values()))==3)
    for v in pairs.values():pinned(v)
    p.update(profile=PROFILE,limits=list(LIMITS),io_timeout=86400,pair=pairs,
             route_from='118',route_to='241',per_seed=SIZE,total=3*SIZE,
             payload_only='R9',encoding='uncompressed',builds={k:v['B1_build'] for k,v in closes.items()})
    if r==A:
        need(set(origin)==set(KEYS))
        for k,g in origin.items():
            need(ident(g)==closes[k]['origin'] and g['seed']==int(k) and g['build']==p['builds'][k])
            from bridge.anchors22 import validate_family
            validate_family(g['lineage'],p['B1_closes'])
            seed=g['lineage']['seeds'][k]
            need(g['attempt']==seed['id'] and g['seed']==seed['seed'])
            for field in ('start','manifest','ticket','outer_exit','complete','build','environment','devices'):
                need(g[field]==seed[field])
            need(seed['close_result']==closes[k]['B1_receipt'])
            need(seed['outer_rc']==closes[k]['outer_rc'] and seed['outer_exit']==closes[k]['outer_exit'])
        p['origin']=origin
    else:
        p.update(subset(space,('leave','reserved_inodes','index_and_peak','remaining_extra')))
        need(set(p['remaining_extra'])==set(KEYS) and p['remaining_extra'][KEYS[0]]==p['index_and_peak'])
        positive(p['leave'],p['reserved_inodes'],p['index_and_peak'],*p['remaining_extra'].values())
        need(space['block']==4096 and space['inodes']>=9+p['reserved_inodes'])
        need(min(space['available'],space['commitment'])>=3*ROUND+p['leave']+p['index_and_peak'])
    return p

def paired(plans,commands,pairs,drive):
    """Both original operators bind the same absolute deadline and full budget."""
    need(set(plans)==set(commands)=={A,I} and len(set(plans.values()))==2)
    for v in (*plans.values(),*commands.values(),*pairs.values()):pinned(v)
    need(drive['scope']==ROUTE and 0<drive['expiry']<=drive['through'])
    return dict(route=ROUTE,plans=plans,commands=commands,pairs=pairs,timeout=86400,
                expiry=drive['expiry'],drive_capacity_proof=ident(drive))

def draft(layout,p,site,evidence,release,*,pair=None,drive=None,pair_pins=None,accepted=None,reference=None):
    """Unsigned preimage only. Any conflict with the independent evidence stops assembly.
    Real flags, prior records, loaded identities, allocation and attempt come from custody."""
    r=layout['role']
    need(p['stage']==r and p['code']==layout['code'] and p['entry']==layout['entry'])
    need(site['site_pass'] is site['original_register'] is site['detached'] is True and site['hold'] is False)
    need(site['session'] and site['valid_through']>=release['expiry']>evidence['issue_by'])
    need(evidence['prior']=='unspent' and evidence['no_retry'] is True)
    need(evidence['journal']==evidence['registry_parent_stat'])
    need(evidence['CL1205_retained'] is evidence['originals_retained'] is True)
    need(release['original_records'][evidence['prior_receipt']]==ident(p))
    need(evidence['runtime_files'] and release['original_records'][evidence['loaded_receipt']]==ident(evidence['runtime_files']))
    need(release['verified_host']==p['host_identity'])
    need(set(evidence['closes'])==set(KEYS))
    for k,row in evidence['closes'].items():
        need(row['B1_rc']==row['B2_rc']==0 and row['B1_readback'] is row['B2_independent'] is True)
        need(row['B1_build']==row['B2_build'] and row['anchor']==p['anchors'][k])
        if r!=B:need(row['B1_build']==p['builds'][k])
        if r==A:need(row['origin']==ident(p['origin'][k]))
    e=merge(evidence,**subset(p,COMMON),host=p['host'],hostname=HOSTS[r],plan=ident(p),
            binding=[OWNER,DECISION,REQUEST,SCOPE,FOLLOW],followup=FOLLOW,route=ROUTE,
            release_scope='B' if r==B else 'A',interpreter=PY[r],code=p['code'],entry=p['entry'],
            code_files=layout['files'],runtime=ident(evidence['runtime_files']))
    t=merge(release,role=r,plan=ident(p),command=layout['command'])
    d=dict(subset(site,('session','detached','original_register','site_pass','valid_through','hold')),
           authority14=AUTH14,plan=p,code_root=layout['root'],parent_command=layout['parent_command'])
    if r==B:
        need(t['provider_absent'] is True and p['basis']==ident(reference))
        need(ident(accepted)==site['accepted_pin'] and accepted['summary']['no_hold'] is True)
        e=merge(e,A_close=accepted['summary'],basis=p['basis'],independent_code=p['independent_code'])
        t=merge(t,source=accepted['source'],intake=accepted['intake'],reconciled=ident(accepted['summary']))
        d.update(accept_pin=site['accepted_pin'],basis=reference)
    else:
        # Exchange ident(pair) over the two authenticated original sessions before drafting.
        # Do not derive the peer's pin from a local copy of the pair.
        need(set(pair_pins)=={A,I} and pair_pins[A]==pair_pins[I]==ident(pair))
        need(t['expiry']==pair['expiry']==drive['expiry'])
        need(pair['drive_capacity_proof']==ident(drive))
        need(pair['plans'][r]==ident(p) and pair['commands'][r]==layout['command'])
        need(pair['pairs']==p['pair'] and pair['timeout']==p['io_timeout'])
        need(drive['through']>=t['expiry']>=e['issue_by']+drive['all_three_seconds'])
        need(drive['scope']==ROUTE and drive['all_three_seconds']>=TIMING)
        need(drive['competing']>=10**12 and drive['overhead']>=10**9)
        need(drive['effective']>=51420000000+drive['overhead']+drive['competing'])
        pinned(drive['quota_and_load']);pinned(drive['timing_evidence'])
        need(t['no_other_route'] is True and ident(t['commitments'])==e['quota_receipt'])
        e=merge(e,paired_plans=pair['plans'],pair=p['pair'],profile=PROFILE)
        both=dict(plans=pair['plans'],route=ROUTE,pairs=p['pair'],profile=PROFILE)
        t=merge(t,route=ROUTE,pairs=p['pair'],timeout=pair['timeout'],pair_pin=ident(pair),
                drive_capacity_proof=ident(drive),drive_budget=drive['effective'],
                two_sided=ident(both),commitment_digest=e['quota_receipt'])
        if r==I:
            need(e['granule']==4096 and len(e['target_identity'])==2)
            t=merge(t,rounded_per_seed=ROUND)
        else:need(len(e['source_reserve'])==2)
        d.update(pair=pair,drive=drive)
    t=merge(t,local_evidence=ident(e))
    return dict(d,evidence=e,release=t,release_pin=ident(t))
