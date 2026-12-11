"""CL772 s41 (local, parses saved output). Supersedes the item breakdown that s36 could not record: s35 printed LIST.json only through
`tail -c 3000`, which cut its beginning, so R_LIST_RECORDED_s20261008.txt holds the 28 windows and the verified LIST.txt digest but
not the items. s37 printed LIST.json in full before its rebuild command. This takes that line, checks its sha256 against the digest
printed by s35 (before any rebuild) for r_list/LIST.json and its list_txt_sha256 against the recorded LIST.txt digest, and writes
the item breakdown to a new file.
usage: python -E -s -B s41_record_list_json.py S35_OUT.txt S37_OUT.txt R_LIST_RECORDED.txt NEW.txt
"""
import hashlib
import json
import os
import re
import sys

s35, s37, rec, out = sys.argv[1:5]
if os.path.exists(out):
    raise SystemExit('STOP: output exists')
d35 = [l.split()[0] for l in open(s35, encoding='utf-8').read().splitlines() if l.endswith('/r_list/LIST.json')][0]
lines = open(s37, encoding='utf-8').read().splitlines()
i = lines.index('==== LIST.json (written by s35, before this rebuild)')
body = lines[i + 1]
got = hashlib.sha256((body + '\n').encode('utf-8')).hexdigest()
info = json.loads(body)
txt = re.search(r'LIST.txt sha256 recomputed ([0-9a-f]{64})', open(rec, encoding='utf-8').read()).group(1)
ok = got == d35 and info['list_txt_sha256'] == txt
L = ['LIST.json sha256 from s37 %s; printed by s35 before any rebuild %s; list_txt_sha256 %s; recorded LIST.txt %s; match %s'
     % (got, d35, info['list_txt_sha256'], txt, ok),
     'population (shard time >= %s): %d of %d windows; candidates for item 4: %d; item 1 in population %s; controls in population %s'
     % (info['rule_threshold'], info['population_size'], info['windows_total'], info['candidates_item4'], info['w1_in_population'],
        info['w2_in_population']),
     'actions in the 28 windows: %d; wall %s s' % (info['n_actions_total'], info['wall_s'])]
for k in ('item1', 'item2', 'item3', 'item4'):
    L.append('%s (%d): %s' % (k, len(info['items'][k]), ', '.join(info['items'][k])))
L.append('item 4 top 10 by m (mm): ' + '; '.join('%s %.6f' % (r['window_id'], r['m_mm']) for r in info['item4_top10']))
L.append('shard times: ' + '; '.join('%s %s' % (w, t) for w, t in info['shard_time'].items()))
with open(out, 'x', encoding='utf-8') as fh:
    fh.write('\n'.join(L) + '\n')
print('\n'.join(L[:3]))
sys.exit(0 if ok else 4)
