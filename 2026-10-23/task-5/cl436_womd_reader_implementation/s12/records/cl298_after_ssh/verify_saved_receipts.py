"""Check the captured r20 receipt and the existing, separate dev32 receipt locally."""
import hashlib
import json
import pathlib
import re
import subprocess
import sys


here = pathlib.Path(__file__).resolve().parent
records = here.parent
s12 = records.parent
root = s12.parents[1]
wrapper_log = root / 'cl131_post_seed2_tools/phase_b/ssh_log/3015_10.4.42.241'
meta = json.loads((wrapper_log / 'meta.json').read_text())
stdout = (wrapper_log / 'stdout.txt').read_bytes()
actual = stdout.decode().splitlines()
launch = (records / 'SSH_r22_launch_part3.txt').read_text(encoding='utf-8')
previous = (records / 'POLLW03_20261124_161150.txt').read_text(encoding='utf-8')
compared = 0


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(name, observed, expected):
    global compared
    compared += 1
    print(f'{name} | observed {observed!r} | expected {expected!r}', flush=True)
    if observed != expected:
        raise SystemExit(f'FAIL {name}')


check('wrapper identity and SSH rc', (meta['n'], meta['host'], meta['rc']), (3015, '10.4.42.241', 0))
payload = s12 / 'remote/r20_state_part3_oneshot.sh'
release = (root / 'cl620_cl436_part3_release/RELEASE_CL436_PART3_r21_r22.md').read_text(encoding='utf-8')
pin = re.search(r'`r20` `([0-9a-f]{64})`', release).group(1)
check('r20 exact bytes', digest(payload), pin)
check('wrapper request logical SHA', meta['request_sha256'], pin)
check('wrapper request text', (wrapper_log / 'request.txt').read_text(encoding='utf-8'), payload.read_text(encoding='utf-8'))
check('stdout SHA', hashlib.sha256(stdout).hexdigest(), meta['stdout_sha256'])
check('stderr SHA', digest(wrapper_log / 'stderr.txt'), meta['stderr_sha256'])
check('stderr bytes', (wrapper_log / 'stderr.txt').stat().st_size, 0)
check('remote end delimiter', actual[-1], '== end')
footer = (here / 'foreground_stdout.txt').read_text(encoding='utf-8').splitlines()[-1]
check('foreground footer', footer, '[ssh_log] #3015 host=10.4.42.241 rc=0')
check('foreground Python rc', json.loads((here / 'foreground_result.json').read_text())['process_returncode'], 0)
markers = actual[actual.index('== markers') + 1:actual.index('== part 3 steps')]
check('four marker lines', [line.strip() for line in markers], [
    'present t11/DONE', 'absent t11/STOP', 'absent t33s/STOP_PART3', 'present t33s/DONE_PART3',
])
step_lines = actual[actual.index('== part 3 steps') + 1:actual.index('== results of finished part-3 steps')]
start = next(line for line in step_lines if line.endswith(' start formal_run'))
for label, source in [('original launch #2713', launch), ('last live read #2799', previous)]:
    check(f'formal_run start belongs to {label}', start in source.splitlines(), True)
master = '/home/thsxw/cl436_womd_reader/tests_s12b/master33_part3.sh'
check('historical master command in launch and last live read', all(master in t for t in (launch, previous)), True)
check('historical launcher master PID and live formal child PPID', (
    bool(re.search(r'^2655317\s+.*' + re.escape(master), launch, re.M)),
    bool(re.search(r'^2656079\s+2655317\s+.*tests_s12/m_run\.py formal$', previous, re.M)),
), (True, True))
steps = ('dev32_scripts dev32_sizes capacity config_formal formal_run formal_check '
         'formal_sizes budget packages_final packages_after').split()
check('ordered starts and successful ends', [' '.join(line.split()[1:]) for line in step_lines[:-1]],
      [item for step in steps for item in (f'start {step}', f'end {step} rc 0')])
check('final log rc', step_lines[-1].split()[:5], ['all', 'steps', 'ended', 'rc', '0'])
processes = actual[actual.index('== process table of this account') + 1:-1]
check('original master absent at readback', any(master in line for line in processes), False)
print(f'Compared {compared}, failed 0. Completion {step_lines[-1].split()[-1]}. Observation {actual[2]}.', flush=True)

checker = s12 / 'check/s59_dev32_formal_check_r2.py'
pin_record = (records / 'T19_dev32_fetch_check_before_done.txt').read_text(encoding='utf-8')
checker_pin = re.search(r'^([a-f0-9]{64}) \*check/s59_dev32_formal_check_r2\.py$', pin_record, re.M).group(1)
check('existing dev32 receipt checker pin', digest(checker), checker_pin)
result = subprocess.run([sys.executable, '-B', str(checker), str(records / 'SSH_r19r2_fetch_dev32_formal.txt')],
                        capture_output=True, text=True, encoding='utf-8', errors='replace')
totals = [line for line in result.stdout.splitlines() if line.startswith('## dev32 formal outputs:')]
check('dev32 replay on saved #2711 only', (result.returncode, totals),
      (0, ['## dev32 formal outputs: compared 25, failed 0']))
print(f'Total verifier comparisons {compared}, failed 0.')
