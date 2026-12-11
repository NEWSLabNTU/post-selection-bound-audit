"""CL968 supplement 05 item 1: choose 3 dev recordings (at least 2 shards, fewest .db files first) and write the
inputs the 243 job needs. Recording index = first-seen order of recording_id in the dev list rows, 1-146 (the same
indexing as make_r5b_script.py, so the index can be compared with rounds 5b-7).
Rule (fixed before running): sort recordings by (db files, anchor rows, index); take the first; then the first whose
shard differs from every shard already taken, until 3 are taken (so 3 distinct shards, which satisfies >= 2).
A recording whose files sit in more than one shard is skipped (none expected: round 5b reading).
usage: python -I -B select_s05.py <dev2915.cbound.json> <expected sha256 of it> <out members (new)> <out rows json (new)>
Outputs:
  members: lines '<k> <member_path>' for the chosen recordings, dev-list first-seen order of member_path;
  rows json: {"source_list_sha256": ..., "selection": ..., "rows": [the chosen recordings' rows, unchanged, dev-list order]}
    (load_anchor_rows in anchor_81_adapter accepts an object with exactly one 'rows' array).
Prints: index, shard, db files, anchor rows per chosen recording; totals; digests of both outputs. Never prints a
recording name or a member path.
"""
import collections, hashlib, json, os, sys

cb, cb_sha, out_members, out_rows = sys.argv[1:5]
for o in (out_members, out_rows):
    if os.path.exists(o):
        print('STOP: output exists:', os.path.basename(o)); sys.exit(2)
raw = open(cb, 'rb').read()
got = hashlib.sha256(raw).hexdigest()
print('dev list sha256 %s (expected %s): %s' % (got, cb_sha, 'match' if got == cb_sha else 'MISMATCH'))
if got != cb_sha:
    sys.exit(2)
rows = json.loads(raw)['rows']
rec_idx = {}
files = collections.defaultdict(list)
anchors = collections.Counter()
for r in rows:
    k = rec_idx.setdefault(r['recording_id'], len(rec_idx) + 1)
    anchors[k] += 1
    if r['member_path'] not in files[k]:
        files[k].append(r['member_path'])
print('rows %d, recordings %d (expected 146), distinct member paths %d (expected 1273)'
      % (len(rows), len(rec_idx), sum(len(v) for v in files.values())))
if len(rec_idx) != 146 or sum(len(v) for v in files.values()) != 1273:
    print('STOP: dev list shape differs from rounds 5b-7'); sys.exit(2)
shards = {k: {p.split('/')[2] for p in v} for k, v in files.items()}
order = sorted(rec_idx.values(), key=lambda k: (len(files[k]), anchors[k], k))
chosen, used = [], set()
skipped_multi = 0
for k in order:
    if len(shards[k]) != 1:
        skipped_multi += 1
        continue
    s = next(iter(shards[k]))
    if s in used:
        continue
    chosen.append(k); used.add(s)
    if len(chosen) == 3:
        break
print('recordings skipped for spanning >1 shard: %d' % skipped_multi)
print('files-per-recording histogram (files: recordings): %s'
      % dict(sorted(collections.Counter(len(v) for v in files.values()).items())))
for k in chosen:
    print('chosen recording index %d: shard %s, db files %d, anchor rows %d'
          % (k, next(iter(shards[k])), len(files[k]), anchors[k]))
sel_rows = [r for r in rows if rec_idx[r['recording_id']] in chosen]
n_files = sum(len(files[k]) for k in chosen)
print('total: recordings %d, shards %d, db files %d, anchor rows %d' % (len(chosen), len(used), n_files, len(sel_rows)))
with open(out_members, 'w', encoding='utf-8', newline='\n') as f:
    for k in sorted(chosen, key=lambda k: rows.index(next(r for r in rows if rec_idx[r['recording_id']] == k))):
        for p in files[k]:
            f.write('%d %s\n' % (k, p))
doc = {'source_list_sha256': cb_sha,
       'selection': 'CL968 supplement 05 rehearsal subset; recording indices %s (first-seen order 1-146)' % sorted(chosen),
       'rows': sel_rows}
with open(out_rows, 'w', encoding='utf-8', newline='\n') as f:
    f.write(json.dumps(doc, ensure_ascii=False, indent=1, sort_keys=True) + '\n')
for o in (out_members, out_rows):
    print('%s  %s' % (hashlib.sha256(open(o, 'rb').read()).hexdigest(), os.path.basename(o)))
