"""Unissued administrative adapter. No file, command, authorization or log access.
All authority and source authentication remain with the independent holders.
The return value is only input to the original review, never a launch decision.
"""
import hashlib
import json
import re

class Missing(Exception):
    pass

def require(test, reason):
    if not test:
        raise Missing(reason)

def pin(obj):
    raw = json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':'),
                     allow_nan=False).encode('utf-8') + b'\n'
    return hashlib.sha256(raw).hexdigest()

def digest(value):
    return type(value) is str and re.fullmatch('[0-9a-f]{64}', value) is not None

def text(value):
    return type(value) is str and bool(value.strip())

def amount(value):
    return type(value) is int and value >= 0

MODULES = ('numpy h5py scoring_entries access_io f3_inputs mtr_binding preconditions '
           'order_gate packing_gate registered_scores wfledger cl149_gate cl131 '
           'cl131.common cl131.scoring wfledger.scoring wfledger.storage wfledger.history '
           'wfledger.ledger wfledger.radii wfledger.packing').split()

def runtime_reference(source, reviewed, actual):
    # Independent reference accompanies this step, never filled from actual.
    require(type(source) is dict and source.get('runtime'), 'environment_source')
    require(source['scope'] == reviewed['scope'] and pin(source) == reviewed['env_pin'], 'environment_pin')
    env = source['runtime']
    require(text(source.get('origin')) and source['origin'] != actual['origin'], 'independent_source')
    require(text(env['host']) and env['host'] == reviewed['host'], 'host')
    require(set(env['versions']) == {'python','numpy','h5py'} and
            all(text(x) for x in env['versions'].values()), 'versions')
    require(set(env['modules']) == set(MODULES) and env['python']['path'] == reviewed['python'], 'interpreter')
    for rec in [env['python'], *env['modules'].values()]:
        require(text(rec['path']) and text(rec['real']) and digest(rec['sha256']), 'module_source')
    require(actual['runtime'] == env, 'runtime_difference')
    return env

def volumes(parents, sample, keeper):
    # The desk applies the original floor, role budgets and control reserve once.
    v = {}
    for key in ('home','evo'):
        r = sample['parents'][key]
        require(r['resolved'] == parents[key] and r['writable'] is True, 'parent')
        require(r['dev'] and r['device_id'] and amount(r['free']) and amount(r['writes']), 'device')
        v[key] = {n:r[n] for n in ('resolved','dev','device_id','writable','free','writes')}
        v[key].update(pending=0, extra=0)
    require(all(v['home'][n] != v['evo'][n] for n in ('dev','device_id')), 'same_volume')
    require(sample['control_dev'] == v['home']['dev'], 'control_volume')
    by_dev = {m['dev']:m for m in v.values()}
    log_dev = keeper['station_log']['dev']
    require(log_dev in by_dev, 'separate_log_volume_needs_own_budget')
    unique = {}
    for c in keeper['charges']:
        ref = c['obligation']
        require(text(ref) and (ref not in unique or unique[ref] == c), 'charge_conflict')
        unique[ref] = c
    have_log = False
    for c in unique.values():
        kind = c['kind']
        require(kind in ('promise','shared','log') and c['dev'] in by_dev, 'charge_volume')
        if kind == 'log':
            require(c['dev'] == log_dev, 'log_volume')
            have_log = True
        require(amount(c['total']) and amount(c['reflected']) and c['total'] >= c['reflected'], 'charge')
        by_dev[c['dev']]['pending' if kind == 'promise' else 'extra'] += c['total'] - c['reflected']
    require(have_log and keeper['charges_complete'] is True, 'charge_source')
    return v

def project(row, reviewed, environment, keeper, actual):
    """Trusted caller supplies authenticated independent inputs. No source acquisition.
    Missing keys, malformed inputs and all exceptions mean no handoff.
    """
    require(pin(row) == reviewed['row_pin'], 'binding')
    scope = reviewed['scope']
    require(all(row[n] == scope[n] for n in ('step','seed','purpose')) and
            text(scope['issue']) and text(scope['lease']), 'scope')
    require(keeper['scope'] == scope == actual['scope'], 'issue')
    require(digest(reviewed['owner_pin']) and digest(reviewed['request']) and
            actual['request'] == reviewed['request'], 'reviewed_request')
    require(reviewed['previous'] == row['previous'] and digest(reviewed['previous_pin']), 'parent')
    require(text(actual['origin']) and amount(actual['time_ns']) and actual['time_ns'] > 0 and
            reviewed['fresh_at_handoff'] is True, 'freshness')
    expected = runtime_reference(environment, reviewed, actual)
    require(pin(keeper) == reviewed['keeper_pin'] and text(keeper['custodian']), 'custodian')
    require(keeper['exclusive'] is True and keeper['unused'] is True and
            keeper['in_flight'] is False and keeper['womd_clear'] is True, 'slot')
    head = keeper['pc_head']
    require(text(keeper['pc_log_id']) and head == keeper['station_head'] and
            amount(head['last']) and amount(head['length']) and digest(head['prefix']), 'log_head')
    log = keeper['station_log']
    require(log == actual['station_log'] and text(log['real']) and log['real'] == reviewed['log'] and
            log['dev'] and log['inode'] and log['length'] == head['length'] and
            log['writable'] is True, 'log_metadata')
    v = volumes(reviewed['parents'], actual, keeper)
    return dict(kind='PC_PARTIAL_ONLY', step=row['step'], issue=scope['issue'],
                request=reviewed['request'], expected_runtime=expected, volumes=v,
                log=log['real'], prior_head=head, observed_ns=actual['time_ns'])
