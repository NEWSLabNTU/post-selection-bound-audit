"""CL436 supplement 11: what is expected, written before any run. Constants only.

T1  The 24 items are the class `Rehearsal` of the stored dev29 evidence (23 checks of rehearse_real plus its exit code).
    Their names, the data description, the counts of part A and the categories of part B are read from the stored files;
    all must be equal, except the measured float difference of part A, which the rehearsal itself bounds at 0.05 m.
    The added requirement (S1 complete for each seed and the joint) is NOT EVALUABLE by these 24 items: rehearse_real
    runs no stage and no joint. The checker prints that line. It is never printed as passed.
T2  Scenes no fewer than in the real ledgers; scene by scene L, occupied slots and actions no fewer; four return codes 0;
    three seeds pass the usability gate; four S1 files complete, no failure file, donor digests equal; manifests right.
T3  The two cases below.
"""
S06, S07, S08 = 20261006, 20261007, 20261008

T1_SCENES_ARG = '30'                     # as harness.py:565
T1_S1_LINE = 'NOT EVALUATED: S1 status per seed and joint (rehearse_real runs no stage, no seed process and no joint)'

SMOKE_SCENES = 120
AS_LIMIT = 48 * (1 << 30)                # address-space cap of each measured process; reaching it fails the run
CAPACITY = {'mem_available': AS_LIMIT + 16 * (1 << 30),      # before the formal-scale run
            'evo_free': 70 * 10 ** 9 + 8 * 10 ** 9,
            'home_free': 200 * 10 ** 9}
SEED_EVENTS = ['%s.%s' % (h, op) for h in ('item12', 'projection_sign', 'arms', 'noise') for op in ('prepare', 'run')]
JOINT_EVENTS = ['projection_sign_joint.run']

_OK = {str(s): {'core': True, 'category': None} for s in (S06, S07, S08)}
_GONE = {str(s): {'core': False, 'category': 'unexpected_ModuleNotFoundError'} for s in (S06, S07, S08)}
_QUIET = dict(category=None, stage_configured=True, packaged_hook=True, protected=0, other=0, provider_calls=0)
T3_CASES = {
    'normal': dict(
        drop_frozen=False, rc=0, passed=True,
        phases={'launch': dict(_QUIET, **{'pass': True, 'rc': 0, 'seeds': _OK, 'joint_category': None}),
                'seed': dict(_QUIET, **{'pass': True, 'rc': 0, 'seeds': _OK, 'joint_category': None})}),
    # Without <package>/frozen in PYTHONPATH the launch child must report the failure category. The seed child still
    # passes, because seed_main.bound_modules puts cfg['frozen_dir'] in front of sys.path. The check as a whole fails.
    'frozen_not_on_path': dict(
        drop_frozen=True, rc=1, passed=False,
        phases={'launch': dict(_QUIET, **{'pass': False, 'rc': 1, 'seeds': _GONE,
                                          'joint_category': 'unexpected_ModuleNotFoundError'}),
                'seed': dict(_QUIET, **{'pass': True, 'rc': 0, 'seeds': _OK, 'joint_category': None})}),
}
