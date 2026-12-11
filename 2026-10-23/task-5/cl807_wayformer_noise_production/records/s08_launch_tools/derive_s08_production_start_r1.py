"""CL807 seed 08: derive the production start script from seed 07's (records/start_s07_production_r2_142.sh, the
script that started seed 07's production at #2294) by counted replacements alone, as seed 07's was derived from 06's.

Replaced: the code root (s07_production_prep_r2 -> s08_production_prep_r1, the folder the owner names for the 08
continuation wrapper), the release name and digest, the digests of the entry, MTR module, NAS module, MTR binding and
approval record with their file names, PYTHONHASHSEED 20261007 -> 20261008 (seed 08's GPU chain value,
records/start_s08_gpu_chain_142.sh line 149), the event names CL807_S07_ -> CL807_S08_, the bash $0 label and the
receipt scope. Everything else (MIG UUID, BLAS threads, preflight with the MIG admission kernel, the reserve check,
the MTR identity check, the no-other-parent scan, nohup submission, launch.json receipt) is seed 07's bytes.

Writes two files, each exclusively:
- records/start_s08_production_r1_142.sh: the replacements above only (seed 07's form).
- records/start_s08_production_r1_endaware_142.sh: the same plus one replacement on the preflight's MTR line, for the
  owner to choose: the MTR identity check runs through the staged module's own unless_ended, so the preflight does not
  refuse once the bound MTR run has its run_end_record.json (supplement 03 M1, 041beb1f, applied to the start
  preflight), and prints CL807_S08_PREFLIGHT_MTR. With no end record it raises exactly as seed 07's line.
`bash -n` checks both; the two must differ in that one line only.
usage: python -I -B derive_s08_production_start_r1.py <approved release sha256> <approval record sha256>
"""
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

TASK = Path(__file__).resolve().parents[2]
SRC = TASK / 'records/start_s07_production_r2_142.sh'
SRC_SHA = '9338db3482112941ab6c8763de0cf06c958ba3ec31ea34aca0fbf865bac01da8'
OUT = TASK / 'records/start_s08_production_r1_142.sh'
OUT_END = TASK / 'records/start_s08_production_r1_endaware_142.sh'
PREP = TASK / 'records/s08_production_prep_r1'
BASH = 'C:/Program Files/Git/usr/bin/bash.exe'
MTR_LINE = "protected=control.load_control(doc['training_control']);control.identity(protected)\n"
MTR_LINE_END = ("protected=control.load_control(doc['training_control']);"
                "_,mtr_end=control.unless_ended(protected,lambda:control.identity(protected));"
                "print('CL807_S08_PREFLIGHT_MTR',json.dumps(dict(identity_checked=mtr_end is None,mtr_end=mtr_end),sort_keys=True),flush=True)\n")


def file_sha(path):
    return sha256(path.read_bytes()).hexdigest()


def write_new(path, text):
    with path.open('x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    check = subprocess.run([BASH, '-n', str(path)], capture_output=True, text=True)
    print('BASH_N', path.name, 'rc', check.returncode, check.stderr.strip())
    if check.returncode:
        raise SystemExit('STOP bash -n failed')
    return file_sha(path)


def main():
    sys.stdout.reconfigure(errors='backslashreplace')
    release_sha, approval_sha = sys.argv[1], sys.argv[2]
    for value in (release_sha, approval_sha):
        if not re.fullmatch(r'[0-9a-f]{64}', value):
            raise SystemExit('STOP digest argument is not 64 hex')
    for path in (OUT, OUT_END):
        if path.exists():
            raise SystemExit(f'STOP output exists: {path.name}')
    raw = SRC.read_bytes()
    if sha256(raw).hexdigest() != SRC_SHA:
        raise SystemExit('STOP seed 07 start script differs')
    staged = {
        'run_cl807_production_nas_r4.py': '5bfba2c2e961f794bff8d90d86496081f15468511c5feefac5d325a8012244ab',
        'cl807_mtr_record_r4.py': '80f5407c5e240a9a023a9094f94c89a9da854fbbd203d2bee684f228bef7d6d4',
        'cl807_nas_input_r1.py': 'e06b729e85b7e1e59358a9bb65de943df808d1ab0c2e5cd0335bb8ccb69d0fbb',
        'MTR_WATCH_BINDING_S08_RECORD_r1.json': '9f2892e59f8a17b930d5cb3c9459fa0b604ad6f2e97581657da33e2eb5510788',
        'APPROVAL_RECORD_CL807_S08_RELEASE_R1.txt': approval_sha,
        'PRODUCTION_RELEASE_APPROVED_CL807_S08_r1.json': release_sha,
    }
    for name, want in staged.items():
        if file_sha(PREP / name) != want:
            raise SystemExit(f'STOP staged {name} differs from {want}')
    text = raw.decode('utf-8')
    plan = [
        ("root='/tmp3/thsxw_wf/cl807/s07_production_prep_r2'", "root='/tmp3/thsxw_wf/cl807/s08_production_prep_r1'", 1),
        ('PRODUCTION_RELEASE_APPROVED_CL807_S07_r2.json', 'PRODUCTION_RELEASE_APPROVED_CL807_S08_r1.json', 1),
        ('35c620da1937faa031db288f9bfe3fde323bb6b91ba42b4ece241dcccb3955df', release_sha, 1),
        ('05750714f248d6a2151b5498112c9aae3fe1dd2b6d4df9f141db0ae84d058f0c', staged['run_cl807_production_nas_r4.py'], 1),
        ('1232c6347aff5f9412220c345d3fe93f31f334c730810d5471d9945f92bc07b9', staged['cl807_mtr_record_r4.py'], 1),
        ('b3db42392d516ca05afbcb2e2f7cac05149814015f8ce5aac81285ef760e1950', staged['cl807_nas_input_r1.py'], 1),
        ('524eee8aea99417ac671a2197a2eb5e548211831406550a01e47a2d29b54a61c', staged['MTR_WATCH_BINDING_S08_RECORD_r1.json'], 1),
        ('MTR_WATCH_BINDING_S07_RECORD_r1.json', 'MTR_WATCH_BINDING_S08_RECORD_r1.json', 1),
        ('31dbdd2b4e6ebd57abdb38b8c3b3bc4277d63ba5c711c91f34ade79a85e08d5a', approval_sha, 1),
        ('APPROVAL_RECORD_CL807_S07_RELEASE_R2.txt', 'APPROVAL_RECORD_CL807_S08_RELEASE_R1.txt', 1),
        ("PYTHONHASHSEED='20261007'", "PYTHONHASHSEED='20261008'", 1),
        ('CL807_S07_', 'CL807_S08_', 4),
        (' cl807_s07_record ', ' cl807_s08_record ', 1),
        ("scope='07_only'", "scope='08_only'", 1),
    ]
    for old, new, count in plan:
        got = text.count(old)
        if got != count:
            raise SystemExit(f'STOP {old!r} occurs {got} times, expected {count}')
        text = text.replace(old, new)
        print(f'REPLACED x{count} {old} -> {new}')
    leftovers = sorted(set(re.findall(r'\S*(?:s07|S07|20261007|07_only)\S*', text)))
    print('LEFTOVER_07_TOKENS', leftovers)
    if leftovers:
        raise SystemExit('STOP seed 07 tokens remain')
    if text.count(MTR_LINE) != 1:
        raise SystemExit('STOP preflight MTR line not found exactly once')
    end_text = text.replace(MTR_LINE, MTR_LINE_END)
    a, b = text.splitlines(), end_text.splitlines()
    differing = [i + 1 for i, (x, y) in enumerate(zip(a, b)) if x != y]
    print('ENDAWARE_DIFFERING_LINES', differing, 'line counts', len(a), len(b))
    if len(a) != len(b) or len(differing) != 1:
        raise SystemExit('STOP the two scripts differ in more than one line')
    plain_sha = write_new(OUT, text)
    end_sha = write_new(OUT_END, end_text)
    print('START_SCRIPT', OUT.name, plain_sha)
    print('START_SCRIPT_ENDAWARE', OUT_END.name, end_sha)
    print('DERIVE_START_RESULT PASS')


if __name__ == '__main__':
    main()
