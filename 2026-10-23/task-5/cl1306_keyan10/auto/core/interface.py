"""Private H and pair interfaces, draft only. No authority, key, file reader or launcher."""
import hashlib
import numpy as np
from types import MappingProxyType
from .spec import ALLOW,BINDING,EXPECTED
from . import fields,identity
from .pair import need
from .bounds import SEEDS

def project(m,blob,want,expected_identity):
    # Decoder checks the complete authenticated payload, including non-projected spans.
    need(hashlib.sha256(blob).hexdigest()==want)
    a,z,layout=m.HO.load(blob,want)
    need(layout==EXPECTED==m.HO.FIELDS and set(a)==set(EXPECTED))
    need(z==expected_identity and z['mode']=='real' and z['system'] in SEEDS)
    need(set(fields.CHECK)==set(BINDING) and set(fields.DECISION)==set(ALLOW))
    m.HO.validate_binding_values(a)
    for arm in ('n6','s'):
        for key in ('mu','safe_sd','ybar','beta','alpha'):
            need(np.isfinite(a[arm+'.'+key]).all())
        need(not np.isnan(a[arm+'.tau'][0]))
    for name in ('n6.kappa','n6.V','n6.b_mm','s.lam','pdiff.mean','pdiff.sd'):
        need(np.isfinite(a[name]).all())
    # A bytes-backed field cannot regain writeability or retain any byte from another field.
    result={}
    for name in ALLOW:
        dt,shape=EXPECTED[name]
        raw=a[name].tobytes(order='C')
        v=np.frombuffer(raw,dtype=dt).reshape(shape)
        need(not v.flags.writeable and not np.shares_memory(v,a[name]))
        result[name]=v
    need(sum(x.nbytes for x in result.values())==144021//3)
    return MappingProxyType(result)

def before(run,roster,second):
    need(run.scope=='AutoBot-unlabelled-pair-full-menu')
    need(run.owner_grant_and_counter_committed() is True and run.quarantine_ready() is True)
    need(run.bind_sources_without_reopen() is True)
    third=identity.independent_roster(*run.verified_three_roster_sources())
    need(tuple(roster)==tuple(second)==third)
    need(run.cache_writers_excluded_for_lifetime() is True)
    need(run.cpu_memory_budget_proven() is True)
    need(run.supervised_parent_tree_pinned() is True)
    need(run.evaluate_or_reopen_enabled() is False)

def peer(run,proc,seed):
    record=run.parent_records.current_identity(proc)
    need(record==run.parent_records.initial_identity(seed,run.grant))
    need(set(record)=={'host','boot','pid','birth','uid','executable','loaded_tree','runtime',
                      'channel','seed','grant','private_domain'})
    need(record['grant']==run.grant and record['seed']==seed)
    need(all(v is not None and v!='' for v in record.values()))
    need(run.parent_records.approved(record) is True)
    return record

def barrier(run,workers):
    need(set(workers)==set(SEEDS))
    seen=set();links=set()
    for s,(proc,channel) in workers.items():
        r=peer(run,proc,s)
        need(run.parent_records.channel_matches(channel,proc,r) is True)
        need(run.parent_records.cpu_only_since_start(r) is True)
        need(run.checked_once(s) is True)
        seen.add((r['host'],r['boot'],r['pid'],r['birth']))
        links.add(r['channel'])
    need(len(seen)==len(links)==3)
    need(run.historical_receipts_same_grant(SEEDS) is True)
    need(run.updated_cpu_and_device_capacity() is True)

def close(run,workers,results):
    need(set(results)=={('H','U'),('H','O'),('H','Fo'),('Fo','Fu'),('Fu','U'),('O','U')})
    need((results['H','O'] is None)==(results['O','U'] is None))
    expected={(seed,b,k) for seed in (*SEEDS,'mean') for b in ('N6','S') for k in (2,3,5)}
    for bridge,cells in results.items():
        if cells is None:need('O' in bridge);continue
        need(set(cells)==expected and all(x>=0 for x in cells.values()))
    need(run.original_exits_and_eof_bound(SEEDS) is True and run.counters_reconciled() is True)
    need(run.only_approved_restricted_scalars_and_index() is True)
    need(run.commit_restricted_summary_only(results) is True)
    need(run.independent_durable_acknowledgment() is True)
