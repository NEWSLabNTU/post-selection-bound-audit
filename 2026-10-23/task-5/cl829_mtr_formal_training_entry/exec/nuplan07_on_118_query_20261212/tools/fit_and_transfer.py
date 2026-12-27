"""Margins, transfer times and epoch times for the question CL1024-B.  Every input is read from a stored record; nothing is sent anywhere.
usage: python -B fit_and_transfer.py T5"""
import re
import sys
from pathlib import Path

T5 = Path(sys.argv[1])
HERE = Path(__file__).resolve().parent.parent


def one(path, pattern):
    found = re.findall(pattern, Path(path).read_text(encoding='utf-8', errors='replace'))
    if not found:
        raise SystemExit('NOT FOUND %s in %s' % (pattern, path))
    return found[0]


read142 = HERE / 'records/read_142_peak_and_inputs_out.txt'
allocated, reserved = (int(x) for x in one(read142, r'"max_memory_allocated":(\d+),"max_memory_reserved":(\d+)'))
used = int(one(T5 / 'cl471_wayformer_training/remote/ssh142_log/2282_10.2.15.142/stdout.txt', r'GPU-548f003a[^,]*, (\d+) MiB'))
cl823 = T5 / 'cl823_118_mtr_short_test/exec/DELIVERY_CL823_118_MTR_STEP_TIME_20261201.md'
total = int(one(cl823, r'CUDA reported ([\d,]+) B').replace(',', ''))
short = int(one(T5 / 'cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/short_results.json', r'"max_memory_reserved": (\d+)'))
M, G = 2 ** 20, 2 ** 30
other = used - reserved / M
print('MEM allocated %.1f MiB %.2f GiB' % (allocated / M, allocated / G))
print('MEM reserved %.1f MiB %.2f GiB' % (reserved / M, reserved / G))
print('MEM reserved in the 16-batch short run %.2f GiB, growth over 40 epochs %.2f GiB' % (short / G, (reserved - short) / G))
print('MEM whole card during training %d MiB, outside the allocator %.0f MiB' % (used, other))
print('MEM 4090 total seen by CUDA %.1f MiB %.2f GiB' % (total / M, total / G))
print('MEM margin with the same reserved amount %.0f MiB (%.1f percent)' % (total / M - used, 100 * (total / M - used) / (total / M)))
print('MEM margin by tensors only %.2f GiB' % ((total / M - allocated / M - other) / 1024))

text = read142.read_text(encoding='utf-8', errors='replace')
rates = []
for e, size, t0, size2, t1 in re.findall(r'EPOCH (\d+) (\d+) (\d+) (\d+) (\d+)', text):
    if size != size2:
        raise SystemExit('size differs at epoch ' + e)
    rates.append(int(size) / (int(t1) - int(t0)) / 1e6)
data = int(one(read142, r'(\d{12})\t/tmp3/thsxw_mtr_formal/nuplan_142_inputs'))
print('DATA %d bytes %.1f GB' % (data, data / 1e9))
print('COPY 142 to lab drive, from %d replicas (interval includes the digest pass): %.1f to %.1f MB/s' % (len(rates), min(rates), max(rates)))
print('COPY direct %.1f to %.1f h' % (data / max(rates) / 1e6 / 3600, data / min(rates) / 1e6 / 3600))
supp07 = T5 / 'cl722_mtr_trial_dispatch/DELIVERY_CL722_SUPPLEMENT_07_STATUS_READBACK_20261201_r2.md'
send, check = (float(x) for x in one(supp07, r'实测发送 \*\*([\d.]+) MB/s\*\*、校验 \*\*([\d.]+) MB/s\*\*'))
slow = float(one(T5 / 'cl858_handoff_wayformer_review_4/nuplan_142_short/GATE_CL722_NUPLAN_LANDING_FOR_CL829.md', r'give ([\d.]+) MiB/s')) * M / 1e6
print('RELAY over the PC: send %.2f to %.2f MB/s, check %.2f MB/s: %.1f to %.1f h without stops' % (slow, send, check, (data / send + data / check) / 3.6e9, (data / slow + data / check) / 3.6e9))

samples = 705832
compute = float(one(cl823, r'\*\*([\d.]+) ms/sample\*\*'))
gate820 = T5 / 'cl820_labdrive_loader/GATE_CL820_LABDRIVE_LOADER.md'
lo, hi = (float(x) for x in one(gate820, r'每秒 ([\d.]+)–([\d.]+) 条'))
print('EPOCH compute only on the 4090 %.2f h, 40 epochs %.1f h' % (samples * compute / 3.6e6, 40 * samples * compute / 3.6e6))
print('EPOCH supply from the lab drive %.2f to %.2f h, 40 epochs %.1f to %.1f h' % (samples / hi / 3600, samples / lo / 3600, 40 * samples / hi / 3600, 40 * samples / lo / 3600))
print('DONE')
