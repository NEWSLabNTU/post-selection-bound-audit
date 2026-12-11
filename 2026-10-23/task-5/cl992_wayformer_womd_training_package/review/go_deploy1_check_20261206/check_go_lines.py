"""Recompute the CL992-S3 LINES_RESERVE arithmetic and hold the GO_PHASE_B readings against it (read-only reviewer tool).
Inputs are typed from LINES_RESERVE.txt lines 1-9, #2166/#2194/#2197/#6139 stdout as printed; the script only does arithmetic.
Usage: python -I -B -X utf8 check_go_lines.py"""
import math

conv = 33920772455            # LINES_RESERVE line 1
autobot_samples = 486484      # line 2
s00008_samples = 4722         # line 2
raw_est = 735790899206        # line 3
lzf_est = 109868732150        # line 3
logs = 5_000_000_000          # line 12

bpr = raw_est / autobot_samples
root08 = round(bpr * s00008_samples)
print('bytes per record', round(bpr, 1), 'one 00008 root', root08, '(file says 7141868235)')
base = conv + raw_est + 2 * 7141868235 + lzf_est + logs
upper = conv + raw_est + 2 * 7141868235 + raw_est + logs
print('peak base', base, '(file 898864140281)', 'peak upper', upper, '(file 1524786307337)')

t0, a0 = 11 * 3600 + 2 * 60 + 25.796, 2659377291264   # #2159 11:02:25.796
t1, a1 = 16 * 3600 + 24 * 60 + 44, 2643261190144       # #2166 16:24:44
rate = (a0 - a1) / (t1 - t0)
print('window s', round(t1 - t0, 1), 'rate B/s', round(rate), 'GB/day', round(rate * 86400 / 1e9, 1))
pause = math.ceil(7 * rate * 86400 / 1e10) * 10_000_000_000
print('pause line', pause, '(file 510000000000)', 'peak+line', upper + pause, '(file 2034786307337)')

mem_total, mem_av_2166 = 534872088576, 490211815424
reserve = math.ceil(2 * (mem_total - mem_av_2166) / 1e10) * 10_000_000_000
print('reserve', reserve, '(file 90000000000)')

# readings at GO and at deploy
av_2194, memav_2194 = 2635921174528, 451681783808       # #2194 20:39:17
t2 = 20 * 3600 + 39 * 60 + 17
print('#2194 /tmp3 margin over peak+line', av_2194 - (upper + pause))
rate2 = (a1 - av_2194) / (t2 - t1)
print('#2166->#2194 /tmp3 decrease B/s', round(rate2), 'GB/day', round(rate2 * 86400 / 1e9, 1), 'window s', t2 - t1)
print('#2194 memory not available', mem_total - memav_2194, 'reserve covers it once more:', reserve >= mem_total - memav_2194)
av_2197, memav_2197 = 2635943100416, 445111296000       # #2197 21:00:26
print('#2197 /tmp3 above deploy line 510e9:', av_2197 > 510_000_000_000, 'above peak+line:', av_2197 >= upper + pause,
      'margin', av_2197 - (upper + pause))
print('#2197 memory not available', mem_total - memav_2197, 'available >= reserve:', memav_2197 >= reserve)
evo = 54508478464                                       # #6139 20:29:32
print('241 /mnt/evo margin over 11e9', evo - 11_000_000_000)
