"""CL999B protected build: find the DB shards of the listed recordings in the package central directories.
usage: python -I -B pb_allowlist_from_zips.py LIST ZIPDIR DBROOT OUTDIR
  LIST    the recording list, already passed by pb_listcheck.py (columns split, recording_id, archive, db_shards used)
  ZIPDIR  the package directory; the package of a row is ZIPDIR/nuplan-v1.1_<archive>.zip
  DBROOT  absolute path of the extraction directory (only used to write the absolute deletion list)
  OUTDIR  new directory (must not exist) for the outputs below
Supplement 01 item 2: only the central directory of each package a row points to is read (zipfile namelist, nothing
extracted). An entry belongs to recording R iff its name is exactly data/cache/<archive>/<file> with <file> matching
R + '_<digits>_<digits>.db'. Entry names that do not match are compared and dropped: not kept, not written, not
printed, not counted per recording. Required: every recording has at least one shard and exactly db_shards shards;
all rows carry the same split value. Prints only: rows, packages read, total shards matched, matched per package
(package named by its archive column value), recordings with 0 matches, recordings whose count differs from db_shards,
verdict. Outputs are written only on PASS:
  allowlist.csv        split,recording_id,archive,member_path (list order, member paths in UTF-8 byte order)
  members.txt          '<k> <member_path>' lines, k = 1-based list row (the s05_extract.py members format)
  recordings.json      {recording_id: [member_path, ...]} (the enumerate_recordings_v1.py manifest)
  extracted_paths.txt  DBROOT/<member_path>, one absolute path per line (the deletion and readers_done list)
  split_value.txt      the common split value of the rows (passed to the Task B copy as --split)
Exit 0 = PASS, 2 = FAIL (no output written), 3 = usage or input error.
"""
import csv, io, json, os, re, sys, zipfile

if len(sys.argv) != 5:
    print('usage error'); sys.exit(3)
lst, zdir, dbroot, out = sys.argv[1:5]
if not os.path.isabs(dbroot) or os.path.lexists(out):
    print('ALLOWLIST: DBROOT must be absolute and OUTDIR must not exist'); sys.exit(3)
try:
    rows = list(csv.DictReader(io.StringIO(open(lst, encoding='utf-8-sig').read())))
    need = [(r['split'], r['recording_id'], r['archive'], int(r['db_shards'])) for r in rows]
except Exception as e:
    print('ALLOWLIST: list read error %s' % type(e).__name__); sys.exit(3)
SAFE = re.compile(r'^[A-Za-z0-9_.-]+$')
if not need or any(not SAFE.match(a) or not SAFE.match(r) for _, r, a, _ in need):
    print('ALLOWLIST: a recording_id or archive value has an unexpected shape'); sys.exit(3)
if len({r for _, r, _, _ in need}) != len(need):
    print('ALLOWLIST: duplicate recording_id'); sys.exit(3)
splits = {s for s, _, _, _ in need}
by_archive = {}
for k, (_, rec, arc, n) in enumerate(need, 1):
    by_archive.setdefault(arc, []).append((k, rec, n))
found = {rec: [] for _, rec, _, _ in need}
per_package = []
for arc in sorted(by_archive):
    wanted = {rec: re.compile(re.escape('data/cache/%s/%s_' % (arc, rec)) + r'\d+_\d+\.db$') for _, rec, _ in by_archive[arc]}
    prefix = 'data/cache/%s/' % arc
    hit = 0
    try:
        with zipfile.ZipFile(os.path.join(zdir, 'nuplan-v1.1_%s.zip' % arc)) as zf:
            for name in zf.namelist():
                if not name.startswith(prefix):
                    continue
                base = name[len(prefix):]
                i = base.find('_', base.find('_veh-') + 1) if '_veh-' in base else -1
                rec = base[:i] if i > 0 else None
                pat = wanted.get(rec)
                if pat is not None and pat.match(name):
                    found[rec].append(name)
                    hit += 1
    except Exception as e:
        print('ALLOWLIST: package for archive %s unreadable: %s' % (arc, type(e).__name__)); sys.exit(3)
    per_package.append((arc, hit))
zero = sum(1 for v in found.values() if not v)
diff = sum(1 for _, rec, _, n in need if len(found[rec]) != n)
total = sum(len(v) for v in found.values())
print('ALLOWLIST rows %d; packages read %d; shards matched %d' % (len(need), len(per_package), total))
for arc, hit in per_package:
    print('ALLOWLIST package %s: %d matched' % (arc, hit))
print('ALLOWLIST recordings with 0 matches: %d (required 0)' % zero)
print('ALLOWLIST recordings whose match count differs from db_shards: %d (required 0)' % diff)
print('ALLOWLIST distinct split values: %d (required 1)' % len(splits))
ok = zero == 0 and diff == 0 and len(splits) == 1
print('ALLOWLIST VERDICT: %s' % ('PASS' if ok else 'FAIL'))
if not ok:
    sys.exit(2)
os.makedirs(out)
key = lambda s: s.encode('utf-8')
split = next(iter(splits))
with open(os.path.join(out, 'allowlist.csv'), 'x', encoding='utf-8', newline='') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow(['split', 'recording_id', 'archive', 'member_path'])
    for _, rec, arc, _ in need:
        for m in sorted(found[rec], key=key):
            w.writerow([split, rec, arc, m])
with open(os.path.join(out, 'members.txt'), 'x', encoding='utf-8', newline='\n') as f:
    for k, (_, rec, _, _) in enumerate(need, 1):
        for m in sorted(found[rec], key=key):
            f.write('%d %s\n' % (k, m))
with open(os.path.join(out, 'recordings.json'), 'x', encoding='utf-8') as f:
    json.dump({rec: sorted(v, key=key) for rec, v in found.items()}, f, sort_keys=True)
with open(os.path.join(out, 'extracted_paths.txt'), 'x', encoding='utf-8', newline='\n') as f:
    for _, rec, _, _ in need:
        for m in sorted(found[rec], key=key):
            f.write(os.path.join(dbroot, m) + '\n')
with open(os.path.join(out, 'split_value.txt'), 'x', encoding='utf-8', newline='\n') as f:
    f.write(split + '\n')
sys.exit(0)
