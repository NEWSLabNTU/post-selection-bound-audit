"""Generate the exact, bounded SSH requests for the released Phase B sequence."""

import base64
import hashlib
from pathlib import Path


HERE = Path(__file__).resolve().parent
TASK = '/tmp3/thsxw_cl722_mtr_trial_20261128'
RELEASE = HERE.parent / 'cl756_cl722_prelaunch' / 'RELEASE_CL722_PHASE_B_20261129_r3.md'
RELEASE_SHA = 'c59de9fe639a59e4e704fa730fa019d01e5b215e4b3e0a1332a9e7cc906d4fd1'
PLAN_SHA = 'b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc'
LAUNCHER_SHA = 'efdf4bda1900909cde80ce0012d6c37f09f21223c6239ec4c49384741fcf566c'
DRIVER_SHA = '28bde701e1a3ad18490ad27cbf9be63d72da97e0e1a26b608a26847d2d5de42d'
PREFLIGHT_SHA = '5cc6b0412a3a352f3f1b123a0a2d741c89069ec20f7e7b463a6b2dc18ff3c094'
HEADER = f'set -euo pipefail\nnvidia-smi -L\ncd {TASK}\ndate -Ins\n'


def read_verified(path, expected):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError(f'Local SHA-256 differs for {path.name}')
    return raw


def write_request(name, request):
    data = request.encode('ascii')
    target = HERE / 'records' / 'phase_b_20261129' / (name + '.sh')
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open('xb') as stream:
        stream.write(data)
    print(hashlib.sha256(data).hexdigest(), str(target))


def stage(release_raw):
    payload = base64.b64encode(release_raw).decode('ascii')
    return HEADER + f'''umask 077
df -B1 --output=avail,target .
timeout 20s /usr/bin/python3 -I -S -B - <<'PY'
import base64
import hashlib
from pathlib import Path

target = Path({RELEASE.name!r})
raw = base64.b64decode({payload!r}, validate=True)
if hashlib.sha256(raw).hexdigest() != {RELEASE_SHA!r}:
    raise SystemExit('Transferred release payload differs')
with target.open('xb') as stream:
    stream.write(raw)
observed = hashlib.sha256(target.read_bytes()).hexdigest()
print('RELEASE_READBACK', target, 'observed=' + observed, 'expected=' + {RELEASE_SHA!r})
if observed != {RELEASE_SHA!r}:
    raise SystemExit('Stored release bytes differ')
PY
date -Ins
'''


def readback(check, segment, previous, post=False):
    extra = f'''
segment = {segment!r}
previous = {previous!r}
post = {post!r}
terminal = task / f'trial_{{segment}}_terminal.txt'
result_dir = task / f'trial_{{segment.lower()}}'
if not post:
    if previous is not None:
        prior = task / f'trial_{{previous}}_terminal.txt'
        record = prior.read_text(encoding='ascii').strip()
        print('PREVIOUS_TERMINAL', prior.name, record, 'expected rc=0')
        if not record.endswith(' rc=0'):
            raise SystemExit('Previous segment has no successful terminal status')
    for candidate in (terminal, result_dir, *(task / f'trial_{{segment}}_{{name}}.log'
                         for name in ('stdout', 'stderr', 'session'))):
        if candidate.exists() or candidate.is_symlink():
            raise SystemExit('Label is already used: ' + str(candidate))
    resources = resource_free()
    row = plan['memory'].get(segment)
    if row is not None:
        print('MEMORY_ENVELOPE', json.dumps({{**resources, 'shm_bound': row['shared_tensor_bound_bytes'],
              'host_bound': row['ram_tensor_bound_bytes']}}, sort_keys=True))
        if (2 * row['shared_tensor_bound_bytes'] > resources['shm_free_bytes']
                or 2 * row['ram_tensor_bound_bytes'] > resources['ram_available_bytes']):
            raise SystemExit('Shared or host memory envelope exceeds the bound')
        import shutil
        fincore = shutil.which('fincore')
        if fincore is None:
            print('PAGE_CACHE_UNAVAILABLE fincore not installed')
        else:
            reading = subprocess.run([fincore, '--bytes', '--noheadings', '--raw', '--output',
                                      'RES,SIZE,PAGES', str(task / '0.h5')],
                                     text=True, capture_output=True, timeout=12)
            print('PAGE_CACHE_RAW', json.dumps({{'status': reading.returncode, 'stdout': reading.stdout,
                  'stderr': reading.stderr}}, sort_keys=True))
            truth = re.fullmatch(r'\\s*([0-9]+)\\s+([0-9]+)\\s+([0-9]+)\\s*', reading.stdout)
            if reading.returncode == 0 and not reading.stderr and truth is not None:
                cached, size, pages = map(int, truth.groups())
                print('PAGE_CACHE', json.dumps({{'resident_bytes': cached, 'file_bytes': size,
                      'pages': pages, 'resident_fraction': min(cached, size) / size}}, sort_keys=True))
            else:
                print('PAGE_CACHE_UNAVAILABLE fincore did not return a usable residency reading')
else:
    if not terminal.is_file():
        raise SystemExit('Terminal file has not appeared')
    for path in (terminal, *(task / f'trial_{{segment}}_{{suffix}}.log'
                  for suffix in ('stdout', 'stderr', 'session')),
                 *(result_dir / name for name in ('before.json', 'after.json', 'trial_result.json',
                                                  'r7_wayformer_timing.json'))):
        if not path.is_file():
            print('MISSING', path.relative_to(task))
            continue
        raw = path.read_bytes()
        print('ARTIFACT', path.relative_to(task), len(raw), hashlib.sha256(raw).hexdigest())
        if path == terminal or path.suffix == '.json':
            print('CONTENT', path.relative_to(task), raw.decode('utf-8').strip())
        elif not terminal.read_text(encoding='ascii').strip().endswith(' rc=0'):
            print('LOG_TAIL', path.relative_to(task), raw.decode('utf-8', errors='replace')[-4500:])
print('CL722_PHASE_B_READBACK_PASS', segment, 'post' if post else 'pre')
'''
    compile(check + extra, '<phase-b-readback>', 'exec')
    return HEADER + "timeout 45s /usr/bin/python3 -I -S -B - <<'PY'\n" + check + extra + 'PY\ndate -Ins\n'


def launch(segment):
    return HEADER + f'''umask 077
printf '%s  %s\\n' '{RELEASE_SHA}' '{RELEASE.name}' '{PLAN_SHA}' trial_input_plan.json \\
  '{LAUNCHER_SHA}' trial_segment_r4.sh '{DRIVER_SHA}' trial_run_r4.py | sha256sum -c -
for path in trial_{segment}_terminal.txt trial_{segment}_stdout.log trial_{segment}_stderr.log trial_{segment}_session.log trial_{segment.lower()}; do
    if [[ -e "$path" || -L "$path" ]]; then
        printf 'Label path already exists: %s\\n' "$path" >&2
        exit 2
    fi
done
set -C
setsid -f bash {TASK}/trial_segment_r4.sh {segment} {PLAN_SHA} \\
  --phase-b-release {TASK}/{RELEASE.name} --phase-b-release-sha256 {RELEASE_SHA} \\
  </dev/null > trial_{segment}_session.log 2>&1
printf 'CL722_PHASE_B_SUBMITTED {segment}\\n'
date -Ins
'''


def poll(segment):
    return HEADER + f'''for ((i=0; i<22; i++)); do
    if [[ -s trial_{segment}_terminal.txt ]]; then
        printf 'CL722_PHASE_B_TERMINAL {segment} '
        cat trial_{segment}_terminal.txt
        exit 0
    fi
    sleep 2
done
printf 'CL722_PHASE_B_PENDING {segment}\\n'
date -Ins
'''


def main():
    release = read_verified(RELEASE, RELEASE_SHA)
    preflight = read_verified(HERE / 'phase_b_preflight_20261129.sh', PREFLIGHT_SHA).decode('ascii')
    check = preflight.split("<<'PY'\n", 1)[1].split('\nresources = resource_free()', 1)[0]
    check = check.replace("files = {", "files = {\n    " + repr(RELEASE.name) + ': ' + repr(RELEASE_SHA) + ',\n'
                          "    'trial_formal_config.py': 'd1fef081d65774da5231b6ca1c81337106a4fa3ea611a522aaab6d83b0f83e3c',", 1)
    write_request('stage_release', stage(release))
    previous = None
    for segment in ('R1', 'R2', 'R3', 'R4', 'R5'):
        write_request(segment + '_pre', readback(check, segment, previous))
        write_request(segment + '_launch', launch(segment))
        write_request(segment + '_poll', poll(segment))
        write_request(segment + '_post', readback(check, segment, previous, post=True))
        previous = segment


if __name__ == '__main__':
    main()
