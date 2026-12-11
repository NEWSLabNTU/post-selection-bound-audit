"""CL807 seed 07: derive the production start script from seed 06's (records/start_s06_record_r4_142.sh, the script
that started seed 06's production at #1977) by counted replacements alone.

Replaced: the code root (s06_production_r4 -> s07_production_prep_r2, the r2 folder the owner names for the
continuation wrapper), the release name and digest, the digests of the entry, MTR module, NAS module, MTR binding and
approval record with their file names, PYTHONHASHSEED 20261006 -> 20261007 (seed 07's GPU chain value), the event
names CL807_S06_ -> CL807_S07_, the bash $0 label and the receipt scope. Everything else (MIG UUID, BLAS threads,
preflight with the MIG admission kernel, the reserve check, the MTR identity check, the no-other-parent scan, nohup
submission, launch.json receipt) is seed 06's bytes.
Writes records/start_s07_production_r2_142.sh exclusively and prints each replacement with its count; `bash -n`
checks the syntax.
usage: python -I -B derive_s07_production_start_r2.py <approved release sha256> <approval record sha256>
"""
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

TASK = Path(__file__).resolve().parents[2]
SRC = TASK / 'records/start_s06_record_r4_142.sh'
SRC_SHA = 'e96b230483809841592c9f604eec0d37f4eea557d1fb2a339a43335092b36768'
OUT = TASK / 'records/start_s07_production_r2_142.sh'
PREP = TASK / 'records/s07_production_prep_r2'
BASH = 'C:/Program Files/Git/usr/bin/bash.exe'


def file_sha(path):
    return sha256(path.read_bytes()).hexdigest()


def main():
    release_sha, approval_sha = sys.argv[1], sys.argv[2]
    for value in (release_sha, approval_sha):
        if not re.fullmatch(r'[0-9a-f]{64}', value):
            raise SystemExit('STOP digest argument is not 64 hex')
    if OUT.exists():
        raise SystemExit('STOP output exists')
    raw = SRC.read_bytes()
    if sha256(raw).hexdigest() != SRC_SHA:
        raise SystemExit('STOP seed 06 start script differs')
    staged = {
        'run_cl807_production_nas_r4.py': '05750714f248d6a2151b5498112c9aae3fe1dd2b6d4df9f141db0ae84d058f0c',
        'cl807_mtr_record_r4.py': '1232c6347aff5f9412220c345d3fe93f31f334c730810d5471d9945f92bc07b9',
        'cl807_nas_input_r1.py': 'b3db42392d516ca05afbcb2e2f7cac05149814015f8ce5aac81285ef760e1950',
        'MTR_WATCH_BINDING_S07_RECORD_r1.json': '524eee8aea99417ac671a2197a2eb5e548211831406550a01e47a2d29b54a61c',
        'APPROVAL_RECORD_CL807_S07_RELEASE_R2.txt': approval_sha,
        'PRODUCTION_RELEASE_APPROVED_CL807_S07_r2.json': release_sha,
    }
    for name, want in staged.items():
        if file_sha(PREP / name) != want:
            raise SystemExit(f'STOP staged {name} differs from {want}')
    text = raw.decode('utf-8')
    plan = [
        ("root='/tmp3/thsxw_wf/cl807/s06_production_r4'", "root='/tmp3/thsxw_wf/cl807/s07_production_prep_r2'", 1),
        ('PRODUCTION_RELEASE_APPROVED_CL807_S06_NAS_r4.json', 'PRODUCTION_RELEASE_APPROVED_CL807_S07_r2.json', 1),
        ('cb90f81867dcd0ed25e097a869b3cbc3d556e99702d1e512aad3893ce4227f23', release_sha, 1),
        ('a0df1c7ce9d6ea7b7053e6f79dee9f40e4bb9a28d43d8d9bb3d12385ae91a25c', staged['run_cl807_production_nas_r4.py'], 1),
        ('4ad6e0452aacd8f3a5121f2e8c836d312cf8c8f6269d02c12160e9a71d498ce1', staged['cl807_mtr_record_r4.py'], 1),
        ('e3cf1d70eba7fe1657050ec7fb4dc52ffba72e52814edbf3a28422654e3995b1', staged['cl807_nas_input_r1.py'], 1),
        ('830217cda859eca08658a62ab200aaa15c2701d384f15600ccb39e86e62b3c78', staged['MTR_WATCH_BINDING_S07_RECORD_r1.json'], 1),
        ('MTR_WATCH_BINDING_S06_RECORD_r4.json', 'MTR_WATCH_BINDING_S07_RECORD_r1.json', 1),
        ('c49c30aa304f999e9ec3654338dce94a30934890e1e61433eb86b261fdc23073', approval_sha, 1),
        ('AUTHORITY_CL807_S06_RECORD_ONLY_r2.md', 'APPROVAL_RECORD_CL807_S07_RELEASE_R2.txt', 1),
        ("PYTHONHASHSEED='20261006'", "PYTHONHASHSEED='20261007'", 1),
        ('CL807_S06_', 'CL807_S07_', 4),
        (' cl807_s06_record ', ' cl807_s07_record ', 1),
        ("scope='06_only'", "scope='07_only'", 1),
    ]
    for old, new, count in plan:
        got = text.count(old)
        if got != count:
            raise SystemExit(f'STOP {old!r} occurs {got} times, expected {count}')
        text = text.replace(old, new)
        print(f'REPLACED x{count} {old} -> {new}')
    leftovers = sorted(set(re.findall(r'\S*(?:s06|S06|20261006)\S*', text)))
    print('LEFTOVER_06_TOKENS', leftovers)
    if leftovers:
        raise SystemExit('STOP seed 06 tokens remain')
    with OUT.open('x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    check = subprocess.run([BASH, '-n', str(OUT)], capture_output=True, text=True)
    print('BASH_N rc', check.returncode, check.stderr.strip())
    if check.returncode:
        raise SystemExit('STOP bash -n failed')
    print('START_SCRIPT', OUT.name, file_sha(OUT))
    print('DERIVE_START_RESULT PASS')


if __name__ == '__main__':
    main()
