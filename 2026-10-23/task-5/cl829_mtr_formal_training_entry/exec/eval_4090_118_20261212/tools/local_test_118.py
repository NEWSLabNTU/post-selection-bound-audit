"""Run the 118 plan with the synthetic stand-in on the PC, compare without a1 references, and test check_118_run.py on a
read_118_c1-shaped sample (pass case + selftest).  usage: python -B local_test_118.py OUT_DIR"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
E = HERE.parent
TREE = E.parent / 'label_free_throughput_20261206' / 'nuplan' / 'rehearsal_4' / 'tree'
OUT = Path(sys.argv[1]).resolve()
OUT.mkdir(parents=True, exist_ok=False)
PLAN = E / 'PLAN_118_C1.json'
SHA = 'f731e609c56db8145027d4bcda6cb657557748d9f3cf6b7d218e9b124cc3b947'
r = subprocess.run([sys.executable, '-B', str(HERE / 'mig_cert_118.py'), 'supervise', '--plan', str(PLAN), '--plan-sha256', SHA,
                    '--input', str(TREE / 'input' / 'INPUT.json'), '--input-sha256', '4a9446508a69fe5510b9c7dbcdf54873028ea064bd806f4cb1eeeb4329d8229e',
                    '--out', str(OUT / 'run'), '--mode', 'synthetic', '--seed', '20261006', '--r4-dir', str(TREE / 'label_free_entry' / 'throughput')],
                   capture_output=True, text=True, timeout=900)
print('supervise rc', r.returncode, r.stderr[-300:])
c = subprocess.run([sys.executable, '-B', str(HERE / 'compare_mig_r3.py'), str(OUT / 'run'), '-', '-', '-', '-', str(OUT / 'COMPARE.json')],
                   capture_output=True, text=True, timeout=600)
pairs = [json.loads(x[4:]) for x in c.stdout.splitlines() if x.startswith('CMP ')]
print('compare rc', c.returncode, [(p['rows_under_test'], p['against'], p['actions'], p['bitwise_equal_actions']) for p in pairs])
s = json.loads((OUT / 'run' / 'SUMMARY_MIG.json').read_text(encoding='utf-8'))
s.update(gpu_s=900.0, model={'checkpoint_sha256': 'd9e2072724b38cfa60d8e09f66b83d848a566330365f6f08d28764d5880338bb', 'checkpoint_epoch': 40})
warm = {'kind': 'all_warm', 'warm': [{'index': i, 'device_name': 'NVIDIA GeForce RTX 4090', 'device_count': 1, 'cuda_visible_devices': 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8',
                                      'flags': {'matmul_precision': 'highest', 'deterministic_algorithms': False}} for i in range(16)]}
doc = ['sup.rc: 0', 'CHAIN_DONE.json: {"started": true, "sup_rc": 0, "compare_rc": "0", "gpu1_released": true}', json.dumps(warm), '== compare']
doc += ['CMP ' + json.dumps(p) for p in pairs] + ['== SUMMARY_MIG.json', json.dumps(s)]
(OUT / 'sample.txt').write_text('\n'.join(doc) + '\n', encoding='utf-8')
rcs = [r.returncode, c.returncode]
for a in ([], ['--selftest']):
    k = subprocess.run([sys.executable, '-B', str(HERE / 'check_118_run.py')] + a + [str(OUT / 'sample.txt')], capture_output=True, text=True)
    print('\n'.join(x for x in k.stdout.splitlines() if not x.startswith(('CMP', 'STAGE'))), k.stderr[-300:])
    rcs.append(k.returncode)
print('LOCAL_118', 'PASS' if rcs == [0, 0, 0, 0] else 'FAIL', rcs)
sys.exit(0 if rcs == [0, 0, 0, 0] else 1)
