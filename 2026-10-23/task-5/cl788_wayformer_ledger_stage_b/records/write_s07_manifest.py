"""Record the delivery digests for the two runs, bound source, and acceptance evidence."""

from hashlib import sha256
from pathlib import Path


TASK = Path(__file__).resolve().parents[1]
FILES = (
    'ACCEPTANCE_PLAN_CL788_SUPP07_AUTOBOT_BOUNDARY_20261130.md',
    'CLAIMS_ACCEPTANCE_PLAN_CL788_SUPP07_AUTOBOT_BOUNDARY_20261130.txt',
    'ACCEPTANCE_PLAN_CL788_SUPP07_ENTRYPOINT_FIX_20261130.md',
    'CLAIMS_ACCEPTANCE_PLAN_CL788_SUPP07_ENTRYPOINT_FIX_20261130.txt',
    'code/export_autobot_s07.py',
    'code/rank_rates_s07.py',
    'code/rank_rates_s07_r2.py',
    'records/check_s07_step0.py',
    'records/check_s07_step0_r2.py',
    'records/check_rank_rates_s07.py',
    'records/check_rank_rates_s07_r2.py',
    'records/read_s07_cl135_permutation.py',
    'records/receive_autobot_s07.py',
    'records/write_s07_source_digests.py',
    'records/scan_cl788_s07.py',
    'records/write_s07_manifest.py',
    'records/s07_export_autobot_241.sh',
    'records/S07_STEP0_RAW.txt',
    'records/S07_STEP0_R2_RAW.txt',
    'records/S07_ENGINEERING_CORRECTIONS.diff',
    'records/S07_FIXTURE_RAW.txt',
    'records/S07_FIXTURE_R2_RAW.txt',
    'records/S07_WAYFORMER_FULL_RAW.txt',
    'records/S07_WAYFORMER_FULL_R2_RAW.txt',
    'records/S07_WAYFORMER_REGRESSION_RAW.txt',
    'records/S07_CL135_PERMUTATION_RAW.txt',
    'records/S07_EXPORT_241_RAW.txt',
    'records/S07_RECEIVE_RAW.txt',
    'records/S07_SOURCE_DIGESTS_RAW.txt',
    'records/S07_AUTOBOT_FULL_RAW.txt',
    'records/S07_AUTOBOT_READBACK_RAW.txt',
    'records/S07_CODEX_SCAN_RAW.txt',
    'records/s07_wayformer_regression_02/RANK_RATES_BY_WINDOW.csv',
    'records/s07_wayformer_regression_02/RANK_RATES_SUMMARY.json',
    'records/s07_autobot_input_01/AUTOBOT_INPUT_RECEIPT.json',
    'records/s07_autobot_input_01/AUTOBOT_SOURCE_SHA256_241.txt',
    'records/s07_autobot_input_01/autobot_anchor_history.tar.gz',
    'records/s07_autobot_rates_01/RANK_RATES_BY_WINDOW.csv',
    'records/s07_autobot_rates_01/RANK_RATES_SUMMARY.json',
)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def main():
    rows = {name: digest(TASK / name) for name in FILES}
    path = TASK / 'SHA256SUMS_CL788_SUPP07_AUTOBOT_BOUNDARY.txt'
    with path.open('x', encoding='utf-8', newline='\n') as output:
        for name, sha in rows.items():
            output.write(f'{sha}  {name}\n')
    for line in path.read_text(encoding='utf-8').splitlines():
        expected, name = line.split('  ', 1)
        observed = digest(TASK / name)
        if observed != expected:
            raise ValueError(f'{name}: observed={observed} expected={expected}')
    print(f'S07_MANIFEST_PASS files={len(rows)}', flush=True)


if __name__ == '__main__':
    main()
