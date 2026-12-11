"""Revision b of make_r5_script.py. Reason: run 01 (records/make_r5_01.txt) stopped because the dev cbound file has
146 distinct recording_id but 1273 distinct member_path values (several .db per recording); supplement 02 assumed 146.
Change: keep all distinct member_path values; tag each with a recording index 1-146 (first-seen order of recording_id),
so the 243 script can count recordings with every file present without carrying names in any output.
usage: python -I -B make_r5b_script.py <dev2915.cbound.json> <r5b_243_dev_root.sh.in> <out list (new)> <out script (new)>
Prints counts, per-shard counts and the digests of the two outputs; never prints a path or a recording name.
Stops (exit 2) when an output exists, when distinct recordings != 146 or distinct paths != 1273 (run 01 reading),
when a path maps to two recordings, when a value is not shaped data/cache/<shard>/<file>.db, or when the
placeholder is not found once.
"""
import collections, hashlib, json, os, re, sys

cb, tpl, out_list, out_sh = sys.argv[1:5]
for o in (out_list, out_sh):
    if os.path.exists(o):
        print('STOP: output exists:', os.path.basename(o)); sys.exit(2)
rows = json.load(open(cb, encoding='utf-8'))['rows']
rec_idx, path_rec = {}, {}
conflict = 0
for r in rows:
    k = rec_idx.setdefault(r['recording_id'], len(rec_idx) + 1)
    p = r['member_path']
    if path_rec.setdefault(p, k) != k:
        conflict += 1
shape = re.compile(r'^data/cache/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\.db$')
bad = sum(1 for p in path_rec if not shape.match(p) or '..' in p)
base = {p.rsplit('/', 1)[1] for p in path_rec}
print('rows: %d | distinct recording_id: %d (expected 146) | distinct member_path: %d (expected 1273) | distinct file names: %d'
      ' | paths mapped to two recordings: %d (expected 0) | bad shape: %d (expected 0)'
      % (len(rows), len(rec_idx), len(path_rec), len(base), conflict, bad))
if len(rec_idx) != 146 or len(path_rec) != 1273 or conflict or bad:
    print('STOP: dev list check failed'); sys.exit(2)
per_rec = collections.Counter(path_rec.values())
print('files per recording: min %d, max %d' % (min(per_rec.values()), max(per_rec.values())))
shard_files = collections.Counter(p.split('/')[2] for p in path_rec)
shard_recs = collections.defaultdict(set)
for p, k in path_rec.items():
    shard_recs[p.split('/')[2]].add(k)
multi = sum(1 for k in rec_idx.values() if sum(k in s for s in shard_recs.values()) > 1)
for s in sorted(shard_files):
    print('dev list shard %s: %d files, %d recordings' % (s, shard_files[s], len(shard_recs[s])))
print('recordings spanning more than one shard: %d' % multi)
text = open(tpl, encoding='utf-8', newline='').read()
ph = '__DEV_MEMBER_PATHS__'
if text.count(ph + '\n') != 1:
    print('STOP: placeholder not found once'); sys.exit(2)
body = '\n'.join('%d %s' % (k, p) for p, k in path_rec.items())
open(out_list, 'w', encoding='utf-8', newline='\n').write(body + '\n')
open(out_sh, 'w', encoding='utf-8', newline='\n').write(text.replace(ph + '\n', body + '\n'))
for o in (out_list, out_sh):
    print('%s  %s' % (hashlib.sha256(open(o, 'rb').read()).hexdigest(), os.path.basename(o)))
