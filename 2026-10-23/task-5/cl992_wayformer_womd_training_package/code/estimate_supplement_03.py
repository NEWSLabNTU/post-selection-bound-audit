"""CL992 supplement 03: relay hours at the measured local->142 rates, and single-process lzf repack hours; writes nothing.
usage: python -I -B estimate_supplement_03.py <T5 root>
Sources: CL463 report line 57 (local->142 MiB/s, two runs); CL211 final_summary.json (converted bytes);
CL465 report line 15 (batch 0001 raw bytes) and line 39 (single-process repack seconds);
ESTIMATE_OUTPUT_02 line 13 (raw cache estimate).
"""
import json, os, re, sys

T5 = sys.argv[1]
P = lambda *a: os.path.join(T5, *a)

def line(path, n):
    with open(path, encoding='utf-8', errors='backslashreplace') as f:
        for i, s in enumerate(f, 1):
            if i == n:
                return s.rstrip('\n')
    raise SystemExit('line %d missing in %s' % (n, path))

s = line(P('cl463_a100_survey', 'REPORT_CL463.md'), 57)
rates = [float(x) for x in re.findall(r'(\d+\.\d+) MiB/s', s)]
print('CL463 line 57 local->142 MiB/s', rates)
conv = json.load(open(P('cl211_womd_train_repilot', 'final_summary.json'), encoding='utf-8'))['converted_total_bytes']
print('CL211 converted_total_bytes', conv)
for r in sorted(rates):
    print('ESTIMATE relay hours local->142 leg at', r, 'MiB/s', round(conv / (r * 1048576) / 3600, 2))

raw0001 = int(re.search(r'第 0001 批 ([\d,]+) B', line(P('cl465_a100_repack', 'REPORT_CL465.md'), 15)).group(1).replace(',', ''))
sec = float(re.search(r'重新打包 (\d+\.\d+) s', line(P('cl465_a100_repack', 'REPORT_CL465.md'), 39)).group(1))
rate = raw0001 / sec
print('CL465 batch 0001 raw bytes', raw0001, 'repack seconds', sec, 'bytes/s', round(rate))
est = int(line(P('cl992_wayformer_womd_training_package', 'records', 'ESTIMATE_OUTPUT_02.txt'), 13).split()[-1])
print('ESTIMATE single-process lzf repack hours for', est, 'raw bytes', round(est / rate / 3600, 2))
