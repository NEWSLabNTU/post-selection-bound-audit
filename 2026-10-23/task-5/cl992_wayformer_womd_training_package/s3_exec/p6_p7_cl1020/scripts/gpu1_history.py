"""Readings of 241 GPU1 in this PC's ssh records (folders NNNN_10.4.42.241 from 7050 on; only stdout files are read, only lines of nvidia-smi's own output or
of my observer are used).  Prints time of the record's end, number, and per process pid/name/MiB on GPU 1."""
import re
from pathlib import Path
D = Path(__file__).resolve().parents[4] / 'cl131_post_seed2_tools/phase_b/ssh_log'
n = 0
for d in sorted((x for x in D.iterdir() if x.is_dir() and re.fullmatch(r'\d+_10\.4\.42\.241', x.name) and int(x.name.split('_')[0]) >= 7050), key=lambda x: int(x.name.split('_')[0])):
    for f in d.iterdir():
        if 'stdout' not in f.name:
            continue
        t = f.read_text(encoding='utf-8', errors='replace')
        for part in re.split(r'(?=\w{3} \w{3} +\d+ \d\d:\d\d:\d\d 2026)', t):
            procs = re.findall(r'^\|\s+1\s+N/A\s+N/A\s+(\d+)\s+C\s+(\S+)\s+(\d+)MiB', part, re.M)
            if not procs:
                continue
            n += 1
            print(part[8:19], d.name.split('_')[0], '  '.join('%s %s %s' % (p, 'OTHER' if 'WC' in name or 'ynecheng' in name else name[-22:], mb) for p, name, mb in procs))
print(n, 'readings')
