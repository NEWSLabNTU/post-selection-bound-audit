"""Extra numbers for SERVER_WORK_TO_1229_20261211.md (adds to server_list_numbers_20261211.py, which is kept as run).

From saved files only:
  n0_entry/outputs/HOURS_FIRST_HOUR_20261211.json      entry-inferred hours (first-hour timing, landed record)
  dense07_concurrency/records/server_14_both.txt       06 and 07 ledger launch times, 06 finished_at
  n0_entry/records/status_first_hour_01_d.txt          07 finished_at, 133 free bytes at 12-11 15:11
  n0_entry/records/ckpt_list133_01.txt                  ledger folder bytes on 133
  n0_entry/outputs/STORAGE_SIM_20261208.txt             page-level storage simulation (64 KB pages)
Usage: python -B server_list_numbers_20261211_02.py OUT_TXT
"""
import datetime as dt, json, re, sys
from pathlib import Path

CP = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CP / 'dense07_concurrency' / 'tools'))
import readings as rd  # noqa: E402

out = []


def say(s):
    out.append(s); print(s, flush=True)


T = dt.datetime.fromisoformat
h = json.loads((CP / 'n0_entry/outputs/HOURS_FIRST_HOUR_20261211.json').read_text())
M = h['hours_per_pass_with_landed']['M']
A3 = h['three_seeds_with_landed']['A_with_O']
A3n = h['three_seeds_with_landed']['A_without_O']
j = rd.load(CP / 'dense07_concurrency/records/server_14_both.txt')
l06, l07 = j['ledgers']['20261006'], j['ledgers']['20261007']
s133 = (CP / 'n0_entry/records/status_first_hour_01_d.txt').read_text(encoding='utf-8', errors='replace')
f07 = T(re.search(r'finished_at\.txt (\S+)', s133).group(1))
d06 = (T(l06['finished_at.txt']) - T(l06['launch']['time'])).total_seconds() / 3600
d07 = (f07 - T(l07['launch']['time'])).total_seconds() / 3600
say(f'entry-inferred main pass M {M:.3f} h; measured ledgers 06 {d06:.3f} h, 07 {d07:.3f} h')
r06, r07 = d06 / M, d07 / M
say(f'ratio measured ledger / entry-inferred M: 06 {r06:.3f}, 07 {r07:.3f}')
say(f'three DenseTNT seeds option A with O: entry-inferred {A3:.1f} h; scaled by the ratios {A3 * r06:.1f} to {A3 * r07:.1f} h '
    f'= {A3 * r06 / 24:.2f} to {A3 * r07 / 24:.2f} d (alternative estimate: assumes the noise runs go at the ledgers\' measured per-forward time)')
say(f'three DenseTNT seeds option A without O: entry-inferred {A3n:.1f} h; scaled {A3n * r06:.1f} to {A3n * r07:.1f} h')
avail = int(re.findall(r'/dev/nvme1n1p1\s+\d+\s+\d+\s+(\d+)\s+\d+%\s+/mnt/p5plus', s133)[-1])
ck = (CP / 'n0_entry/records/ckpt_list133_01.txt').read_text(encoding='utf-8', errors='replace')
led = {m.group(1): int(m.group(2)) for m in re.finditer(r'ledger_densetnt_(\d+): 1 sqlite; (\d+) B', ck)}
say(f'133 ledger folders: ' + ', '.join(f'{k} {v:,} B' for k, v in led.items()))
sim = (CP / 'n0_entry/outputs/STORAGE_SIM_20261208.txt').read_text(encoding='utf-8')
a64 = [float(x) for x in re.findall(r'65536.*?option A with O[^\d]*([\d.]+) GB', sim)]
est_a = h['storage_per_seed_with_landed']['option_A_with_O_GB']
say(f'noise option A with O per seed: estimator {est_a:.2f} GB; storage simulation (64 KB pages) values found {a64}')
need = led['20261007'] / 1e9 + est_a
say(f'133 /mnt/p5plus available {avail / 1e9:.2f} GB; DenseTNT 08 ledger (taken as the 07 folder size) + one seed of noise A with O '
    f'= {led["20261007"] / 1e9:.2f} + {est_a:.2f} = {need:.2f} GB')
say(f'133 shortfall for that pair at the 12-11 15:11 reading: {need - avail / 1e9:.2f} GB')
Path(sys.argv[1]).write_text('\n'.join(out) + '\n', encoding='utf-8')
