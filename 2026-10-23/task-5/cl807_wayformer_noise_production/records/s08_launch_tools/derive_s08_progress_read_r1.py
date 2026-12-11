"""CL807 seed 08: derive the read-only production progress read and its local watch from seed 07's
(records/read_s07_production_progress_142.sh 68ae6aa7, records/s07_prep_tools_r2/watch_s07_production_r1.sh 64579094)
by counted replacements alone.

Read script: the code root, the destination, the release name and digest, the entry and MTR binding digests in the
share-header check, and the event names CL807_S07_ -> CL807_S08_. The NAS history cache path is kept: the 08 NAS
binding names the same history folder as 07's (NAS_INPUT_BINDING_S08_r1.json line 11). total_shares stays 20.
Watch: the read script name, its own name, the raw-file prefix, the progress-line name and the seed word.
Writes records/read_s08_production_progress_142.sh and records/s08_launch_tools/watch_s08_production_r1.sh
exclusively; lists leftover seed-07 tokens (must be none); `bash -n` checks both.
usage: python -I -B derive_s08_progress_read_r1.py <approved release sha256>
"""
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

TASK = Path(__file__).resolve().parents[2]
READ_SRC = TASK / 'records/read_s07_production_progress_142.sh'
READ_SRC_SHA = '68ae6aa7eb175342f1a6625c3d7a4d76a129439875e62304690aaf91bc0e557f'
WATCH_SRC = TASK / 'records/s07_prep_tools_r2/watch_s07_production_r1.sh'
WATCH_SRC_SHA = '64579094412488a6f870454b76ce8db1ab1fd7fc86e14b37d03bc6100dc927c7'
READ_OUT = TASK / 'records/read_s08_production_progress_142.sh'
WATCH_OUT = TASK / 'records/s08_launch_tools/watch_s08_production_r1.sh'
PREP = TASK / 'records/s08_production_prep_r1'
HISTORY = '/home/thsxw/labdrive_home/wayformer_cl807/history_7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'
BASH = 'C:/Program Files/Git/usr/bin/bash.exe'


def file_sha(path):
    return sha256(path.read_bytes()).hexdigest()


def derive(src, want, plan, out, leftover_rx):
    raw = src.read_bytes()
    if sha256(raw).hexdigest() != want:
        raise SystemExit(f'STOP {src.name} differs')
    text = raw.decode('utf-8')
    for old, new, count in plan:
        got = text.count(old)
        if got != count:
            raise SystemExit(f'STOP {src.name}: {old!r} occurs {got} times, expected {count}')
        text = text.replace(old, new)
        print(f'{out.name} REPLACED x{count} {old} -> {new}')
    leftovers = sorted(set(re.findall(leftover_rx, text)))
    print(out.name, 'LEFTOVER_07_TOKENS', leftovers)
    if leftovers:
        raise SystemExit('STOP seed 07 tokens remain')
    with out.open('x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    check = subprocess.run([BASH, '-n', str(out)], capture_output=True, text=True)
    print('BASH_N', out.name, 'rc', check.returncode, check.stderr.strip())
    if check.returncode:
        raise SystemExit('STOP bash -n failed')
    print('DERIVED', out.name, file_sha(out))
    return text


def main():
    sys.stdout.reconfigure(errors='backslashreplace')
    release_sha = sys.argv[1]
    if not re.fullmatch(r'[0-9a-f]{64}', release_sha):
        raise SystemExit('STOP digest argument is not 64 hex')
    if file_sha(PREP / 'PRODUCTION_RELEASE_APPROVED_CL807_S08_r1.json') != release_sha:
        raise SystemExit('STOP staged approved release differs')
    for path in (READ_OUT, WATCH_OUT):
        if path.exists():
            raise SystemExit(f'STOP output exists: {path.name}')
    nas = (PREP / 'NAS_INPUT_BINDING_S08_r1.json').read_text(encoding='utf-8')
    if HISTORY.rsplit('/', 1)[1] not in nas:
        raise SystemExit('STOP 08 NAS binding does not name the kept history folder')
    read_plan = [
        ("root=Path('/tmp3/thsxw_wf/cl807/s07_production_prep_r2')", "root=Path('/tmp3/thsxw_wf/cl807/s08_production_prep_r1')", 1),
        ("target=root.parent/'production_s20261007_r1'", "target=root.parent/'production_s20261008_r1'", 1),
        ('PRODUCTION_RELEASE_APPROVED_CL807_S07_r2.json', 'PRODUCTION_RELEASE_APPROVED_CL807_S08_r1.json', 1),
        ('35c620da1937faa031db288f9bfe3fde323bb6b91ba42b4ece241dcccb3955df', release_sha, 1),
        ('05750714f248d6a2151b5498112c9aae3fe1dd2b6d4df9f141db0ae84d058f0c', '5bfba2c2e961f794bff8d90d86496081f15468511c5feefac5d325a8012244ab', 1),
        ('524eee8aea99417ac671a2197a2eb5e548211831406550a01e47a2d29b54a61c', '9f2892e59f8a17b930d5cb3c9459fa0b604ad6f2e97581657da33e2eb5510788', 1),
        ('CL807_S07_', 'CL807_S08_', 3),
    ]
    text = derive(READ_SRC, READ_SRC_SHA, read_plan, READ_OUT, r'\S*(?:s07|S07|20261007)\S*')
    if HISTORY not in text or 'total_shares=20' not in text:
        raise SystemExit('STOP kept history path or share total missing')
    watch_plan = [
        ('watch_s07_production_r1.sh', 'watch_s08_production_r1.sh', 2),
        ('read_s07_production_progress_142.sh', 'read_s08_production_progress_142.sh', 2),
        ('seed-07', 'seed-08', 1),
        ('CL807_S07_PRODUCTION_PROGRESS_', 'CL807_S08_PRODUCTION_PROGRESS_', 1),
        ('^CL807_S07_ACTUAL_PRODUCTION_PROGRESS ', '^CL807_S08_ACTUAL_PRODUCTION_PROGRESS ', 1),
    ]
    derive(WATCH_SRC, WATCH_SRC_SHA, watch_plan, WATCH_OUT, r'\S*(?:s07|S07|seed-07|20261007)\S*')
    print('DERIVE_PROGRESS_RESULT PASS')


if __name__ == '__main__':
    main()
