"""CL772 s39 (local, parses saved output): the COMPARE.json line printed between COMPARE_BEGIN / COMPARE_END in the saved s37 output,
checked against the digest printed on 241 for b/rebuild_s02_a1/COMPARE.json; prints the summary fields (windows, same, different,
missing, extra, controls, outcome, R3 void and samples, R4 header equality) and writes them to a new file.
usage: python -E -s -B s39_rebuild_summary.py S37_OUT.txt NEW_OUT.json
"""
import hashlib
import json
import os
import sys

src, out = sys.argv[1], sys.argv[2]
if os.path.exists(out):
    raise SystemExit('STOP: output exists')
lines = open(src, encoding='utf-8').read().splitlines()
i, j = lines.index('COMPARE_BEGIN'), lines.index('COMPARE_END')
body = lines[i + 1:j]
printed = [l.split()[0] for l in lines if l.endswith('/b/rebuild_s02_a1/COMPARE.json')][0]
got = hashlib.sha256((body[0] + '\n').encode('utf-8')).hexdigest()
c = json.loads(body[0])
res = {'compare_sha256_recomputed': got, 'compare_sha256_printed': printed, 'sha_match': got == printed,
       'windows_listed': c['windows_listed'], 'same': c['same'], 'different': c['different'],
       'missing': c['missing_in_rebuilt_or_stored'], 'extra': c['extra_in_rebuilt'], 'controls': c['controls'],
       'outcome': c['outcome'], 'R3': c['R3_proc_log'], 'R4_all_equal': c['R4_all_equal'], 'R4': c['R4_header_equal'],
       'n_actions_total': sum(v['n_actions'] for v in c['per_window'].values())}
with open(out, 'x', encoding='utf-8') as fh:
    fh.write(json.dumps(res, sort_keys=True, ensure_ascii=False) + '\n')
print(json.dumps(res, sort_keys=True, ensure_ascii=False))
