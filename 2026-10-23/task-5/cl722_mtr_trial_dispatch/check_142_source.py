"""Compare the already saved 142 source readouts with the governing local copies."""
import hashlib
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BUILD_PREFLIGHT = ROOT / 'cl447_wayformer_train_h5_build/remote/ssh142_log/0039_10.2.15.142/stdout.txt'
TRIAL_PREFLIGHT = ROOT / 'cl447_wayformer_train_h5_build/remote/ssh142_log/0044_10.2.15.142/stdout.txt'
UNITRAJ = ROOT / 'cl649_three_model_tech_survey/repos/UniTraj'
REFERENCE_FILES = (
    'unitraj/train.py',
    'unitraj/models/mtr/MTR.py',
    'unitraj/models/mtr/motion_utils.py',
    'unitraj/models/base_model/base_model.py',
)


def main():
    build = BUILD_PREFLIGHT.read_text(encoding='utf-8')
    preflight = TRIAL_PREFLIGHT.read_text(encoding='utf-8')
    historical = dict((name, value) for value, name in re.findall(
        r'^SRC ([0-9a-f]{64})\s+[^\n]*?/(unitraj/[^\s]+)\s*$', build, re.MULTILINE))
    observed = dict(re.findall(r'^SRC (unitraj/\S+) ([0-9a-f]{64})\s+-\s*$', preflight, re.MULTILINE))
    if len(historical) != 10 or len(observed) != 14:
        print(f'file counts expected=(10, 14) observed=({len(historical)}, {len(observed)})')
        return 1
    expected = dict(historical)
    for name in REFERENCE_FILES:
        lf_bytes = (UNITRAJ / name).read_bytes().replace(b'\r\n', b'\n')
        expected[name] = hashlib.sha256(lf_bytes).hexdigest()
    matches = 0
    for name, value in expected.items():
        comparison = observed.get(name) == value
        print(f'{name} expected={value} observed={observed.get(name)} match={comparison}')
        matches += comparison
    print(f'matches expected={len(expected)} observed={matches}')
    return int(matches != len(expected))


if __name__ == '__main__':
    sys.exit(main())
