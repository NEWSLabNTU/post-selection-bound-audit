"""Must-pass and must-fail cases of check_static.py (acceptance plan rows P1, P2).
Usage: python -B run_static_cases.py <runner> <config> <waiter> <read118 record> <new case folder>
Cases: real files (exit 0); runner with --batch-size 16 (exit 1); config with one hex digit of the order digest changed
(exit 1); config gpu = GPU0 UUID (exit 1). Each mutated copy differs from the real file in that one field only.
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
runner, config, waiter, record = (Path(x) for x in sys.argv[1:5])
out = Path(sys.argv[5])
out.mkdir()
C = '/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final'
r16 = out / 'run_seed08_batch16.sh'
r16.write_bytes(runner.read_bytes().replace(b'--batch-size 8 ', b'--batch-size 16 ', 1))
cfg = json.loads(config.read_text(encoding='utf-8'))
c_order = json.loads(json.dumps(cfg))
d = c_order['sha256'][f'{C}/order_20261008.jsonl']
c_order['sha256'][f'{C}/order_20261008.jsonl'] = ('0' if d[0] != '0' else '1') + d[1:]
(out / 'config_order.json').write_text(json.dumps(c_order, indent=1, sort_keys=True) + '\n', encoding='utf-8')
c_gpu = dict(cfg, gpu='GPU-24d17003-cd42-7adc-fa80-2da689e6f151')
(out / 'config_gpu0.json').write_text(json.dumps(c_gpu, indent=1, sort_keys=True) + '\n', encoding='utf-8')
cases = [('pass_real', runner, config, 0), ('fail_runner_batch16', r16, config, 1),
         ('fail_config_order_digest', runner, out / 'config_order.json', 1), ('fail_config_gpu0', runner, out / 'config_gpu0.json', 1)]
good = 0
for name, rn, cf, want in cases:
    r = subprocess.run([sys.executable, '-B', str(HERE / 'check_static.py'), str(rn), str(cf), str(waiter), str(record)],
                       capture_output=True, text=True)
    (out / f'{name}.txt').write_text(r.stdout + r.stderr, encoding='utf-8')
    fails = [x for x in r.stdout.splitlines() if x.startswith('FAIL')]
    ok = r.returncode == want
    good += ok
    print(f'{name}: exit {r.returncode} expected {want} -> {"AS EXPECTED" if ok else "NOT AS EXPECTED"}; failing checks {len(fails)}')
    for x in fails:
        print('   ', x[:260])
print(f'{good}/{len(cases)} AS EXPECTED')
print('RESULT', 'PASS' if good == len(cases) else 'FAIL')
