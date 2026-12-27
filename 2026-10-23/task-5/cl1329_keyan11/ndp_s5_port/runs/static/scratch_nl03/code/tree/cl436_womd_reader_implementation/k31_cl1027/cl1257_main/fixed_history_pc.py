"""Offline review proposal. No authority, I/O, data access or launcher.
A future signed T1 adapter would call this predicate only from its preselected
fixed-output branch, after the common checks. Never fall back here on failure.
"""
import hashlib
import json
import re

EXPECTED = '8750f7071b1dbddc299d616dc475901a30ff98cfe430d8df93f3596652b6a76b'
SEEDS = ('20261006', '20261007', '20261008')


def need(ok):
    if not ok:
        raise ValueError('fixed output review incomplete')


def history_only(raw, ledgers, support, environment):
    """Check source identities only. This can never attest a producer environment."""
    need(type(raw) is bytes and hashlib.sha256(raw).hexdigest() == EXPECTED)
    r = json.loads(raw)
    need(r['model'] == 'NDPNet' and r['authorization'] is r['T1'] is r['V'] is False)
    need(tuple(row['seed'] for row in r['history']) == SEEDS)
    need(set(environment) == set(ledgers) == set(SEEDS))
    need(all(support[k] == v for k,v in r['matched_support'].items()))
    for row in r['history']:
        seed = row['seed']
        ref = row['ledger']
        item = environment[seed]
        need(ledgers[seed] == ref and item['checkpoint'] == ref['checkpoint']
             and item['payload'] == ref['payload'])
        for name in ('original_sha256', 'generation_receipt_sha256', 'adapter_sha256'):
            need(item[name] == row[name])
        need(item['producer_record_verified'] is False and item['paired_environment_resolved'] is False)
        need(item['build'] == row['producer_build'] == 'unknown')
        need(item['precision'] == row['effective_precision'] == 'unknown')


def review(runtime, config, evidence, pin):
    """Proposed external evidence contract, never a replacement for the T1 release.
    The authenticating runtime must verify the underlying decision and the per-number
    inventory against this exact pin. Digest strings alone have no effect.
    """
    need(config['scope'] == runtime.scope == evidence['scope'] == 'T1')
    need(config['model'] == 'NDPNet' and evidence['method'] == 'S5')
    need(evidence['source_kind'] == 'signed_main' and evidence['environment_signoff'] is True)
    need(evidence['admission_certified'] is True and evidence['k6_receipt'] == config['positive_control'])
    need(config['fixed_output'] == evidence['fixed_output'] == EXPECTED)
    need(config['review_only'] is False and evidence['ledger_refs'] == config['ledgers'])
    history_only(evidence['fixed_output_bytes'], config['ledgers'], config, evidence['environment'])
    # Keep the original remaining metadata checks. Any additional gap goes to review.
    for item in evidence['environment'].values():
        for key in ('host','gpu','framework','layout','record_lines'):
            value = item[key]
            need(isinstance(value, str) and value.strip().lower() not in ('','unknown','pending','unproven'))
    # Separate the historical producer from the current reader on every numeric contrast.
    review = evidence['fixed_review']
    need(review['config'] == pin and review['source_scope'] == EXPECTED)
    need(review['same_seed_ledger_window_only'] is True and review['noise'] is False)
    need(review['cross_environment_pair'] is False)
    for key in ('fixed_decision_sha256','numeric_inventory_sha256','inventory_review_sha256'):
        need(review[key] == config[key] and re.fullmatch('[0-9a-f]{64}', review[key]))
    need(runtime.verified_evidence(pin,config,stage='fixed_output_and_CL1278') is True)
