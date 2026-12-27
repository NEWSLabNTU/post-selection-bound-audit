"""CL1188, host 118: deletes the 36 result files runs/<shard>/N1_0.sqlite of DenseTNT's zero-amplitude N1 after the copy on the lab drive has been read back and is equal. Nothing else is deleted; no folder is removed.
Owner, 2026-12-14 13:55, on host 118 and /home/thsxw/dense_n1zero118_20261213/runs/: the copy goes through the NAS to the lab drive first, then the files are deleted to free space.
Usage: python -B delete_n1zero118.py check    all conditions and one read-back, writes and deletes nothing
       python -B delete_n1zero118.py delete   all conditions, all 36 read back from the lab drive, and only then the files one by one
Exit 0 done; 2 refused, nothing deleted in this start; 4 stopped while deleting (the log names every file already gone). May be started again after an interruption: a missing source is accepted only if this program's own log names it."""
import glob, hashlib, os, socket, stat, sys, time
HOST = 'newslab-118-server'; SRC = '/home/thsxw/dense_n1zero118_20261213/runs'; MOUNT = '/home/thsxw/labdrive_home'; REMOTE = 'thsxw@140.112.28.100:/home'
NAS = MOUNT + '/ndpnet_densetnt_evalprep_20261203/cl1077_dense_n1zero118'; MOUNTS = '/proc/self/mounts'; PROC = '/proc'
COPY = '/home/thsxw/dense_main118_20261214/cl1185_copy'; OUT = '/home/thsxw/dense_main118_20261214/cl1188_delete'; COPY_START = 1797227100  # 2026-12-14 13:45:00 +08:00
TOTAL = 29752688640; RATE = 60e6; B = 8 << 20
FILES = [  # run folder, bytes, sha256 recorded by the entry when the shard was made (SHARD_RESULTS_CL1077.tsv)
    ('20261006_s00_20261213T121409_a1', 829620224, 'eebc0942b15bee471fedcdd1c1f7f97ab3a26f661ad8a04e8519d6ff61cb5a48'),
    ('20261006_s01_20261213T121409_a1', 827457536, 'a97f2e6255e267a1943967b1dfa8875ee668e7079a4c3e88e83fceb64fd8527f'),
    ('20261006_s02_20261213T121409_a1', 830668800, '801867aea288edecf7750655aaabba6b01445a68d82440eafd5207f9a1d3b25d'),
    ('20261006_s03_20261213T121409_a1', 827064320, '574e605fdf9c62db67a9fcbc67a20ee51fe31fe2dd5cacb1977a05674bb58fd8'),
    ('20261006_s04_20261213T121409_a1', 825622528, 'c86ae05e5bd4c3d1334a1b9b486c7cf0b8c7522113139067ef1522ac0d8fdfea'),
    ('20261006_s05_20261213T121409_a1', 831848448, '697f42dee2928e24557ebe068956a2e1bae8958f4d55a8c43d8f1158c69b2d97'),
    ('20261006_s06_20261213T121409_a1', 824508416, '0f1cafe2ef439bd8607443dc2d99937e7d3598ff2b34dd20170c53bcdddc1ecc'),
    ('20261006_s07_20261213T121409_a1', 828243968, '7f75f4119f91ff9da64127de647e0070ee19fb88d1ec9665a7ef73d8331533f1'),
    ('20261006_s08_20261213T121409_a1', 820576256, 'cd7903f8fb749f8c0a7484d6eecc3f9d723c2d67f11816c3e7bfe58e2209b7ab'),
    ('20261006_s09_20261213T121409_a1', 822411264, 'cd922a40f7eff77acfb2188ec958f89b87985e7202d9613abe9982c004e1ef25'),
    ('20261006_s10_20261213T121409_a1', 824573952, '286db29563c013ad63398722defc9c0478d53eabb907c529c63ebfadb5efd9c6'),
    ('20261006_s11_20261213T121409_a1', 824967168, '5a7422557919a7489c2310495e34b45dbd36f1e00712a0869e5d23f3d2fd0bab'),
    ('20261007_s00_20261213T121409_a1', 829620224, '714f534a122945e3912cd3f1f6f4bbc20b0c80eabc6d5537724ade6ff02ad35b'),
    ('20261007_s01_20261213T121409_a1', 827457536, 'f7a6852834a00222c2369628fd30fc316e0db8d0ebfde7066474f879afb76c55'),
    ('20261007_s02_20261213T121409_a1', 830668800, 'b734d83055e8bfa1f3b429e1f23b53e1805b364fef825f89805a90945709dd92'),
    ('20261007_s03_20261213T121409_a1', 827064320, '38f9948545a4bf3e9b4ebcd48a27ca49a90d42f071b48b6b438f0d0ea77a2dc3'),
    ('20261007_s04_20261213T121409_a1', 825622528, '18dcb494a53e0d872ae358287b1ab2a3847327f6cda3d2cf5383083356f5946e'),
    ('20261007_s05_20261213T121409_a1', 831848448, 'd4951d066b311cbde58e23a92dec1c933832be6ab4b3723901cf0e3aec191c7f'),
    ('20261007_s06_20261213T121409_a1', 824508416, 'a856e1fe242c16a45969ed58617ddcfe1e9defd9323282f0c850ea56ea533c55'),
    ('20261007_s07_20261213T121409_a1', 828243968, '1334eec5d1ba014566eeb3e96f3a4e8395c70f717b3ebd79a59e65e24e05fe15'),
    ('20261007_s08_20261213T121409_a1', 820576256, '702ceba6b22be2e036dae86ccb47465e89c1d30d72df02a3bc1a734bcac0bd61'),
    ('20261007_s09_20261213T121409_a1', 822411264, '7fcb1b84933c24ae3c1833d3c43852551dfee2e3f1a8f2184e8e2bafcd9d78c2'),
    ('20261007_s10_20261213T121409_a1', 824573952, 'c6b68dff764417d9787722499904883f9700de328320791275d8f01969992a83'),
    ('20261007_s11_20261213T121409_a1', 824967168, '0ff5c9e5e1fd10c1fec260a62d604b1633ab93e3797c144de3603aad183b949b'),
    ('20261008_s00_20261213T121409_a1', 829620224, '4203373ba44f595c630ff70c4549fac8d77a772668c769ca43e2cbce88e78368'),
    ('20261008_s01_20261213T121409_a1', 827457536, '43922a63164ada2fce694a96b0c12633f946bae16411298ac815053999f54056'),
    ('20261008_s02_20261213T121409_a1', 830668800, 'f1fb6855b8eb1712d2394f906aa9a892078b5bf5b66576b891f2f1d9d64b12ff'),
    ('20261008_s03_20261213T121409_a1', 827064320, 'b24ee6bf7a1b937516b3e7b9e8ebd73fde37a7c3e90893b6fbd7d1699188a4fd'),
    ('20261008_s04_20261213T121409_a1', 825622528, 'ce9136deed02f3da373f1069515024423302c8a874def5ae4eb0f3fd7d927c06'),
    ('20261008_s05_20261213T121409_a1', 831848448, '013320f2aef24d50c7b5e4a2fde40ce28ac81baf53b72440d360e19de7f63d4e'),
    ('20261008_s06_20261213T121409_a1', 824508416, 'db05cacb64060bdc9d16f70db2622c4a8a028ef6fff866d5f707985850c8dd21'),
    ('20261008_s07_20261213T121409_a1', 828243968, 'd5490afe59455d8721556693572534043d8b7713515c019087bf2bd4debe7a07'),
    ('20261008_s08_20261213T121409_a1', 820576256, 'cb8b8ae11123b9f52fd5ab9782b59a2d6a0d37925ecd8f5a3d988526e08c983a'),
    ('20261008_s09_20261213T121409_a1', 822411264, 'ea9fca60e868045025c3fa175a3f5870fec917710fdca32053072ede8088fde9'),
    ('20261008_s10_20261213T121409_a1', 824573952, 'f72dda5fdedb9f2fff8fd8db0f97b2156cbe73f2451c6d68aac24c3d4a18639e'),
    ('20261008_s11_20261213T121409_a1', 824967168, '0a2d00a1ee48f40ab7a10ec7e77f0497cf4b84dccafaa4aa1b9aea06fe703cdf'),
]
log = None
def say(*a):
    t = ' '.join([time.strftime('%FT%T%z')] + [str(x) for x in a]); print(t, flush=True)
    if log: log.write(t + chr(10)); log.flush(); os.fsync(log.fileno())
class Refuse(Exception): pass
def need(ok, what, seen=''):
    if not ok: raise Refuse(f'{what}; seen: {seen}')
def src(n): return f'{SRC}/{n}/N1_0.sqlite'
def nas(n): return f'{NAS}/runs/{n}/N1_0.sqlite'
def dev(p): return os.stat(p).st_dev
def mounted():
    hit = [x.split()[:3] for x in open(MOUNTS, encoding='utf-8') if x.split()[1] == MOUNT]
    need(hit == [[REMOTE, MOUNT, 'fuse.sshfs']], 'the lab drive is not mounted as expected', hit)
def plain(p, size, root, n):
    s = os.lstat(p); need(stat.S_ISREG(s.st_mode) and s.st_size == size and os.path.realpath(p) == os.path.join(os.path.realpath(root), n, 'N1_0.sqlite'), f'not the plain file expected: {p}', (oct(s.st_mode), s.st_size, os.path.realpath(p))); return s
def source_ok(n, size): s = plain(src(n), size, SRC, n); need(s.st_nlink == 1 and s.st_mtime < COPY_START, f'the source changed after the copy began or has a second name: {src(n)}', (s.st_nlink, s.st_mtime)); need(dev(src(n)) != dev(nas(n)), f'source and copy are on the same device: {n}')
def copy_ok(n, size): mounted(); plain(nas(n), size, NAS + '/runs', n)
def read_back(n, size, want):
    h, m, t0 = hashlib.sha256(), 0, time.time()
    with open(nas(n), 'rb') as f:
        os.posix_fadvise(f.fileno(), 0, 0, os.POSIX_FADV_DONTNEED)
        while True:
            b = f.read(B)
            if not b: break
            h.update(b); m += len(b); w = m / RATE - (time.time() - t0)
            if w > 0: time.sleep(w)
    need(m == size and h.hexdigest() == want, f'the copy on the lab drive differs: {nas(n)}', (m, h.hexdigest())); say('READ_BACK', n, m, h.hexdigest(), 'SAME')
def tree(): return {os.path.join(a, f).replace(os.sep, '/') for a, _, c in os.walk(SRC) for f in c}
def opened():
    real, hit = {os.path.realpath(src(n)) for n, _, _ in FILES}, []
    for p in glob.glob(PROC + '/[0-9]*/fd/*'):
        try: q = os.readlink(p)
        except OSError: continue
        if q in real: hit.append((p, q))
    return hit
def free(): return os.statvfs(SRC).f_bavail * os.statvfs(SRC).f_frsize if hasattr(os, 'statvfs') else -1
def main(mode):
    global log
    need(mode in ('check', 'delete'), 'usage', mode); need(socket.gethostname() == HOST, 'wrong host', socket.gethostname())
    need(len(FILES) == 36 == len({x[0] for x in FILES}) == len({x[2] for x in FILES}) and sum(x[1] for x in FILES) == TOTAL, 'the list of this program is not 36 files of the expected total'); mounted()
    end = open(COPY + '/copy.log', encoding='utf-8').read().splitlines(); need(end and end[-1].split(' ', 1)[-1] == 'COPY_END rc=0', 'the copy did not end with rc=0', end[-1:]); need(sum(' READ_BACK ' in x and ' SAME ' in x for x in end) == 36, 'the copy log has not 36 equal read-backs')
    want = [[src(n), nas(n), str(s), d] for n, s, d in FILES]
    for p in (COPY + '/records/MANIFEST.tsv', NAS + '/MANIFEST.tsv'): got = [x.split(chr(9)) for x in open(p, encoding='utf-8').read().splitlines()]; need(got == want, f'{p} is not the list of this program', len(got))
    old = OUT + '/delete.log'; gone = {x.split(' GOING ')[1].split()[0] for x in open(old, encoding='utf-8') if ' GOING ' in x} if os.path.exists(old) else set(); left = []
    for n, s, d in FILES:
        copy_ok(n, s)
        if os.path.lexists(src(n)): source_ok(n, s); left.append((n, s, d))
        else: need(src(n) in gone, f'a source is missing and this program did not delete it: {src(n)}')
    hit = opened(); need(not hit, 'a file is open in a program', hit[:3])
    if mode == 'check': read_back(*FILES[0]); say('CHECK_OK files', len(left), 'bytes', sum(x[1] for x in left), 'free', free(), 'nothing written, nothing deleted'); return 0
    os.makedirs(OUT, exist_ok=True); log = open(old, 'a', encoding='utf-8'); before = tree(); say('START delete, files left', len(left), 'of 36; files under runs', len(before), 'free', free())
    for x in FILES: read_back(*x)
    say('ALL_36_READ_BACK_SAME'); hit = opened(); need(not hit, 'a file is open in a program', hit[:3]); done = []
    try:
        for n, s, d in left:
            copy_ok(n, s); source_ok(n, s); say('GOING', src(n), s, d); os.unlink(src(n)); need(not os.path.lexists(src(n)), f'still there: {src(n)}'); done.append(src(n)); say('DELETED', src(n))
        after = tree(); need(before - after == set(done) and after <= before,'the files under runs do not differ by exactly the deleted ones', (len(before), len(after), len(done)))
    except (Refuse, OSError) as e: say('DELETE_END rc=4 stopped after', len(done), 'files:', e); return 4
    say('DELETE_END rc=0 deleted', len(done), 'files', sum(x[1] for x in left), 'bytes; other files under runs', len(after), 'untouched; free', free()); return 0
if __name__ == '__main__':
    try: rc = main(sys.argv[1] if len(sys.argv) == 2 else '')
    except (Refuse, OSError) as e: say('REFUSED rc=2 nothing deleted in this start:', e); rc = 2
    sys.exit(rc)
