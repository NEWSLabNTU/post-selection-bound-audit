"""Test of nas_store.py on 118, on the lab drive itself. Usage: test_store.py <a real result file on the lab drive> <its sha256> <new folder on the lab drive>"""
import os, resource, sqlite3, sys, threading, time
from pathlib import Path
import nas_store as S
src, sha, T = sys.argv[1], sys.argv[2], Path(sys.argv[3]); T.mkdir(); fails = []; say = lambda *a: print(time.strftime('%T'), *a, flush=True)
def case(n, ok, seen): print('PASS' if ok else 'FAIL', n, seen, flush=True); ok or fails.append(n)
def memory(name): return sqlite3.connect(f'file:/{name}?vfs=memdb', uri=True)
def small(name, rows=3000):
    c = memory(name); c.execute('PRAGMA page_size=65536'); c.execute('CREATE TABLE metadata (key TEXT PRIMARY KEY,value TEXT)'); c.execute('CREATE TABLE rows (window_id TEXT,key TEXT,top_index INTEGER,xy30 BLOB,scores BLOB,PRIMARY KEY(window_id,key)) WITHOUT ROWID')
    c.execute('INSERT INTO metadata VALUES (?,?)', ('a', '1')); c.executemany('INSERT INTO rows VALUES (?,?,?,?,?)', [(f'w{i % 50}', f'k{i:05d}', i % 6, os.urandom(2880), os.urandom(48)) for i in range(rows)]); c.commit(); return c
real = memory('real'); t = time.time(); a = sqlite3.connect(f'file:{src}?mode=ro&immutable=1', uri=True); real.execute('PRAGMA page_size=65536'); a.backup(real); say('real file in memory', S.size(real), f'{time.time() - t:.0f} s'); t = time.time(); d = S.digest(real); say('digest of the memory', *d, f'{time.time() - t:.0f} s')
r = S.store(real, T / 'real.sqlite', say); case('1_real_file_stored_same_size_and_rows', r['bytes'] == os.path.getsize(src) and r['rows_sha256'] == d[0], (r['bytes'], 'file bytes equal the original too:', r['sha256'] == sha)); case('2_original_has_the_same_rows_digest', S.digest(a) == d, d[0]); say('max resident GB', round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6, 2)); real.close()
c = small('c')
def refused(name, hit):
    try: S.store(c, T / name, say, pause=1, after_write=hit); return 'stored'
    except S.Unequal as e: return f'Unequal, final name given: {(T / name).exists()}'
def one_row(p): x = sqlite3.connect(f'file:{p}?nolock=1', uri=True); x.execute("UPDATE rows SET top_index=(top_index+1)%6 WHERE key='k00007'"); x.commit(); x.close()
def one_bit(p):
    with open(p, 'r+b') as f: f.seek(5 * 65536 + 40000); b = f.read(1); f.seek(-1, 1); f.write(bytes([b[0] ^ 1])); f.flush(); os.fsync(f.fileno())
def short(p): os.truncate(p, os.path.getsize(p) - 65536)
def lost_row(p): x = sqlite3.connect(f'file:{p}?nolock=1', uri=True); x.execute("DELETE FROM rows WHERE key='k00007'"); x.commit(); x.close()
for n, hit in (('3_one_first_choice_changed', one_row), ('4_one_bit', one_bit), ('5_file_cut_short', short), ('6_one_row_missing', lost_row)): s = refused(f'{n}.sqlite', hit); case(n, s == 'Unequal, final name given: False', s)
log = []; n = [0]
def away(need=0): n[0] += 1; return 'not mounted as expected: []' if n[0] <= 4 else S.there(need=need)
r = S.store(c, T / 'away.sqlite', lambda *a: (log.append(a[0]), say(*a)), pause=1, mounted=away); case('7_drive_away_four_times_then_back', log == ['NAS_WAIT', 'STORED'] and r['rows_sha256'] == S.digest(c)[0], log)
(T / 'locked').mkdir(); os.chmod(T / 'locked', 0o555); threading.Timer(8, lambda: os.chmod(T / 'locked', 0o755)).start(); log = []
r = S.store(c, T / 'locked/x.sqlite', lambda *a: (log.append(a[0]), say(*a)), pause=2); case('8_writes_fail_then_work_memory_kept', log[0] == 'NAS_WAIT' and log[-1] == 'STORED' and r['rows_sha256'] == S.digest(c)[0], log)
k = [0]
def breaks(p):
    k[0] += 1
    if k[0] == 1: raise OSError('Transport endpoint is not connected')
r = S.store(c, T / 'broken.sqlite', say, pause=1, after_write=breaks); case('9_drive_lost_after_writing_next_part_from_memory', r['path'].endswith('broken.sqlite') and (T / 'broken.sqlite.part1').exists() and not (T / 'broken.sqlite.part2').exists(), sorted(p.name for p in T.glob('broken*')))
try: S.store(c, T / 'away.sqlite', say); s = 'stored'
except FileExistsError: s = 'refused'
case('10_never_over_an_existing_file', s == 'refused', s); bad = T.parent / 'mounts_stub'; case('11_other_mount_is_not_accepted', S.there(remote='someone@else:/home') is not None and S.there(need=10**18) is not None and S.there() is None, (S.there(remote='someone@else:/home'), S.there(need=10**18), S.there()))
try: S.store(c, T / 'never.sqlite', say, pause=1, limit=3, mounted=lambda need=0: 'away'); s = 'stored'
except TimeoutError: s = 'TimeoutError'
case('12_waiting_has_an_end', s == 'TimeoutError', s); print('TEST_STORE', 'FAIL' if fails else 'PASS', len(fails), *fails); sys.exit(bool(fails))
