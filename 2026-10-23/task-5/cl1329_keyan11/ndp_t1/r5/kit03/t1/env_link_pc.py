"""NDPNet PC pre-read check. No data path, issuer, reservation or signature.

The custodian supplies the *independently checked* source map and current
reader record. The official review must bind the completed inventory hash.
The PC source map cannot substitute for this inventory. No config identity
is embedded in the inventory, so the dependency graph is acyclic.
"""
from hashlib import sha256
import json
import re

SOURCE = '72a19d104199d4acf80bda8c727ce51a40a96c73906b92a615231c8d15c144ef'
FIXED = '8750f7071b1dbddc299d616dc475901a30ff98cfe430d8df93f3596652b6a76b'
READER = 'bda06337ac494eb15a91ac16c0151ddd5f5974cc058bdc8e159d6d2bc6ef1dd2'
SEEDS = ('20261006', '20261007', '20261008')


def require(value, field):
    if not value:
        raise ValueError(field)


def digest(b):
    return sha256(b).hexdigest()


def pack(obj):
    return (json.dumps(obj, sort_keys=True, ensure_ascii=False,
                       allow_nan=False, separators=(',', ':')) + '\n').encode()


def token(s):
    require(type(s) is str and re.fullmatch('[0-9a-f]{64}', s), 'digest')
    return s


def fields(source):
    require(type(source) is bytes and digest(source) == SOURCE, 'PC sources')
    data = json.loads(source)
    require(data['signoff'] is None and data['runtime_verified'] is False and
            data['authorization'] is False, 'source role')
    require(tuple(data['per_seed']) == SEEDS, 'source set')
    require(len(data['primary']) == 8 and len(data['supplement']) == 33, 'columns')
    return data


def prepare(source, reader_bytes, reader_record):
    """Assemble the evidence to review. Inputs contain administrative fields only."""
    data = fields(source)
    require(digest(reader_bytes) == READER and len(json.loads(reader_bytes)) == 65, 'reader')
    names = {'host', 'versions', 'precision', 'layout', 'record_sha256', 'record_lines'}
    require(set(reader_record) == names and reader_record['host'] == '241', 'reader site')
    token(reader_record['record_sha256'])
    for name in names:
        v = reader_record[name]
        require(type(v) is str and v.strip().lower() not in
                ('', 'unknown', 'pending', 'unproven'), name)
    return pack(dict(model='NDPNet', source_map_sha256=SOURCE, fixed_output=FIXED,
                     reader_manifest=READER, reader_record=reader_record,
                     columns={k:data[k] for k in ('primary','supplement')},
                     per_seed=data['per_seed'], contrasts=data['contrasts'],
                     profile_12b=data['profile_12b'], training_origin='118',
                     evaluation_origin='243', fixed_only=True, noise=False))


def compare(cfg, evidence, inventory_bytes, reviewed):
    """Compare the preselected branch only. Authenticating the evidence is external.

    reviewed is the verified in-memory handoff, with source_map_bytes,
    reader_manifest_bytes, reader_record, environment and three digest inputs.
    This function neither returns nor sets a scientific acceptance flag.
    """
    need_keys = ('fixed_decision_sha256','numeric_inventory_sha256','inventory_review_sha256')
    require(cfg['model'] == 'NDPNet' and cfg['scope'] == 'T1', 'scope')
    require(cfg['fixed_output'] == evidence['fixed_output'] == FIXED, 'branch')
    require(digest(evidence['fixed_output_bytes']) == FIXED, 'source')
    require(reviewed['source_map_sha256'] == SOURCE, 'source map')
    expected = prepare(reviewed['source_map_bytes'], reviewed['reader_manifest_bytes'],
                       reviewed['reader_record'])
    require(expected == inventory_bytes and digest(expected) == cfg['numeric_inventory_sha256'],
            'inventory binding')
    require(cfg['code'] == evidence['reader'] == json.loads(reviewed['reader_manifest_bytes']), 'reader mismatch')
    for k in need_keys:
        require(token(cfg[k]) == reviewed[k] == evidence['fixed_review'][k], k)
    for k in ('same_seed_ledger_window_only', 'noise', 'cross_environment_pair'):
        require(evidence['fixed_review'][k] is (k == 'same_seed_ledger_window_only'), k)
    require(evidence['fixed_review']['source_scope'] == FIXED, 'source scope')
    require(pack(evidence['environment']) == pack(reviewed['environment']), 'reviewed environment')
    require(set(evidence['environment']) == set(cfg['ledgers']) == set(SEEDS), 'seeds')
    source = json.loads(expected)
    for h in json.loads(evidence['fixed_output_bytes'])['history']:
        s = h['seed']
        ref = source['per_seed'][s]
        env = evidence['environment'][s]
        require(cfg['ledgers'][s] == h['ledger'], 'ledger')
        require(all(env[k] == v and type(env[k]) is type(v) for k,v in ref['fixed'].items()), 'history')
        require(env['gpu'] == ref['producer']['gpu'] and env['host'] == ref['producer']['producer']
                and env['layout'] == ref['layout'], 'placement')
        require(env['build'] == env['precision'] == 'unknown' and
                env['producer_record_verified'] is env['paired_environment_resolved'] is False,
                'unknown producer')
    return digest(inventory_bytes)
