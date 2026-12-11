"""CL968 supplement 05 item 2: extract exactly the planned dev members from the nuPlan zips into <dbroot>.
usage: python -I -B s05_extract.py <zips dir> <members file> <dbroot>
members file: lines '<recording index> data/cache/<shard>/<file>.db'. The zip for a member is
<zips dir>/nuplan-v1.1_<shard>.zip (the zip names read in round 7, records/r7_243_console.txt lines 19-29).
Each member is opened by its exact name (ZipFile.getinfo; KeyError = stop); nothing else is opened, listed or printed.
Bytes go to <dbroot>/<member path>.part, are checked against the zip's file_size (zipfile checks the CRC on read),
then renamed to the final name. Refuses to overwrite. Prints counts, sizes and seconds only, never a path.
Exit codes: 0 all extracted; 2 input/shape problem; 3 member missing from its zip; 4 target exists; 5 size mismatch.
"""
import os, re, shutil, sys, time, zipfile

zdir, members_file, dbroot = sys.argv[1:4]
shape = re.compile(r'^(\d+) (data/cache/([A-Za-z0-9_.-]+)/[A-Za-z0-9_.-]+\.db)$')
plan = []
for line in open(members_file, encoding='utf-8').read().splitlines():
    if not line.strip():
        continue
    m = shape.match(line)
    if not m or '..' in line:
        print('STOP: a members line is not shaped "<k> data/cache/<shard>/<file>.db"'); sys.exit(2)
    plan.append((int(m.group(1)), m.group(2), m.group(3)))
if len({p for _, p, _ in plan}) != len(plan):
    print('STOP: duplicate member path in plan'); sys.exit(2)
print('planned members: %d, recordings: %d, shards: %d' % (len(plan), len({k for k, _, _ in plan}), len({s for _, _, s in plan})))
t0 = time.time()
total = 0
done = 0
for i, (k, member, shard) in enumerate(plan, 1):
    zpath = os.path.join(zdir, 'nuplan-v1.1_%s.zip' % shard)
    target = os.path.join(dbroot, member)
    part = target + '.part'
    if os.path.lexists(target) or os.path.lexists(part):
        print('STOP: member %d target exists' % i); sys.exit(4)
    t1 = time.time()
    with zipfile.ZipFile(zpath) as zf:
        try:
            info = zf.getinfo(member)
        except KeyError:
            print('STOP: member %d (recording index %d, shard %s) not in its zip' % (i, k, shard)); sys.exit(3)
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with zf.open(info) as src, open(part, 'xb') as dst:
            shutil.copyfileobj(src, dst, 16 * 1024 * 1024)
            dst.flush()
            os.fsync(dst.fileno())
        size = os.path.getsize(part)
        if size != info.file_size:
            print('STOP: member %d size %d != zip file_size %d' % (i, size, info.file_size)); sys.exit(5)
        os.rename(part, target)
    done += 1
    total += size
    print('member %d: recording index %d, shard %s, %d bytes (compressed %d, method %d), %.1f s'
          % (i, k, shard, size, info.compress_size, info.compress_type, time.time() - t1))
print('extracted %d of %d planned members, %d bytes, %.1f s' % (done, len(plan), total, time.time() - t0))
