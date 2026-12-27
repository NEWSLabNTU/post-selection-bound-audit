"""DenseTNT noise hours and storage per seed on 118 from the 12-11 run (118 GPU1, 95 windows, three zero arms).

Usage: python -B hours118.py <out .txt (new)>
1. Reruns n0_entry/first_hour/estimate_hours_r2.py (rule fixed on 12-08, unchanged) on the 133 first hour and requires
   the stored HOURS_FIRST_HOUR_20261211.json byte for byte, so the inputs named here are the ones used on 12-11.
2. Runs the same estimator on the 118 timing of 12-11 (dense_x118/results), output run118/HOURS_X118.json.
3. Splits the result into zero amplitude (gate R, gate V) and positive amplitude (reading subset of contract r3 T2:
   N1 0.1, N1b 0.1, N2 0.01, N2 0.1; curves: N1 and N1b at 0.3, 1.0, 3.0), N2 and gate V without O as the contract
   says, and with O as the entry r3 runs them; adds the hours of one main pass and the size of every product.
Writes only under noise118_readiness.
"""
import hashlib, json, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CP = HERE.parent
T5 = CP.parent
N0 = CP / 'n0_entry'
EST = N0 / 'first_hour/estimate_hours_r2.py'
WIN = T5 / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl'
out_path = Path(sys.argv[1]).resolve()
assert not out_path.exists()
lines = []


def say(text):
    lines.append(text); print(text)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def estimate(run, out):
    cmd = [sys.executable, '-B', str(EST), '--run', str(run), '--table', str(N0 / 'first_hour/first_hour_windows.json'),
           '--windows', str(WIN), '--standin', str(N0 / 'standin_02/k_dense__timing.jsonl'),
           '--landed', str(N0 / 'standin_04/landed_dense'), '--out', str(out)]
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert r.returncode == 0, r.stderr.decode()[-2000:]
    return json.loads(Path(out).read_text())


say(f'ESTIMATOR {sha(EST)} WINDOWS {sha(WIN)}')
w133, w118 = HERE / 'run133', HERE / 'run118'
for d in (w133, w118):
    d.mkdir(exist_ok=False)
h133 = estimate(N0 / 'first_hour_01/run_copy', w133 / 'HOURS_133_REPRODUCED.json')
stored = N0 / 'outputs/HOURS_FIRST_HOUR_20261211.json'
assert (w133 / 'HOURS_133_REPRODUCED.json').read_bytes() == stored.read_bytes(), 'the 12-11 output is not reproduced'
say(f'REPRODUCED_133 bitwise {sha(stored)}')
for src, dst in (('run_timing.jsonl', 'timing.jsonl'), ('run_receipt.json', 'receipt.json')):
    shutil.copyfile(CP / 'dense_x118/results' / src, w118 / dst)
h118 = estimate(w118, w118 / 'HOURS_X118.json')
say(f'HOURS_X118_SHA256 {sha(w118 / "HOURS_X118.json")} windows {h118["windows_complete"]} of {h118["windows_sampled"]}')

rows = [json.loads(x) for x in WIN.read_text().splitlines()]
F = dict(windows=len(rows), actions=sum(r['actions'] for r in rows), no_O=sum(r['actions'] - (len(r['roster']) - 1) for r in rows),
         nL=sum((len(r['roster']) - 1) * len(r['outside']) for r in rows))
say(f'FORWARDS windows {F["windows"]} main_with_O {F["actions"]} N2_without_O {F["no_O"]} N1 {F["nL"]}')
say(f'FORWARDS zero_R {F["nL"]} zero_V_without_O {F["no_O"]} reading_subset {2 * F["nL"] + 2 * F["no_O"]} curves {6 * F["nL"]}')
for tag, h in (('133', h133), ('118', h118)):
    p = h['hours_per_pass_with_landed']
    say(f'RATE {tag} ' + ' '.join(f'{k} {v:.2f}' for k, v in h['rate_forwards_per_s'].items()))
    say(f'PASS_HOURS {tag} ' + ' '.join(f'{k} {v:.2f}' for k, v in p.items()))
    for o in ('without_O', 'with_O'):
        zero = p['gate_R'] + p[f'gate_V_{o}']
        pos = p['N1'] + p['N1b'] + 2 * p[f'N2_{o}']
        curve = 3 * (p['N1'] + p['N1b'])
        say(f'SEED_HOURS {tag} {o} zero {zero:.2f} reading_subset {pos:.2f} curves {curve:.2f} zero_plus_subset {zero + pos:.2f} '
            f'all {zero + pos + curve:.2f}')
        say(f'THREE_SEEDS {tag} {o} zero_plus_subset {3 * (zero + pos):.2f} two_cards_wall_h {1.5 * (zero + pos):.2f} '
            f'all {3 * (zero + pos + curve):.2f} with_own_main {3 * (zero + pos + p["M"]):.2f} two_cards_wall_h {1.5 * (zero + pos + p["M"]):.2f}')
    say(f'SPLIT {tag} R_side_without_O {p["gate_R"] + p["N1"] + p["N1b"]:.2f} V_side_without_O {p["gate_V_without_O"] + 2 * p["N2_without_O"]:.2f}')
p118, p133 = (h['hours_per_pass_with_landed'] for h in (h118, h133))
say('RATIO_118_OVER_133 ' + ' '.join(f'{k} {p118[k] / p133[k]:.3f}' for k in p118))
setup = sum(s['setup_mean_s'] * sum(1 for r in rows if s['L'][0] <= len(r['outside']) <= s['L'][1]) for s in h118['per_stratum'])
spf = max(s['spf']['main_0'] for s in h118['per_stratum'])
say(f'S0_ONLY_118 forwards {F["windows"]} setup_s {setup:.0f} model_and_input_s {F["windows"] * spf:.0f} minutes {(setup + F["windows"] * spf) / 60:.1f}')
share = 75 / 58756
say(f'S0_EXPECTED_OVER if the S0 rate equals the all-action rate {share:.7f}: {F["windows"] * share:.2f} windows of {F["windows"]}; '
    f'if it equals the deletion rate 8/2469: {F["windows"] * 8 / 2469:.2f}')

b = h118['standin_r2_bytes_per_row']
GB = 1e9
for o, act in (('without_O', F['no_O']), ('with_O', F['actions'])):
    zero = F['nL'] * b['N1_0'] + act * b['N2_0']
    pos = F['nL'] * (b['N1_0.1'] + b['N1b_0.1']) + act * (b['N2_0.01'] + b['N2_0.1'])
    cur = 3 * F['nL'] * (b['N1_0.1'] + b['N1b_0.1'])
    say(f'STORAGE_GB {o} zero {zero / GB:.2f} reading_subset {pos / GB:.2f} zero_plus_subset {(zero + pos) / GB:.2f} curves {cur / GB:.2f} '
        f'own_main {F["actions"] * b["main_0"] / GB:.2f}')
say(f'STORAGE_GB R_side {F["nL"] * (b["N1_0"] + b["N1_0.1"] + b["N1b_0.1"]) / GB:.2f} V_side_without_O '
    f'{F["no_O"] * (b["N2_0"] + b["N2_0.01"] + b["N2_0.1"]) / GB:.2f}')
out_path.write_bytes(('\n'.join(lines) + '\n').encode())
