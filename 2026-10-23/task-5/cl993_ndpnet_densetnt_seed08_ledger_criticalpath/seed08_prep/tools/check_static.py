"""Static checks of the NDPNet 08 launcher files against their bound sources (acceptance plan rows P1 and P2).

Usage: python -B check_static.py <runner> <config> <waiter> <read118 record>     exit 0 only if every check holds
Sources (all read here from the files, nothing typed):
- run_serial.sh as written on 118: the heredoc in prepare_launcher_118_r2.sh lines 57-81; its sha256 must equal
  launch_118_r2.sh line 22 and the 118 reading. The runner must equal it after exactly these changes: comment lines
  added; one mkdir line for the private dirs; TMPDIR/caches under $OUT instead of $R; the GPU0 UUID replaced by GPU1.
- config: gpu = the UUID that nvidia-smi on 118 reports as index 1 (read118 record); digests = launch_118_r2.sh lines
  21, 23, 24, seed_windows_118.txt line 73, womd_data.py from the 118 reading, runner = sha256 of the runner file.
- waiter constants: GPU1, the 07 order digest (launch_118_r2.sh line 26), 387903 members and 24244 updates per epoch
  (seed_control.py line 41), seed 20261008, output root formal_08.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
P = T5 / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep'
runner_p, config_p, waiter_p, record_p = (Path(x) for x in sys.argv[1:5])
R = '/home/thsxw/ndpnet_womd_prep_20261202'
C = '/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final'
ok_all = True


def check(name, observed, expected):
    global ok_all
    ok = observed == expected
    ok_all &= ok
    print(f'{"OK  " if ok else "FAIL"} {name}: observed {observed!r} | expected {expected!r}')


prep = (P / 'ndpnet/formal/launch/prepare_launcher_118_r2.sh').read_text(encoding='utf-8').split('\n')
launch = (P / 'ndpnet/formal/launch/launch_118_r2.sh').read_text(encoding='utf-8').split('\n')
windows = (P / 'ndpnet/formal/records/seed_windows_118.txt').read_text(encoding='utf-8', errors='replace').split('\n')
control = (P / 'densetnt/seed_20261006/seed_control.py').read_text(encoding='utf-8').split('\n')
text = record_p.read_text(encoding='utf-8')
j = json.loads(next(x for x in text.splitlines() if x.startswith('READ118 '))[len('READ118 '):])
start = prep.index("cat > \"$L/run_serial.sh\" <<'SH'")
end = prep.index('SH', start + 1)
serial = '\n'.join(prep[start + 1:end]) + '\n'
serial_sha = hashlib.sha256(serial.encode()).hexdigest()
check('run_serial.sh heredoc lines', (start + 2, end), (57, 81))
check('heredoc sha256 = launch_118_r2.sh line 22', serial_sha, launch[21].split()[0])
check('heredoc sha256 = run_serial.sh on 118', serial_sha, j['sha256'][f'{R}/two_seed_launcher/run_serial.sh'][0])
g0 = 'GPU-24d17003-cd42-7adc-fa80-2da689e6f151'
g1_lines = [x for x in text.splitlines() if x.startswith('1, GPU-')]
g1 = g1_lines[0].split(',')[1].strip()
check('GPU1 UUID from the 118 reading (index 1)', g1, 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8')
old_tmp = ('export TMPDIR="$R/tmp" XDG_CACHE_HOME="$R/cache" TORCH_HOME="$R/cache/torch" MPLCONFIGDIR="$R/cache/mpl" '
           'PYTHONPATH="$R/deps" PYTHONDONTWRITEBYTECODE=1')
new_tmp = ('mkdir -p "$OUT/tmp" "$OUT/cache/torch" "$OUT/cache/mpl"\n'
           'export TMPDIR="$OUT/tmp" XDG_CACHE_HOME="$OUT/cache" TORCH_HOME="$OUT/cache/torch" MPLCONFIGDIR="$OUT/cache/mpl" '
           'PYTHONPATH="$R/deps" PYTHONDONTWRITEBYTECODE=1')
check('run_serial.sh holds the TMPDIR line once and the GPU0 UUID once', (serial.count(old_tmp), serial.count(g0)), (1, 1))
expected_runner = serial.replace(old_tmp, new_tmp).replace(g0, g1)
runner = runner_p.read_bytes()
check('runner has no CR bytes', b'\r' in runner, False)
runner_code = '\n'.join(x for x in runner.decode().split('\n') if not x.startswith('#'))
check('runner = run_serial.sh with only the listed changes (comment lines aside)', runner_code, expected_runner)
cfg = json.loads(config_p.read_text(encoding='utf-8'))
check('config keys', sorted(cfg), ['gpu', 'note', 'poll_seconds', 'sha256'])
check('config gpu', cfg['gpu'], g1)
check('config poll_seconds', cfg['poll_seconds'], 60.0)
want = {f'{R}/two_seed_launcher/train_seed.py': launch[20].split()[0],
        f'{R}/ndpnet/formal/train_womd.py': launch[22].split()[0],
        f'{R}/full_build_receipt.json': launch[23].split()[0],
        f'{C}/order_20261008.jsonl': windows[72].split()[0],
        f'{R}/ndpnet/formal/womd_data.py': j['sha256'][f'{R}/ndpnet/formal/womd_data.py'][0],
        f'{R}/seed08_launcher/run_seed08.sh': hashlib.sha256(runner).hexdigest()}
check('source lines name the files', (launch[20].split()[1].endswith('train_seed.py'), launch[22].split()[1].endswith('train_womd.py'),
                                      launch[23].split()[1].endswith('full_build_receipt.json'),
                                      windows[72].split()[1] == f'{C}/order_20261008.jsonl'), (True, True, True, True))
check('config digests = bound sources', cfg['sha256'], want)
w = waiter_p.read_text(encoding='utf-8')
check('waiter GPU1 constant', re.findall(r"^GPU1 = '([^']+)'", w, re.M), [g1])
check('waiter 07 order digest = launch_118_r2.sh line 26', re.findall(r"order_sha256='([0-9a-f]{64})'", w), [launch[25].split()[0]])
check('seed_control.py line 41 counts', control[40].strip(), 'count,updates=(387903,24244) if mode=="formal" else (1,1)')
check('waiter members and updates per epoch', re.findall(r'members=(\d+), batch_size=(\d+), updates_per_epoch=(\d+)', w),
      [('387903', '16', '24244')])
check('waiter seed and output root', (re.findall(r'^SEED = (\d+)$', w, re.M), re.findall(r"^OUT = R / '([^']+)'$", w, re.M)),
      (['20261008'], ['formal_08']))
print('RESULT', 'PASS' if ok_all else 'FAIL')
raise SystemExit(0 if ok_all else 1)
