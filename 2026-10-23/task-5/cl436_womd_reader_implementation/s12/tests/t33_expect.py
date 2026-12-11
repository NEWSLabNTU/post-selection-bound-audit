"""CL436 supplement 12 on dev33, derived from s10/tests/t_expect.py. CL436 supplement 10C item 3: what is run, and what is expected, written before any run. Constants only.

A run without an injected fault: supplement 10B item 1 applies in full (the four S1 files written with status complete,
no *_FAILURE.json anywhere). An injected run: exactly what INJECTIONS says, and nothing else differs from dev29.
"""
S06, S07, S08 = 20261006, 20261007, 20261008

COHORTS = {                                              # generation parameters as the stored dev29 harness used them
    't4': dict(n=160, options={'cv_missing': (20, 21)}),
    'base160': dict(n=160, options={'cv_missing': (20, 21)}),
    'two110': dict(n=110, seed_bias={S07: 4.0}),
    'one110': dict(n=110, seed_bias={S06: 4.0, S07: 4.0}),
    'zero110': dict(n=110, seed_bias={S06: 4.0, S07: 4.0, S08: 4.0}),
    'large600': dict(large=True),
}
PASSERS = {'t4': [S06, S07, S08], 'base160': [S06, S07, S08], 'two110': [S06, S08], 'one110': [S08], 'zero110': [],
           'large600': [S06, S07, S08]}
EMPTY_POOL_REQUIRED = ('large600',)

FOUR = ('arms', 'item12', 'noise', 'projection_sign')
THREE = ('arms', 'item12', 'noise')
PLANS = {
    't4a': [dict(run='dev29_a', cohort='t4', code='dev29', stages=THREE),
            dict(run='dev29_b', cohort='t4', code='dev29', stages=THREE)],
    't4b': [dict(run='dev33_4', cohort='t4', code='dev33', stages=FOUR),
            dict(run='dev33_3', cohort='t4', code='dev33', stages=THREE)],
    't3': [dict(run='base160', cohort='base160', code='dev33', stages=FOUR, counted=True, release=True),
           dict(run='two110', cohort='two110', code='dev33', stages=FOUR, counted=True),
           dict(run='one110', cohort='one110', code='dev33', stages=FOUR, counted=True),
           dict(run='zero110', cohort='zero110', code='dev33', stages=FOUR, counted=True),
           dict(run='large600', cohort='large600', code='dev33', stages=FOUR, counted=True)],
}
CLEAN_RUNS = {'dev33_4': 't4', 'base160': 'base160', 'two110': 'two110', 'one110': 'one110', 'zero110': 'zero110',
              'large600': 'large600'}

# donor kinds of a failed seed record:
#   none         no digest, no count: item12_sha256, hook_sha256 and draws null, equal false
#   item12_only  item12_sha256 = the reference digest; hook_sha256 and draws null; equal false
#   mutated      item12_sha256 = the reference digest; hook_sha256 = the digest of the mutated sequence; equal false;
#                draws = the reference count
INJECTIONS = {
    'raise_mid': dict(
        at=[S07],
        failed_main={S07: ('compute', 'unexpected_RuntimeError', 'item12_only')},
        failure_files={},
        joint='main', joint_failed={S07: 'unexpected_RuntimeError'}),
    'donor_mutate': dict(
        at=[S07],
        failed_main={S07: ('compute', 'donor_sequence_mismatch', 'mutated')},
        failure_files={},
        joint='main', joint_failed={S07: 'donor_sequence_mismatch'}),
    'prepare_error': dict(
        at=[S06, S07, S08],
        failed_main={s: ('prepare', 'unexpected_RuntimeError', 'none') for s in (S06, S07, S08)},
        failure_files={},
        joint='main', joint_failed={s: 'unexpected_RuntimeError' for s in (S06, S07, S08)}),
    'write_error': dict(
        at=[S07],
        failed_main={},
        failure_files={'seed/20261007/PROJECTION_SIGN_FAILURE.json':
                       {'analysis': 'projection_sign_S1', 'seed': S07, 'status': 'failed',
                        'failure': {'stage': 'write', 'category': 'unexpected_RuntimeError'}}},
        joint='main', joint_failed={S07: 'unexpected_RuntimeError'}),     # supplement 12 item 4 (D1)
    'joint_error': dict(
        at=['joint'],
        failed_main={},
        failure_files={'joint/PROJECTION_SIGN_FAILURE.json':
                       {'analysis': 'projection_sign_S1', 'status': 'failed',
                        'failure': {'stage': 'reading', 'category': 'unexpected_RuntimeError'}}},
        joint=None, joint_failed={}),
}
ITEM12_INJECT = ('donor_record_init', 'donor_record_copy', 'donor_record_digest')      # supplement 12 item 3 (A1)
for _name in ITEM12_INJECT:
    INJECTIONS[_name] = dict(
        at=[S07],
        failed_main={S07: ('compute', 'donor_sequence_absent', 'none')},
        failure_files={},
        joint='main', joint_failed={S07: 'donor_sequence_absent'})
ITEM12_EVENTS = {                                        # host-scope counts of the fault; the third copy fails, none follows
    'donor_record_init': {'injected:donor_record_init': 1},
    'donor_record_copy': {'attempt:donor_record_copy': 3, 'injected:donor_record_copy': 1},
    'donor_record_digest': {'injected:donor_record_digest': 1},
}
ITEM12_PRODUCTS = ('SEED_AGGREGATES.json', 'PROFILE_AGGREGATES.csv', 'RATIO_COMPONENTS.csv')
STORED32 = {'dev33_4': 'dev32_4', 'base160': 'base160', 'two110': 'two110', 'one110': 'one110', 'zero110': 'zero110',
            'large600': 'large600'}                      # dev33 run: the stored dev32 run of the same cohort
PLANS['inject'] = [dict(run='inject_' + name, cohort='t4', code='dev33', stages=FOUR, counted=True, inject=name)
                   for name in INJECTIONS]

# full stand-in harness, --standin-only, against the stored dev29 evidence (harness_29)
HARNESS_NOT_RUN = ['s03_rehearsal (training shards, real provider)',
                   'real_receipts (real CL250 / CL308 / population files, proposed wave 2)']
HARNESS_SKIPPED_CLASS = 'Rehearsal'
HARNESS_SKIPPED_NAMES = r'(real_|s05_real_|s06_layout_|s06_proposed|s06_ledger08).*'
HARNESS_ADDED_NAMES = ['release_missing_projection_stage_refused', 'release_projection_evidence_refused',
                       'release_projection_identity_refused']
