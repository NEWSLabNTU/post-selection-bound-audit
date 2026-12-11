"""make_sums.py: writes SHA256SUMS_CL254.txt (deliverables and fetched aggregates; the report itself is not listed)."""
import hashlib
import os

H = os.path.dirname(os.path.abspath(__file__))
FILES = ['CODE_FREEZE_CL254.md', 'STOP_REPORT_CL254_01.md', 'STOP_REPORT_CL254_02.md',
         'code/cl254_core.py', 'code/cl254_train.py', 'code/cl254_dev.py', 'code/cl254_pack.py', 'code/tests/test_cl254.py',
         'code/cl240_core.py', 'code/cl243_core.py', 'code/cl244_core.py', 'code/cl244_run.py', 'code/cl247_core.py',
         'build_deploy_train.py', 'build_deploy_dev.py', 'deploy_cl254_train_v1.tar', 'deploy_cl254_train_v2.tar', 'deploy_cl254_train_v2.sha256',
         'deploy_cl254_dev_v2.tar', 'deploy_cl254_dev_v2.sha256', 'make_report.py', 'report_template.md', 'make_sums.py', 'strip_small_cells.py', 'redact_ssh_log_0447.py',
         '../cl131_post_seed2_tools/phase_b/ssh_log/0447_10.4.42.241/stdout.txt', '../cl131_post_seed2_tools/phase_b/ssh_log/0447_10.4.42.241/meta.json',
         'results/report_extra.json', 'results/train/INVENTORY.json', 'results/train/SUMMARY_TRAIN.json', 'results/train/TR_TABLES.json',
         'results/train/REVERSE.json', 'results/dev/SUMMARY_DEV.json', 'results/dev/RUN_CHECKS.json', 'results/dev/DEV_TABLE.json',
         'results/pack/PATHCHECK.json', 'results/pack/pack200.h5', 'results/dry/TR_TABLES_dry.json', 'results/dry/DEV_TABLE_dry.json',
         'results/dry/RUN_CHECKS_dry.json', 'results/dry/SUMMARY_DEV_dry.json',
         '../cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md']
lines = []
for f in FILES:
    p = os.path.join(H, *f.split('/'))
    lines.append('%s  %s' % (hashlib.sha256(open(p, 'rb').read()).hexdigest(), f))
open(os.path.join(H, 'SHA256SUMS_CL254.txt'), 'w', newline='\n', encoding='utf-8').write('\n'.join(lines) + '\n')
print('\n'.join(lines))
