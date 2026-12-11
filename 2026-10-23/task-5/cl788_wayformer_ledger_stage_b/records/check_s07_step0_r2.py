"""Verify the exact Supplement 07, its matching gate and CL286's recorded launch bindings."""

from hashlib import sha256
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
TASK = ROOT / 'cl788_wayformer_ledger_stage_b'
CL286 = ROOT / 'cl286_noise_controls_execution'
DISPATCH = ROOT / 'cl805_wayformer_amendment_04/SUPPLEMENT_07_CL788_AUTOBOT_BOUNDARY.md'
SHA = '36bc76682998d98a7bfb31e5a57c77fc110f6890e017a324ae9220ad08e5e0b5'
SOURCE = '713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2'
CACHE = 'b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002'


def check(label, observed, expected):
    print(f'{label}: observed={observed!r} expected={expected!r}', flush=True)
    if observed != expected:
        raise ValueError(label)


def verified(path, expected):
    raw = path.read_bytes()
    check(str(path.relative_to(ROOT)), sha256(raw).hexdigest(), expected)
    return raw


def main():
    verified(DISPATCH, SHA)
    stale = DISPATCH.with_name('CLAIMS_' + DISPATCH.stem + '.txt')
    lines = stale.read_text(encoding='utf-8').splitlines()
    print(f'S07_OLD_RECEIPT {lines[1]} {lines[-1]}', flush=True)
    matching = DISPATCH.with_name('CLAIMS_' + DISPATCH.stem + '_2.txt')
    lines = matching.read_text(encoding='utf-8').splitlines()
    check('exact dispatch receipt', (lines[1], lines[-1]), ('draft sha256 after fill: ' + SHA, 'RESULT: PASS'))
    print('S07_STEP0_PASS', flush=True)
    verified(CL286 / 'CODE_FREEZE_CL286.md', 'c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f')
    verified(CL286 / 'SPEC_CL286_v0_3.md', '4f7030b3da600d0a5a2902ab0b4b50794edc15d0c817beb274ae0cd2d963c3a7')
    verified(CL286 / 'stageB/code/cl286_forward.py', SOURCE)
    verified(TASK / 'code/rank_rates_s06.py', '00bb2dde60f5ace0667752af5a6b72b1af272510a06ff3b5f48ed92c15787af0')
    verified(TASK / 'REPORT_CL788_SUPP06_RANK_RATES_20261130.md',
             '8f835be8d61f55032efe3697f142d06c7f5599b36d4f25446ef84da5fe8821e3')
    manifest = verified(CL286 / 'SHA256SUMS_CL286.txt', '6dffe04bb0247e8f4b5c82b5cf04886f87ad540cd48cf577ed78d29b94a6bee6')
    rows = (line for line in manifest.decode('utf-8').splitlines() if not line.startswith('#'))
    entries = {name: digest for digest, name in (line.split('  ', 1) for line in rows)}
    gate_path = 'stageB/fetched/s29/gates/GATE_K.json'
    gate = json.loads(verified(CL286 / gate_path, entries[gate_path]))
    check('CL286 gate K shared input identity', (gate['passed'], gate['cross_seed_identities_equal'],
          gate['bindings']['cache_header_sha256']), (True, True, CACHE))
    seeds = ('20261006', '20261007', '20261008')
    heads = gate['bindings']['formal_ledger_header_sha256']
    check('three formal ledger bindings', sorted(heads), list(seeds))
    checked = 0
    for seed in seeds:
        for method, n in (('N1', 4), ('N1b', 4), ('N2', 2)):
            for i in range(n):
                name = f'stageB/fetched/s29/runs/POS_{seed}_{method}_{i}.json'
                row = json.loads(verified(CL286 / name, entries[name]))
                binding = row['bindings']
                check('CL286 POS binding', (str(row['seed']), row['method'], row['a'], row['truth_read'],
                      binding['cache_header_sha256'], binding['formal_ledger_header_sha256'],
                      binding['code_sha256']['cl286_forward.py']), (seed, method, i, False, CACHE, heads, SOURCE))
                checked += 1
    print(f'S07_CL286_LAUNCH_BINDINGS_PASS seeds={len(seeds)} positive_runs={checked} cache_headers=1', flush=True)


if __name__ == '__main__':
    main()
