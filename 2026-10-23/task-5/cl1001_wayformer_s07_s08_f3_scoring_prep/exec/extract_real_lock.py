"""Extract the real Delta_WF lock JSON, lock.out and lock.rc from the read-only read (ssh_log stdout of
read_real_241.sh) into records/delta_wf_lock_real_01, verify the JSON digest against the sha256sum line printed on
241 and the DELTA_WF_WRITTEN line, and check inputs and arithmetic on the saved bytes. New files only (open 'x').
usage: python -B extract_real_lock.py LAUNCH_N READ_N"""
import hashlib
import json
import re
import sys
from pathlib import Path

TASK = Path(__file__).resolve().parents[1]
SSH = TASK.parent / 'cl131_post_seed2_tools/phase_b/ssh_log'
RUN = '/home/thsxw/cl1001_delta_wf_lock_01/real_01'
CONFIG_SHA = 'bdb955028810c61f8570f3569dacc2ad373dd19650587a2bdca934bd4d2bed12'
CODE_SHA = '0f2ec47ce3b2768c03f7ff23df55b637e3ab1c0b1929e815c4cacb0472184e4e'
AGG_SHA = '2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5'
SEEDS = {
    '20261006': ('0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95',
                 '309dacb555fa5d74afb9ff09e86c362918c0d7b4ca81cf13f068d23f7c5ff4e2'),
    '20261007': ('e1ff1f4510f132a03680f6be09d0fa871a5b8409fe65965e43e478497bf14a59',
                 'f62f6ff59cef807e14943bc51287167e5019fdb047279e931be4e6fec0eb7b01'),
    '20261008': ('23f2999d931aea3be7bf47bd66779e51d908a7cc11ec2df4e437e9023b04a798',
                 'f18243b17c397b533c89ce79c17881eedf13837c5d3eae98a2f3c17d5f19aafc'),
}
launch_n, read_n = sys.argv[1], sys.argv[2]
launch = (SSH / f'{launch_n}_10.4.42.241/stdout.txt').read_bytes().decode('utf-8')
read = (SSH / f'{read_n}_10.4.42.241/stdout.txt').read_bytes().decode('utf-8')

rc = re.search(r'== lock\.rc\n([^\n]*)\n', read).group(1)
lock_out = re.search(r'== lock\.out\n(.*?)(?=== DELTA_WF\.json\n|NO_JSON\n)', read, re.S).group(1)
print('LOCK_RC', rc)
print('LOCK_OUT_BEGIN')
print(lock_out, end='')
print('LOCK_OUT_END')
m = re.search(r'== DELTA_WF\.json\n(.*?\n)\n([0-9a-f]{64})  ' + re.escape(RUN) + r'/DELTA_WF\.json\n', read, re.S)
if rc == 'NO_RC':
    print('RESULT real_lock NOT_FINISHED (no lock.rc yet); nothing written')
    sys.exit(3)
if rc != '0' or m is None:
    print('RESULT real_lock STOP (no rc 0 or no JSON); nothing written, report the lines above')
    sys.exit(1)
body, printed = m.group(1).encode('utf-8'), m.group(2)
got = hashlib.sha256(body).hexdigest()

out = TASK / 'records/delta_wf_lock_real_01'
out.mkdir()


def new(name, data):
    with (out / name).open('xb') as f:
        f.write(data)
    print('WROTE', name, hashlib.sha256(data).hexdigest())


new('DELTA_WF.json', body)
new('lock.out', lock_out.encode('utf-8'))
new('lock.rc', (rc + '\n').encode('utf-8'))
new(f'stdout_{launch_n}.txt', launch.encode('utf-8'))
new(f'stdout_{read_n}.txt', read.encode('utf-8'))

d = json.loads(body)
written = [ln for ln in lock_out.splitlines() if ln.startswith('DELTA_WF_WRITTEN ')]
checks = []
checks.append(('rc_zero', rc == '0', rc))
checks.append(('json_digest_equals_241_and_written_line',
               got == printed and len(written) == 1 and written[0].split()[-1] == got
               and written[0].split()[1] == RUN + '/DELTA_WF.json', got))
inp = d['inputs']
checks.append(('inputs_config_code_aggregator',
               inp['config']['sha256'] == CONFIG_SHA and inp['code']['sha256'] == CODE_SHA
               and inp['aggregator']['sha256'] == AGG_SHA, None))
seeds_ok = sorted(d['seeds']) == sorted(SEEDS) and all(
    d['seeds'][k]['formal_sha256'] == f and d['seeds'][k]['receipt']['sha256'] == r for k, (f, r) in SEEDS.items())
checks.append(('seed_formal_and_receipt_digests', seeds_ok, None))
paths = all(s['mean_mm_repr'] == s['second_path_mean_mm_repr'] for s in d['seeds'].values())
mean = sum(d['seeds'][k]['mean_mm'] for k in SEEDS) / 3.0
arith = (mean == d['mean_of_three_mm'] and 0.01 * mean == d['delta_wf_mm']
         and f'{0.01 * mean:.3f}' == d['delta_wf_mm_display'])
checks.append(('two_paths_agree_and_arithmetic', paths and arith, d['delta_wf_mm_display']))
counts = {k: (s['n_windows'], s['n_na_windows'], s['n_records'], s['n_days'], s['n_recordings'])
          for k, s in d['seeds'].items()}
checks.append(('n_windows_2915', all(c[0] == 2915 for c in counts.values()), counts))
for name, ok, info in checks:
    print('CHECK', name, 'PASS' if ok else 'FAIL', info if info is not None else '')
for k in SEEDS:
    print('SEED', k, 'mean_mm', d['seeds'][k]['mean_mm_repr'])
print('MEAN_OF_THREE_MM', d['mean_of_three_mm_repr'])
print('DELTA_WF_MM', d['delta_wf_mm_repr'], 'display', d['delta_wf_mm_display'])
print('DELTA_WF_JSON_SHA256', got)
print('RESULT real_lock', 'PASS' if all(c[1] for c in checks) else 'FAIL')
