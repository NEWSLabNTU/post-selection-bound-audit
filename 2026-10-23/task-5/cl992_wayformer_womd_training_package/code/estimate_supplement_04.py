"""CL992 r2: 142 disk footprint of the three persistent parts (transferred converted_v2 + raw Wayformer cache + lzf copy), from stored outputs.
usage: python -I -B estimate_supplement_04.py <T5 root>
Reads: CL211 report line 12 (converted_v2 bytes), records/ESTIMATE_OUTPUT_02.txt line 13 (raw cache bytes),
records/ESTIMATE_SUPPLEMENT_01.txt line 3 (lzf bytes). Prints one ESTIMATE line; excludes the two independent 00008 copies,
temporary files, checkpoints and other jobs' reserve.
"""
import os, re, sys

t5 = sys.argv[1]
pkg = os.path.join(t5, 'cl992_wayformer_womd_training_package')


def line(path, n):
    with open(path, encoding='utf-8') as f:
        return f.read().replace('\r', '').split('\n')[n - 1]


conv = int(re.search(r'converted_v2 共 ([\d,]+) B', line(os.path.join(t5, 'cl211_womd_train_repilot', 'REPORT_CL211.md'), 12)).group(1).replace(',', ''))
raw = int(re.search(r'(\d+)$', line(os.path.join(pkg, 'records', 'ESTIMATE_OUTPUT_02.txt'), 13).strip()).group(1))
lzf = int(re.search(r'(\d+)$', line(os.path.join(pkg, 'records', 'ESTIMATE_SUPPLEMENT_01.txt'), 3).strip()).group(1))
print('INPUT converted_v2 bytes', conv, '| raw cache bytes', raw, '| lzf bytes', lzf)
print('ESTIMATE 142 persistent bytes converted plus raw plus lzf', conv + raw + lzf)
