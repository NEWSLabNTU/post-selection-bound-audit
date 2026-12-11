"""CL800 tool (not a check): writes the real driver config from the supplement-07 rehearsal config (C21) with only the
changes listed in dispatch r2 section 3 step 2 item 2.  stage0_expected_sha256 is computed from the signed stage-0
output (C19).  Refuses to overwrite.
usage: python -I -B make_driver_real.py T5_ROOT OUT_JSON"""
import hashlib
import json
import os
import sys

T5, out = sys.argv[1:3]
if os.path.exists(out):
    sys.exit('refusing to overwrite %s' % out)
cfg = json.load(open(os.path.join(T5, 'cl739_v1_3_and_stage0_dispatch', 'remote', 'driver_rehearsal_r3.json'),
                     encoding='utf-8'))
s0 = hashlib.sha256(open(os.path.join(T5, 'cl739_v1_3_and_stage0_dispatch', 'stage0_real_output', 'stage0.json'),
                         'rb').read()).hexdigest()
P = '/home/thsxw/cl131/planted_signal_cl739'
RV = P + '/real_v13'
INP = RV + '/code/inputs'
cfg['mode'] = 'real'
del cfg['budgets']
del cfg['rehearsal']
cfg['root'] = RV + '/run'
cfg['code_dir'] = RV + '/code'
cfg['matched'] = INP + '/development_v2_matched_recordings.csv'
cfg['stat_inference'] = INP + '/stat_inference.py'
cfg['feasibility_record'] = INP + '/FEASIBILITY_RECORD_MACHINE.md'
cfg['cost_levels_file'] = INP + '/cost/cost_levels_cl709_run1.txt'
cfg['cost_sets_file'] = INP + '/cost/cost_sets_cl730_run1.txt'
cfg['labels'] = '/home/thsxw/cl131/cl183_seed1/table_real'
cfg['unlock'] = RV + '/UNLOCK_CL739_PLANTED_v1.json'
cfg['addendum05'] = INP + '/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md'
cfg['freeze_record'] = RV + '/FREEZE_RECORD_v1_3_r3.md'
cfg['identity_reference'] = '/home/thsxw/cl131/policy_real_cl231/runs/own'
cfg['identity_reference_reports'] = {'P7': '/home/thsxw/cl131/policy_real_cl231/runs/own/report_P7.json',
                                     'P8': '/home/thsxw/cl131/policy_real_cl231/runs/own/report_P8.json'}
cfg['stage0_expected_sha256'] = s0
with open(out, 'w', encoding='utf-8', newline='\n') as f:
    json.dump(cfg, f, indent=1, ensure_ascii=False)
    f.write('\n')
print('wrote %s sha256 %s' % (out, hashlib.sha256(open(out, 'rb').read()).hexdigest()))
