r"""CL807 seed 07, step 6: the template check of the unsigned release on the PC, with the derived entry's own
validate_release (records/s07_production_prep_r2/run_cl807_production_nas_r4.py, op template-check), and single-field
failing cases that the entry must refuse.

Passing case: the candidate release -> exit 0 and CL807_PRODUCTION_TEMPLATE_OK with status DRAFT_NOT_RELEASED, 20 shares,
execution false.
Failing cases, each one field changed from the candidate and written to records/s07_template_selftest_r2/ (new folder):
  seed 20261006; source WAVE = seed 06's; entry digest = seed 06's entry; mtr_excess_action removed; destination = seed
  06's production folder; one share dropped; and op parent on the candidate itself (no approval record). Each must exit
  non-zero with the entry's own message. The entry refuses in validate_release, before any import or path access.

usage: python -I -B template_check_s07_r2_local.py (derived from r1 template_check_s07_local.py by folder and release names only)
"""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

TASK = Path(__file__).resolve().parents[2]
PREP = TASK / 'records/s07_production_prep_r2'
ENTRY = PREP / 'run_cl807_production_nas_r4.py'
RELEASE = PREP / 'PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json'
TESTS = TASK / 'records/s07_template_selftest_r2'


def run(release, op):
    raw = release.read_bytes()
    proc = subprocess.run([sys.executable, '-I', '-B', str(ENTRY), str(release), sha256(raw).hexdigest(), op],
                          capture_output=True, text=True, encoding='utf-8', errors='backslashreplace')
    return proc.returncode, proc.stdout.strip(), proc.stderr.strip().splitlines()[-1:] or ['']


def main():
    doc = json.loads(RELEASE.read_bytes())
    bad = 0
    code, out, err = run(RELEASE, 'template-check')
    want = 'CL807_PRODUCTION_TEMPLATE_OK '
    ok = code == 0 and out.startswith(want) and json.loads(out[len(want):]) == dict(
        status='DRAFT_NOT_RELEASED', shares=20, execution=False)
    print('TEMPLATE_CASE candidate_template_check', 'OK' if ok else 'DIFFERS', 'exit', code, out, err[0])
    bad += not ok
    variants = [
        ('seed_20261006', dict(seed=20261006), 'unsupported production identity', 'template-check'),
        ('wave_seed06', dict(source_wave_sha256='46b3ad57e28ae9006cc328195465a5c5ebeda946e75d6938bf5c65d23afa3f7c'),
         'entry or completed source binding differs', 'template-check'),
        ('entry_seed06', dict(entry_sha256='a0df1c7ce9d6ea7b7053e6f79dee9f40e4bb9a28d43d8d9bb3d12385ae91a25c'),
         'entry or completed source binding differs', 'template-check'),
        ('mtr_excess_action_removed', dict(mtr_excess_action=None), '07 MTR record-only ruling is not bound', 'template-check'),
        ('destination_seed06', dict(destination='/tmp3/thsxw_wf/cl807/production_s20261006_r1'), 'production destination differs',
         'template-check'),
        ('one_share_dropped', dict(shares=doc['shares'][:-1]), 'production shares differ', 'template-check'),
    ]
    TESTS.mkdir(parents=False)
    for label, change, message, op in variants:
        variant = dict(doc)
        for key, value in change.items():
            if value is None:
                variant.pop(key)
            else:
                variant[key] = value
        path = TESTS / f'RELEASE_{label}.json'
        with path.open('xb') as handle:
            handle.write(json.dumps(variant, sort_keys=True, indent=2).encode() + b'\n')
        code, out, err = run(path, op)
        caught = code != 0 and message in err[0] and not out.startswith(want)
        print('TEMPLATE_MUSTFAIL', label, 'CAUGHT' if caught else 'MISSED', 'exit', code, err[0])
        bad += not caught
    code, out, err = run(RELEASE, 'parent')
    caught = code != 0 and 'separate production approval is required' in err[0]
    print('TEMPLATE_MUSTFAIL candidate_op_parent_unsigned', 'CAUGHT' if caught else 'MISSED', 'exit', code, err[0])
    bad += not caught
    print('TEMPLATE_TOTAL', 1 + len(variants) + 1, 'UNEXPECTED', bad)
    print('TEMPLATE_RESULT', 'PASS' if bad == 0 else 'FAIL')


if __name__ == '__main__':
    main()
