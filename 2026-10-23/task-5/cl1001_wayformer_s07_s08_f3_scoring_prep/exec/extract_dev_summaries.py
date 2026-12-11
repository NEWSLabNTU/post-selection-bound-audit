"""CL1001: extract the six SUMMARY.json files (placebo s06/s07/s08, FDE s06/s07/s08) from the saved collect stdout,
checking each against the sha256sum line printed on 241. Replaces the SUMMARY part of reconcile_dev_reads.py (e06e6f91),
whose per-directory split dropped the newline after the last digest line of each directory, so only the last
directory's SUMMARY matched. Reads the saved stdout only; touches no log. New files only.
usage: python -B extract_dev_summaries.py COLLECT_STDOUT OUT_DIR"""
import hashlib
import re
import sys
from pathlib import Path

text = Path(sys.argv[1]).read_bytes().decode('utf-8')
out = Path(sys.argv[2])
out.mkdir()
ok = True
for root, tag in (('/home/thsxw/cl1001_placebo_real_01', 'placebo'), ('/home/thsxw/cl1001_fde_explore_01', 'fde')):
    for s in ('s06', 's07', 's08'):
        path = f'{root}/{s}/SUMMARY.json'
        m = re.search(r'^-- SUMMARY\.json\n((?:(?!\n-- |\n== ).)*?)\n([0-9a-f]{64})  ' + re.escape(path) + r'$',
                      text, re.M | re.S)
        data = None
        if m:
            for cand in (m.group(1).encode('utf-8'), (m.group(1) + '\n').encode('utf-8')):
                if hashlib.sha256(cand).hexdigest() == m.group(2):
                    data = cand
        if data is None:
            ok = False
            print('MISSING', tag, s)
            continue
        name = f'{tag}_{s}_SUMMARY.json'
        with (out / name).open('xb') as f:
            f.write(data)
        print('WROTE', name, hashlib.sha256(data).hexdigest(), 'printed', m.group(2))
print('RESULT extract_summaries', 'PASS' if ok else 'FAIL')
