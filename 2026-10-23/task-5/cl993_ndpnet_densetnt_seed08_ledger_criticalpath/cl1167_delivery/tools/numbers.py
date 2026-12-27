"""Numbers of the CL1167 delivery, each from a stored record. Usage: python -B numbers.py <out.txt, new>"""
import re, sys
from pathlib import Path
CP = Path(__file__).resolve().parents[2]; R = CP / 'n0_entry/records'; out = []
txt = lambda p: Path(p).read_text(encoding='utf-8', errors='replace')
rate = float(re.search(r'^D 2 processes per_s ([\d.]+) ', txt(CP / 'cl1147_118_abd/outputs/NUMBERS_ABD_01.txt'), re.M).group(1)); seed, n1 = 3299254, 2996460
out.append(f'MAIN forwards_per_seed {seed} three {3 * seed} per_s_per_card {rate} hours_per_seed_two_cards {seed / rate / 2 / 3600:.2f} hours_three {3 * seed / rate / 2 / 3600:.2f} minutes_per_shard {seed / 12 / (rate / 2) / 60:.0f}')
p = txt(R / 'cl1167_probe_main_01'); w = txt(R / 'cl1167_checker_walk_01'); size = {m[0]: int(m[1]) for m in re.findall(r'runs/(b_\d)/ (\d+) windows', p)}; rows = {f'b_{m[0]}': int(m[1]) for m in re.findall(r'^CASE real_b(\d) exit 3 .*?"rows": (\d+),', w, re.M)}
assert set(size) == set(rows) and len(size) == 5; hi = max(size[k] / rows[k] for k in size); lo = 29752688640 / (3 * n1)
first = int(re.search(r'^(\d+) +3936290357248 /$', txt(R / 'cl1167_space118_01'), re.M).group(1)); free = int(re.search(r'; free / (\d+); done 0$', txt(R / 'cl1167_rehearse_main_02'), re.M).group(1))
out.append(f'DISK bytes_per_row low {lo:.0f} high {hi:.0f} GB_per_seed {seed * lo / 1e9:.2f} to {seed * hi / 1e9:.2f} GB_three_high {3 * seed * hi / 1e9:.2f} free_1129_GB {first / 1e9:.2f} free_1151_GB {free / 1e9:.2f} swing_GB {(first - free) / 1e9:.2f} four_shards_GB {seed * hi / 3 / 1e9:.2f} above_line_30_GB {free / 1e9 - 30:.2f} seeds_that_fit {(free / 1e9 - 30) / (seed * hi / 1e9):.2f}')
L = CP.parent / 'cl131_post_seed2_tools/phase_b/ssh_log'; import datetime as dt
T = lambda x: dt.datetime.fromisoformat(x); start = T('2026-12-14T11:31:15+08:00'); pts = []
for n in (7721, 7726):
    x = txt(L / f'{n}_10.4.42.243/stdout.txt'); pts.append((T(re.search(r'^(2026-12-14T11:\S+)$', x, re.M).group(1)), int(re.search(r'a_20261006_p1_t1/? (\d+)$', x, re.M).group(1))))
slow, fast = pts[0][1] / (pts[0][0] - start).total_seconds(), (pts[1][1] - pts[0][1]) / (pts[1][0] - pts[0][0]).total_seconds(); lag = dt.timedelta(seconds=203)
assert f'{start:%H:%M:%S}' in txt(L / '7726_10.4.42.243/stdout.txt')
out.append(f'PASS243 windows {pts[0][1]} at {pts[0][0]:%H:%M:%S} and {pts[1][1]} at {pts[1][0]:%H:%M:%S} minutes_per_pass {5858 / fast / 60:.0f} to {5858 / slow / 60:.0f} six_passes_end_PC_time {start + lag + dt.timedelta(seconds=6 * 5858 / fast):%H:%M} to {start + lag + dt.timedelta(seconds=6 * 5858 / slow):%H:%M}')
d = [dict(zip(m.split()[2::2], map(int, m.split()[3::2]))) for m in re.findall(r'^(PART .*)$', txt(R / 'cl1148_dry_02'), re.M)]; assert len(d) == 12
s = lambda k: sum(x[k] for x in d)
two = re.findall(r'^(2026-12-14T11:2\S+)$', txt(R / 'cl1148_dry_02'), re.M); assert len(two) == 2; secs = f'{(T(two[1]) - T(two[0])).total_seconds():.0f}'
out.append(f"DRY roots {s('roots')} records {s('records')} selected {s('selected')} actors {s('actors')} actors_invalid_with_size {s('actors_invalid_with_size')} actors_negative_size {s('actors_negative_size')} centre_invalid_with_size {s('centre_invalid_with_size')} records_only_the_pack_shows_it {s('records_only_the_pack_shows_it')} records_limit_over_2mm {s('records_limit_over_2mm')} seconds_118 {secs} largest_limit_um {max(x['largest_limit_um'] for x in d)}")
c = re.findall(r'^CASE real_b\d exit 3 .*?"windows": (\d+), "rows": (\d+),.*?"keys_failed": \[\], "values_failed": 0, "identity_failed": \[\], ', w, re.M); out.append(f'WALK runs {len(c)} windows {sum(int(x[0]) for x in c)} rows {sum(int(x[1]) for x in c)} keys values identity good')
t = txt(CP / 'dense_main118/outputs/test_main_job_05.txt'); out.append(f"STANDIN cases {len(re.findall(r'^(?:PASS|FAIL) ', t, re.M))} passed {len(re.findall(r'^PASS ', t, re.M))} {t.strip().splitlines()[-1]}")
Path(sys.argv[1]).open('x', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n'); print('\n'.join(out))
