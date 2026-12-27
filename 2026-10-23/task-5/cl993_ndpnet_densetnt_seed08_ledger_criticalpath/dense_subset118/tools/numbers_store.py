"""Numbers of the storage plan, from the records. Prints one line per number."""
import re
from pathlib import Path
CP = Path(__file__).resolve().parents[2]; rec = (CP / 'n0_entry/records/cl1187_store_test_01').read_text(encoding='utf-8'); hrs = (CP / 'noise118_readiness/HOURS118_20261213.txt').read_text(encoding='utf-8')
seed_gb = float(re.search(r'^STORAGE_GB without_O zero [\d.]+ reading_subset ([\d.]+)', hrs, re.M).group(1)); by, w, r = re.search(r'real\.sqlite (\d+) \w{64} .* write (\d+) s read back (\d+) s', rec).groups(); per_gb = (int(w) + int(r)) / (int(by) / 1e9)
k, seed_h = 48, 12 + 53 / 60  # 12-15 22:22 to 12-16 11:15 in SCHEDULE_118.txt
s = seed_gb / k; print(f'SHARD shards_per_seed {k} GB_each {s:.2f} in_memory_four {4 * s:.1f} GB')
print(f'TIME store_s_per_GB {per_gb:.1f} store_s_per_shard {per_gb * s:.0f} minutes_per_process_and_seed {per_gb * s * k / 4 / 60:.0f}'); print(f'LOSS one_shard_h {seed_h * 4 / k:.2f} if the host restarts, four shards at most')
read = int(by) / 1e6 / int(r); print(f'REREAD MB_per_s {read:.1f} minutes_per_seed {seed_gb * 1e3 / read / 60:.0f}')
free = int(re.search(r'^\s*(\d+) /$', rec, re.M).group(1)) / 1e9; print(f'LOCAL free_now_GB {free:.1f} main_rewrite_left_GB {32 * .9228:.1f} then {free - 32 * .9228:.1f} above_the_30_GB_line {free - 32 * .9228 - 30:.1f} eight_shards_GB {8 * s:.1f}')
