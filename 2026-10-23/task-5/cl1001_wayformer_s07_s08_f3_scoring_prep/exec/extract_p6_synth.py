"""Extract the P6 synthetic lock JSON and lock.out from the read-only status read (ssh_log stdout) into
records/delta_wf_lock_synth_01, verify the JSON digest against the sha256sum line printed on 241, and run the four
P6 checks on the saved bytes. New files only (open 'x').
usage: python -B extract_p6_synth.py LAUNCH_N STATUS_N"""
import hashlib
import json
import re
import sys
from pathlib import Path

TASK = Path(__file__).resolve().parents[1]
SSH = TASK.parent / 'cl131_post_seed2_tools/phase_b/ssh_log'
launch_n, status_n = sys.argv[1], sys.argv[2]
launch = (SSH / f'{launch_n}_10.4.42.241/stdout.txt').read_bytes().decode('utf-8')
status = (SSH / f'{status_n}_10.4.42.241/stdout.txt').read_bytes().decode('utf-8')
out = TASK / 'records/delta_wf_lock_synth_01'
out.mkdir()

m = re.search(r'== DELTA_WF_SYNTHETIC\.json\n(.*?\n)\n([0-9a-f]{64})  /home/thsxw/cl1001_delta_wf_lock_01/synthetic_01/DELTA_WF_SYNTHETIC\.json\n', status, re.S)
body, printed = m.group(1).encode('utf-8'), m.group(2)
got = hashlib.sha256(body).hexdigest()
lock_out = re.search(r'== lock\.out\n(DELTA_WF_WRITTEN [^\n]*\n)', status).group(1)


def new(name, data):
    with (out / name).open('xb') as f:
        f.write(data)
    print('WROTE', name, hashlib.sha256(data).hexdigest())


new('DELTA_WF_SYNTHETIC.json', body)
new('lock.out', lock_out.encode('utf-8'))
new(f'stdout_{launch_n}.txt', launch.encode('utf-8'))
new(f'stdout_{status_n}.txt', status.encode('utf-8'))

d = json.loads(body)
checks = []
checks.append(('json_digest_equals_241', got == printed and lock_out.split()[-1] == printed, got))
refuse = ('REFUSE_CASE rc=1' in launch and 'STOP: 20261008: receipt digest differs' in launch
          and 'REFUSE_CASE no output file' in launch and 'REFUSE_CASE OUTPUT EXISTS' not in launch)
checks.append(('refused_case_stop_no_output', refuse, None))
paths = all(s['mean_mm_repr'] == s['second_path_mean_mm_repr'] for s in d['seeds'].values())
mean = sum(d['seeds'][k]['mean_mm'] for k in ('20261006', '20261007', '20261008')) / 3.0
arith = mean == d['mean_of_three_mm'] and 0.01 * mean == d['delta_wf_mm'] and f'{0.01 * mean:.3f}' == d['delta_wf_mm_display']
checks.append(('two_paths_agree_and_arithmetic', paths and arith and all(s['n_windows'] == 2915 and s['n_na_windows'] == 0 for s in d['seeds'].values()), d['delta_wf_mm_display']))
step1 = ('0f2ec47ce3b2768c03f7ff23df55b637e3ab1c0b1929e815c4cacb0472184e4e  /home/thsxw/cl1001_delta_wf_lock_01/exec/delta_wf_lock.py' in status
         and '/home/thsxw/cl1001_delta_wf_lock_01/exec/delta_wf_lock.py: OK' in launch
         and d['inputs']['code']['sha256'] == '0f2ec47ce3b2768c03f7ff23df55b637e3ab1c0b1929e815c4cacb0472184e4e')
df_line = launch.split('\n')[2]
checks.append(('step1_df_and_script_digest', step1 and df_line.isdigit(), df_line))
for name, ok, info in checks:
    print('CHECK', name, 'PASS' if ok else 'FAIL', info if info is not None else '')
print('RESULT p6_synthetic', 'PASS' if all(c[1] for c in checks) else 'FAIL')
