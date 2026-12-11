"""CL772 s36 (local): record the rebuild window list before any rebuild (row R1). Takes the 28 lines printed after "==== LIST.txt"
in the saved s35 output, checks that their sha256 equals the digest printed on 241 for r_list/LIST.txt, takes the LIST.json line
(population size, items, item-4 top 10, shard times, action counts) and writes a new record file with the time of recording.
usage: python -E -s -B s36_record_list.py S35_OUT.txt NEW_RECORD.txt
"""
import datetime as dt
import hashlib
import json
import os
import sys

src, out = sys.argv[1], sys.argv[2]
if os.path.exists(out):
    raise SystemExit('STOP: output exists')
lines = open(src, encoding='utf-8').read().splitlines()
i = lines.index('==== LIST.txt')
ids = lines[i + 1:i + 29]
digest_line = [l for l in lines if l.endswith('/r_list/LIST.txt')]
printed = digest_line[0].split()[0]
text = '\n'.join(ids) + '\n'
got = hashlib.sha256(text.encode('utf-8')).hexdigest()
js = [l for l in lines if l.startswith('{"candidates_item4"')]
info = json.loads(js[0]) if len(js) == 1 else None
ok = got == printed and len(ids) == 28 and len(set(ids)) == 28 and info is not None and info.get('list_txt_sha256') == got
now = dt.datetime.now(dt.timezone(dt.timedelta(hours=8))).isoformat(timespec='seconds')
rec = ['recorded %s, before any rebuild (CL772 row R1); source %s' % (now, src),
       'LIST.txt sha256 recomputed %s, printed on 241 %s, LIST.json list_txt_sha256 %s, match %s'
       % (got, printed, info.get('list_txt_sha256') if info else None, ok)]
if info:
    rec.append('population_size %s of %s windows; candidates for item 4: %s; threshold %s; w1 in population %s; controls in population %s'
               % (info['population_size'], info['windows_total'], info['candidates_item4'], info['rule_threshold'],
                  info['w1_in_population'], info['w2_in_population']))
    rec.append('actions in the 28 windows: %s' % info['n_actions_total'])
    for k in ('item1', 'item2', 'item3', 'item4'):
        rec.append('%s (%d): %s' % (k, len(info['items'][k]), ', '.join(info['items'][k])))
    rec.append('item 4 top 10 by m (mm): ' + '; '.join('%s %.6f' % (r['window_id'], r['m_mm']) for r in info['item4_top10']))
rec.append('==== LIST.txt (28 lines, in item order)')
rec += ids
with open(out, 'x', encoding='utf-8') as fh:
    fh.write('\n'.join(rec) + '\n')
print('\n'.join(rec[:8]))
sys.exit(0 if ok else 4)
