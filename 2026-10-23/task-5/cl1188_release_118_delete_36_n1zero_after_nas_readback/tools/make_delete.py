"""CL1188: writes code/delete_n1zero118.py from the template below and the 36 rows of SHARD_RESULTS_CL1077.tsv (path, bytes, sha256 as literals). Run on the PC; touches no server."""
import csv, sys
from pathlib import Path
T5 = Path(r'D:\Codex\2026-10-23\task-5'); D = T5 / 'cl1188_release_118_delete_36_n1zero_after_nas_readback'
rows = list(csv.DictReader((T5 / 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/dense_n1zero118/SHARD_RESULTS_CL1077.tsv').open(encoding='utf-8'), delimiter='\t'))
assert len(rows) == 36 and {r['check'] for r in rows} == {'PASS'} and len({r['sqlite_sha256'] for r in rows}) == 36 and all(len(r['sqlite_sha256']) == 64 for r in rows)
assert sorted((r['seed'], r['shard']) for r in rows) == [(s, f's{k:02d}') for s in ('20261006', '20261007', '20261008') for k in range(12)]
lit = '\n'.join(f"    ('{r['seed']}_{r['shard']}_20261213T121409_a1', {int(r['sqlite_bytes'])}, '{r['sqlite_sha256']}')," for r in rows)
TEMPLATE = '''"""CL1188, host 118: deletes the 36 result files runs/<shard>/N1_0.sqlite of DenseTNT's zero-amplitude N1 after the copy on the lab drive has been read back and is equal. Nothing else is deleted; no folder is removed.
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
@@LIST@@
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
'''
(D / 'code').mkdir(exist_ok=True); out = D / 'code/delete_n1zero118.py'; out.write_bytes(TEMPLATE.replace('@@LIST@@', lit).encode('utf-8'))
print('WRITTEN', out, 'total bytes of the list', sum(int(r['sqlite_bytes']) for r in rows))
