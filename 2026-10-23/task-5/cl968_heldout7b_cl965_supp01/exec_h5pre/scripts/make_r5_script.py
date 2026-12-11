"""CL968 supplement 02 section 2 item 2: build the round-5 script for 243 from its template and the dev list.
usage: python -I -B make_r5_script.py <dev2915.cbound.json> <r5_243_dev_root.sh.in> <out list (new)> <out script (new)>
Reads rows[].member_path of the CL133 dev cbound file (dev set, 2915 rows), keeps the distinct values in first-seen
order, checks them, writes them one per line to <out list> and into the template's placeholder line.
Prints counts, per-shard counts of the dev list and the digests of the two outputs; never prints a path or a
recording name. Stops (exit 2) when an output exists, when the distinct count is not 146 (supplement 02: dev 146
recordings), when a value is not shaped data/cache/<shard>/<file>.db, or when the placeholder is not found once.
"""
import collections, hashlib, json, os, re, sys

cb, tpl, out_list, out_sh = sys.argv[1:5]
for o in (out_list, out_sh):
    if os.path.exists(o):
        print('STOP: output exists:', os.path.basename(o)); sys.exit(2)
rows = json.load(open(cb, encoding='utf-8'))['rows']
vals = [r['member_path'] for r in rows]
uniq = list(dict.fromkeys(vals))
shape = re.compile(r'^data/cache/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\.db$')
bad = [v for v in uniq if not shape.match(v) or '..' in v]
recs = {r['recording_id'] for r in rows}
print('rows: %d | member_path values: %d | distinct: %d (expected 146) | distinct recording_id: %d | bad shape: %d (expected 0)'
      % (len(rows), len(vals), len(uniq), len(recs), len(bad)))
if len(uniq) != 146 or bad:
    print('STOP: dev list check failed'); sys.exit(2)
shards = collections.Counter(v.split('/')[2] for v in uniq)
for s in sorted(shards):
    print('dev list shard %s: %d' % (s, shards[s]))
text = open(tpl, encoding='utf-8', newline='').read()
ph = '__DEV_MEMBER_PATHS__'
if text.count(ph + '\n') != 1:
    print('STOP: placeholder not found once'); sys.exit(2)
body = '\n'.join(uniq)
open(out_list, 'w', encoding='utf-8', newline='\n').write(body + '\n')
open(out_sh, 'w', encoding='utf-8', newline='\n').write(text.replace(ph + '\n', body + '\n'))
for o in (out_list, out_sh):
    print('%s  %s' % (hashlib.sha256(open(o, 'rb').read()).hexdigest(), os.path.basename(o)))
