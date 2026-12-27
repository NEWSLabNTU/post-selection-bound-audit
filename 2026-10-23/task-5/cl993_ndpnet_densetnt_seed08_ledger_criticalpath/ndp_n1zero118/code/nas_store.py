"""CL1187 section 2 item 3, host 118: a shard's result databases live in this process's memory until they are on the lab drive, read back and equal. Nothing is written to a local disk and nothing is deleted.
store(con, final, ...) writes one in-memory SQLite database to <final>.partN on the lab drive in one go, reads the file back from the server, compares every row with the memory, and only then gives it its name.
Lab drive away or full, or a write or read that fails: wait a minute, take the next part number, write again from memory; the shard stays in memory meanwhile. A broken part file stays where it is and is named in the log.
Read back but not equal: Unequal is raised (stop and report); the caller may put the memory on a local disk first."""
import hashlib, os, sqlite3, subprocess, time
REMOTE, MOUNT = 'thsxw@140.112.28.100:/home', '/home/thsxw/labdrive_home'
class Unequal(Exception): pass
def there(mounts='/proc/self/mounts', mount=MOUNT, remote=REMOTE, need=0):
    """The lab drive is mounted as expected and answers within a minute (asked in a child, since a dead sshfs can hang the asker) and has room."""
    hit = [x.split()[:3] for x in open(mounts, encoding='utf-8') if x.split()[1:2] == [mount]]
    if hit != [[remote, mount, 'fuse.sshfs']]: return f'not mounted as expected: {hit}'
    try: free = int(subprocess.run(['df', '-B1', '--output=avail', mount], capture_output=True, timeout=60, check=True, text=True).stdout.split()[-1])
    except (subprocess.SubprocessError, OSError, ValueError, IndexError) as e: return f'no answer: {type(e).__name__}'
    return None if free >= need else f'free {free} below {need}'
def digest(con):
    """Every row of every table, in key order, each value with its type and length; returns the digest and the rows per table."""
    h, n = hashlib.sha256(), {}
    for t, sql in con.execute("SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name").fetchall():
        h.update(f'{t}|{sql}|'.encode()); k = 0; key = ','.join(x[1] for x in sorted((c for c in con.execute(f'PRAGMA table_info({t})') if c[5]), key=lambda c: c[5]))
        for row in con.execute(f'SELECT * FROM {t} ORDER BY {key}'):
            k += 1
            for v in row: b = v if isinstance(v, bytes) else repr(v).encode(); h.update(f'{type(v).__name__}{len(b)}:'.encode()); h.update(b)
        n[t] = k
    return h.hexdigest(), n
def size(con): return con.execute('PRAGMA page_count').fetchone()[0] * con.execute('PRAGMA page_size').fetchone()[0]
def file_sha(p, b=8 << 20):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        os.posix_fadvise(f.fileno(), 0, 0, os.POSIX_FADV_DONTNEED)
        while x := f.read(b): h.update(x)
    return h.hexdigest()
def write(con, part):
    open(part, 'xb').close(); out = sqlite3.connect(f'file:{part}?nolock=1', uri=True)
    try: out.execute('PRAGMA journal_mode=OFF'); out.execute('PRAGMA synchronous=OFF'); con.backup(out)
    finally: out.close()
    f = os.open(part, os.O_RDWR); os.fsync(f); os.posix_fadvise(f, 0, 0, os.POSIX_FADV_DONTNEED); os.close(f)
def store(con, final, say=print, pause=60, limit=12 * 3600, mounted=there, after_write=None):
    want, rows = digest(con); need = size(con); t0, k, told = time.time(), 0, 0
    if os.path.lexists(final): raise FileExistsError(final)
    while True:
        why = mounted(need=2 * need)
        if not why:
            k += 1; part = f'{final}.part{k}'
            try:
                if os.path.lexists(part): continue
                t1 = time.time(); write(con, part); t2 = time.time(); after_write and after_write(part); sha = file_sha(part); bytes_ = os.path.getsize(part)
                back = sqlite3.connect(f'file:{part}?mode=ro&immutable=1', uri=True)
                try: got = digest(back)
                except sqlite3.DatabaseError as e: got = (f'{type(e).__name__}: {e}', {})
                finally: back.close()
                if why2 := mounted(): raise OSError(f'the lab drive went away: {why2}')
                if got != (want, rows) or bytes_ != need: say('UNEQUAL', part, 'memory', want, rows, need, 'read back', *got, bytes_); raise Unequal(part)
                if os.path.lexists(final): raise FileExistsError(final)
                os.rename(part, final); say('STORED', final, bytes_, sha, 'rows', rows, f'write {t2 - t1:.0f} s read back {time.time() - t2:.0f} s parts {k}'); return dict(path=str(final), bytes=bytes_, sha256=sha, rows_sha256=want, rows=rows)
            except FileExistsError: raise
            except (OSError, sqlite3.OperationalError) as e: why = f'part {k} left behind, {type(e).__name__}: {e}'
        if time.time() - t0 > limit: raise TimeoutError(f'the lab drive did not take the file in {limit} s: {why}')
        if time.time() - told > 600 or why.startswith('part'): told = time.time(); say('NAS_WAIT', final, why)
        time.sleep(pause)
