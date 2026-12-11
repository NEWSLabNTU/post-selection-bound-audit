#!/usr/bin/env python3
"""CL992-S3 phase A: peak-space estimates, pause lines, 142 memory reserve and writer process count.

Every input is read from a saved file (server console records of step 1, CL211's final_aggregate.json, package r3)
and printed with its source; every derived number is printed with its formula.  Writes records/LINES_RESERVE.txt.
Run:  python -I -B lines_reserve.py <T5 root>
"""
import json
import math
import re
import sys
from pathlib import Path

T5 = Path(sys.argv[1])
PKG = T5 / 'cl992_wayformer_womd_training_package'
REC = PKG / 's3_exec' / 'phase_a' / 'records'
OUT = REC / 'LINES_RESERVE.txt'
lines = []


def say(s=''):
    lines.append(s)
    print(s)


def find_line(path, pattern):
    """(line number, line) of the single line of `path` matching regex `pattern`; refuses 0 or >1 matches."""
    hits = [(i, l) for i, l in enumerate(path.read_text(encoding='utf-8').splitlines(), 1) if re.search(pattern, l)]
    if len(hits) != 1:
        raise SystemExit('LOCATOR %s in %s: %d matches' % (pattern, path, len(hits)))
    return hits[0]


def num(s):
    return int(s.replace(',', ''))


# ---- inputs -------------------------------------------------------------------------------------------------
agg_path = T5 / 'cl211_womd_train_repilot' / 'final_aggregate.json'
agg = json.loads(agg_path.read_text(encoding='utf-8'))
shards = agg['shards']
assert len(shards) == 100, len(shards)
conv_bytes = sum(s['conversion']['output_bytes'] for s in shards)
samples_total = sum(s['samples'] for s in shards)
autobot_cache_bytes = sum(s['cache_bytes'] for s in shards)
s8 = [s for s in shards if s['shard'] == '00008'][0]
say('INPUT converted_v2 bytes = sum of conversion.output_bytes over 100 shards = %d  [%s]' % (conv_bytes, agg_path.name))
say('INPUT AutoBot samples total = %d ; AutoBot cache_bytes total = %d ; shard 00008 samples = %d, conversion.output_bytes = %d  [%s]'
    % (samples_total, autobot_cache_bytes, s8['samples'], s8['conversion']['output_bytes'], agg_path.name))

r3 = PKG / 'WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md'
ln, txt = find_line(r3, r'原始缓存估约 735,790,899,206 B')
raw_est = num(re.search(r'原始缓存估约 ([0-9,]+) B', txt).group(1))
lzf_est = num(re.search(r'lzf 后约 ([0-9,]+) B', txt).group(1))
say('INPUT r3 raw-cache estimate = %d B, lzf estimate = %d B  [r3 line %d]' % (raw_est, lzf_est, ln))
per_record = raw_est / samples_total
say('DERIVED Wayformer bytes per record implied by r3 = raw_est / AutoBot samples = %.1f B' % per_record)
est_00008 = math.ceil(per_record * s8['samples'])
say('DERIVED one Wayformer 00008 root = bytes per record x 00008 samples = %d B' % est_00008)


def df_line(path, mount, time_pat):
    text = path.read_text(encoding='utf-8', errors='replace').splitlines()
    rows = [l for l in text if l.split() and l.split()[-1] == mount and len(l.split()) >= 6]
    times = [l for l in text if re.match(time_pat, l)]
    if len(rows) != 1 or not times:
        raise SystemExit('LOCATOR df %s in %s: rows=%d times=%d' % (mount, path.name, len(rows), len(times)))
    f = rows[0].split()
    return int(f[-3]), times[0].strip()


def free_avail(path):
    rows = [l for l in path.read_text(encoding='utf-8', errors='replace').splitlines() if l.startswith('Mem:')]
    if len(rows) != 1:
        raise SystemExit('LOCATOR Mem: in %s: %d' % (path.name, len(rows)))
    f = rows[0].split()
    return int(f[1]), int(f[-1])


TP = r'^20[0-9]{2}-[0-9]{2}-[0-9]{2}T'
a142, t142a = df_line(REC / 's1_142_a.console.txt', '/tmp3', TP)
c142, t142c = df_line(REC / 's1_142_c.console.txt', '/tmp3', TP)
h142, _ = df_line(REC / 's1_142_a.console.txt', '/home', TP)
tot142, memavail142 = free_avail(REC / 's1_142_c.console.txt')
e241, t241 = df_line(REC / 's1_241_d.console.txt', '/mnt/evo', TP)
e241a, t241a = df_line(REC / 's1_241_a.console.txt', '/mnt/evo', TP)
_, memavail241 = free_avail(REC / 's1_241_c.console.txt')
p2159 = T5 / 'cl471_wayformer_training' / 'remote' / 'ssh142_log' / '2159_10.2.15.142' / 'stdout.txt'
l2159 = p2159.read_text(encoding='utf-8').splitlines()
m = re.search(r'"free_bytes": ([0-9]+)', l2159[3])
t0 = re.search(r'"at": "([^"]+)"', l2159[5]).group(1)
f0 = int(m.group(1))
say('INPUT 142 /tmp3 available: %d at %s [ssh142_log 2159 lines 4,6]; %d at %s [#2164]; %d at %s [#2166]'
    % (f0, t0, a142, t142a, c142, t142c))
say('INPUT 142 /home available %d [#2164]; 142 memory total %d, available %d [#2166]' % (h142, tot142, memavail142))
say('INPUT 241 /mnt/evo available: %d at %s [#6112]; %d at %s [#6116]; 241 memory available %d [#6115]'
    % (e241a, t241a, e241, t241, memavail241))

from datetime import datetime
dt = (datetime.fromisoformat(t142c) - datetime.fromisoformat(t0)).total_seconds()
rate = (f0 - c142) / dt
say('DERIVED 142 /tmp3 decrease by other users = (%d - %d) / %.1f s = %.0f B/s = %.1f GB/day (no write of this task in the window)'
    % (f0, c142, dt, rate, rate * 86400 / 1e9))

# ---- 142 /tmp3 -----------------------------------------------------------------------------------------------
LOGS = 5 * 10**9
peak_base = conv_bytes + raw_est + 2 * est_00008 + lzf_est + LOGS
peak_upper = conv_bytes + raw_est + 2 * est_00008 + raw_est + LOGS
say()
say('142 /tmp3 PEAK (base)  = converted copy + raw cache + two independent 00008 roots + lzf + logs/temp 5e9')
say('                       = %d + %d + 2x%d + %d + %d = %d B' % (conv_bytes, raw_est, est_00008, lzf_est, LOGS, peak_base))
say('142 /tmp3 PEAK (upper) = same with lzf taken as large as the raw cache (no compression credit)')
say('                       = %d B   <- the estimate used for the line check' % peak_upper)
line142 = math.ceil(7 * 86400 * rate / 1e10) * 10**10
say('142 /tmp3 PAUSE LINE   = ceil to 10 GB of 7 days x observed decrease by other users = %d B' % line142)
say('   basis: when this task pauses at the line, the other jobs on /tmp3 keep at least 7 days of their observed growth.')
say('   check at step-1 reading: available %d >= peak_upper + line %d : %s (margin %d B)'
    % (c142, peak_upper + line142, c142 >= peak_upper + line142, c142 - peak_upper - line142))

# ---- 142 memory ----------------------------------------------------------------------------------------------
used = tot142 - memavail142
reserve = math.ceil(2 * used / 1e10) * 10**10
say()
say('142 MEMORY RESERVE     = ceil to 10 GB of 2 x memory not available at #2166 = 2 x (%d - %d) -> %d B' % (tot142, memavail142, reserve))
say('   basis: every job running at step 1 could double its footprint before this task pauses.')
say('   check at step-1 reading: available %d >= reserve %d : %s' % (memavail142, reserve, memavail142 >= reserve))

# ---- 241 /mnt/evo --------------------------------------------------------------------------------------------
peak241 = 10**9
line241 = 10 * peak241
say()
say('241 /mnt/evo PEAK      = 1e9 B: 00008 reconversion %d B + per-file digest list + AutoBot key list + logs, rounded up'
    % s8['conversion']['output_bytes'])
say('241 /mnt/evo PAUSE LINE = 10 x peak = %d B' % line241)
say('   basis: this task\'s writes on 241 stay at most 10%% of what remains free at the line; the borrowed 70 GB line of CL211 is not used.')
say('   observed change by other users between #6112 and #6116: %d B' % (e241a - e241))
say('   check at step-1 reading: available %d >= peak + line %d : %s' % (e241, peak241 + line241, e241 >= peak241 + line241))

# ---- PC ------------------------------------------------------------------------------------------------------
say()
say('PC relay disk: none. The relay streams 241 -> PC -> 142 with no PC staging (xfer_batch.sh pattern); only ledgers and')
say('   receipts (< 0.2 GB) are written under s3_exec\\. No PC pause line is proposed.')

# ---- writer processes ----------------------------------------------------------------------------------------
say()
say('WRITER PROCESSES at the start of step 6: 4.')
say('   basis: CL211 started up to 8 shard processes on 241 (24 cores); 142 has 80 cores with load 16-18 at step 1 and two')
say('   jobs whose throttle limit is 10%; the per-process peak memory of the 32-slot writer on 142 is not measured yet.')
say('   Step 5 (two independent 00008 processes) records each VmHWM; step 6 then starts with')
say('   n = min(4, floor((MemAvailable - reserve) / (2 x max VmHWM))) and does not exceed 4 without a new record.')
say('   Throttle: one fewer process per 10%% breach window, pause at 0, as dispatch section 4 says.')
OUT.write_text('\n'.join(lines) + '\n', encoding='utf-8')
print('WROTE', OUT)
