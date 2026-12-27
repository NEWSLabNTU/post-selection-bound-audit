"""Build a passing read_mig_b1 sample from the local synthetic run and run check_mig_run on it (pass case + selftest).
usage: python -B test_check_mig_run_r2.py REHEARSAL_LOCAL_DIR
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
src = Path(sys.argv[1])
summ = json.loads((src / 'L1_full' / 'SUMMARY_MIG.json').read_text(encoding='utf-8'))
summ.update(plan_sha256='2a1a1ed855543d9eee964b46b5eaca536570017c2c3238a0d95ebadfe4fe74b7', gpu_s=612.3,
            model={'checkpoint_sha256': 'd9e2072724b38cfa60d8e09f66b83d848a566330365f6f08d28764d5880338bb', 'checkpoint_epoch': 40})
flags = {'matmul_precision': 'highest', 'deterministic_algorithms': False}
warm = {'kind': 'all_warm', 'warm': [{'index': i, 'device_name': 'NVIDIA A100-PCIE-40GB', 'total_memory': 42406903808, 'device_count': 1, 'cuda_visible_devices': 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8', 'flags': dict(flags)} for i in range(16)]}
cmp_lines = [x for x in (src / 'cmp_equal.json').read_text(encoding='utf-8').splitlines()]
pairs = json.loads('\n'.join(cmp_lines))['pairs']
doc = ['== launch_b1', 'sup.rc: 0', 'CHAIN_DONE.json: {"started": true, "sup_rc": 0, "compare_rc": "0", "gpu0_released": true}',
       json.dumps(warm), '== compare'] + ['CMP ' + json.dumps(p) for p in pairs] + ['== SUMMARY_MIG.json', json.dumps(summ)]
out = src / 'sample_read_mig_b1.txt'
out.write_text('\n'.join(doc) + '\n', encoding='utf-8')
rcs = []
for args in ([str(out)], ['--selftest', str(out)]):
    r = subprocess.run([sys.executable, '-B', str(HERE / 'check_mig_run_r2.py')] + args, capture_output=True, text=True)
    print(r.stdout + r.stderr)
    rcs.append(r.returncode)
print('CHECKER_TEST', 'PASS' if rcs == [0, 0] else 'FAIL', rcs)
sys.exit(0 if rcs == [0, 0] else 1)
