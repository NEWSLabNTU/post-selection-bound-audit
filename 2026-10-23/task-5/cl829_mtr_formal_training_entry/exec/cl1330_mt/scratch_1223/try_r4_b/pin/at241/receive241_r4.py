"""On 241, inside tmux: takes the pieces that 133 laid on the Lab Drive to the folder of the ledgers under /home and accepts a ledger only if every
file has the digest its own list gives: the pins of the plan for HEADER, RUN_IDENTITY, LEDGER (and READBACK, CLOSED), LEDGER.jsonl for every
shard. Each file is hashed as it comes and once more from the disk of 241 after its pages were dropped from memory; the second pass gives the
reading speed. A new start goes on where the last one ended. It deletes nothing and touches no other program; lowest priority.
STOP beside this program ends it after the piece, LIMIT (MB/s) slows it. Usage: receive241_r3.py <plan.json>
Supersedes receive241_r3.py (kept): LIMIT is kept from file to file inside a piece too; r3 wrote a piece in one go and rested afterwards, and S5 waited for the
disk meanwhile. It goes on where that one stopped."""
import hashlib
import json
import os
import shutil
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
plan = json.loads(Path(sys.argv[1]).read_bytes())
shared, home = Path(plan['shared']), Path(plan['home'])
marks, done = shared / 'markers', home / 'admin'
os.umask(0o077)
N = 1 << 20


def log(*a):
    print(time.strftime('%F %T'), *a, flush=True)


def put(path, x):
    t = path.with_name('.' + path.name)
    with open(t, 'wb') as f:
        f.write((json.dumps(x, sort_keys=True, separators=(',', ':')) + '\n').encode())
        f.flush()
        os.fsync(f.fileno())
    os.replace(t, path)


def limit():
    try:
        return float((HERE / 'LIMIT').read_text())
    except (OSError, ValueError):
        return 0


def settle(path):
    """On the disk, and out of memory: what is hashed later comes from the disk."""
    with open(path, 'rb+', buffering=0) as f:
        os.fsync(f.fileno())
        if hasattr(os, 'posix_fadvise'):
            os.posix_fadvise(f.fileno(), 0, 0, os.POSIX_FADV_DONTNEED)


def digest(path):
    h, n = hashlib.sha256(), 0
    with open(path, 'rb', buffering=0) as f:
        while b := f.read(4 * N):
            h.update(b)
            n += len(b)
        if hasattr(os, 'posix_fadvise'):
            os.posix_fadvise(f.fileno(), 0, 0, os.POSIX_FADV_DONTNEED)
    return h.hexdigest(), n


def take(source, target, size):
    """Copies one file and gives the digest of the bytes that came. A file is there under its name only when it is whole."""
    target.parent.mkdir(parents=True, exist_ok=True)
    part, h, n = target.with_name('.' + target.name + '.part'), hashlib.sha256(), 0
    with open(source, 'rb', buffering=0) as a, open(part, 'wb', buffering=0) as b:
        while x := a.read(4 * N):
            h.update(x)
            b.write(x)
            n += len(x)
    if n != size:
        raise ValueError('size')
    os.replace(part, target)
    return h.hexdigest()


def calm(name, rows):
    """The same as the four at a time, with a rest after each file while LIMIT says so."""
    got = {}
    for size, n in rows:
        t0 = time.time()
        got[n] = take(shared / name / n, home / name / n, size)
        settle(home / name / n)
        if limit():
            time.sleep(max(0, size / 1e6 / limit() - (time.time() - t0)))
    return got


def room(need):
    return shutil.disk_usage(home).free >= need + plan['keep_free_bytes']


def wait(ready, what):
    t0 = told = time.time()
    while not ready():
        if (HERE / 'STOP').exists() or time.time() - t0 > plan['wait_s']:
            return False
        if time.time() - told > 1800:
            log('waits for', what)
            told = time.time()
        time.sleep(plan['poll_s'])
    return True


def copy(name):
    if not wait((marks / (name + '.LIST.json')).exists, name + ' list'):
        return 0 if (HERE / 'STOP').exists() else 6
    k, whole = 0, marks / (name + '.ALL.json')
    over = lambda: whole.exists() and k >= json.loads(whole.read_bytes())['pieces']
    while True:
        came, mark = done / ('%s.%04d.came.json' % (name, k)), marks / ('%s.%04d.json' % (name, k))
        if over():
            return 1
        if not came.exists():
            if not wait(lambda: mark.exists() or over(), '%s piece %d' % (name, k)):
                return 0 if (HERE / 'STOP').exists() else 6
            if not mark.exists():
                return 1
            rows = json.loads(mark.read_bytes())['files']
            size = sum(a for a, _ in rows)
            if not room(size):
                log('STOPPED too little room on the disk of 241')
                return 7
            for t in range(1, plan['tries'] + 1):
                try:
                    t0 = time.time()
                    if limit():
                        got = calm(name, rows)
                    else:
                        with ThreadPoolExecutor(4) as pool:
                            got = dict(zip([b for _, b in rows], pool.map(lambda r: take(shared / name / r[1], home / name / r[1], r[0]), rows)))
                            list(pool.map(lambda r: settle(home / name / r[1]), rows))
                    break
                except (OSError, ValueError) as e:
                    log(name, k, 'try', t, 'failed', type(e).__name__)
                    time.sleep(plan['pause_s'])
            else:
                return 5
            used = time.time() - t0
            put(came, got)
            log(name, 'piece', k, 'came MB/s %.0f' % (size / 1e6 / max(used, 1e-3)))
            if limit():
                time.sleep(max(0, size / 1e6 / limit() - used))
            if (HERE / 'STOP').exists():
                return 0
        k += 1


def accept(item):
    name, base = item['name'], home / item['name']
    root = base / item['inner'] if item['inner'] else base
    listed = {b: a for a, b in json.loads((marks / (name + '.LIST.json')).read_bytes())['files']}
    came = {}
    for p in sorted(done.glob(name + '.*.came.json')):
        came.update(json.loads(p.read_bytes()))
    here = {str(p.relative_to(base)).replace(os.sep, '/'): p for p in base.rglob('*') if p.is_file()}
    inner = item['inner'] + '/' if item['inner'] else ''
    want = {inner + n: h for n, h in item['pins'].items()}
    want.update(item.get('closed', {}))
    wrong = dict(names=sorted(set(here) ^ set(listed))[:5], pins=[], shards=0)
    if not (root / 'LEDGER.jsonl').is_file() or digest(root / 'LEDGER.jsonl')[0] != item['pins']['LEDGER.jsonl']:
        return dict(name=name, accepted=False, why='LEDGER.jsonl')
    rows = [json.loads(x) for x in (root / 'LEDGER.jsonl').read_bytes().splitlines()]
    want.update({inner + r['file']: r['sha256'] for r in rows})
    gone = sorted(n for n in want if n not in came or n not in here)
    if gone:
        return dict(name=name, accepted=False, why='missing', missing=len(gone), first=gone[:3])
    size, used, small = 0, 0., 0
    for n, h in sorted(want.items()):
        t0 = time.time()
        d, k = digest(base / n)
        size, spent = size + k, time.time() - t0
        used += spent
        if limit():
            time.sleep(max(0, k / 1e6 / limit() - spent))
        if not (d == h == came[n] and k == listed[n]):
            wrong['shards' if '/w/' in '/' + n else 'pins'] = wrong['shards'] + 1 if '/w/' in '/' + n else wrong['pins'] + [n]
    extra = sorted(set(listed) - set(want))
    for n in extra:                                      # nothing on record gives their digest: the bytes that came must lie here
        d, k = digest(base / n)
        small += d != came[n] or k != listed[n]
    ok = not wrong['names'] and not wrong['pins'] and not wrong['shards'] and not small and len(rows) == item['windows']
    return dict(name=name, accepted=ok, root=str(root), windows=len(rows), files=len(listed), bytes=sum(listed.values()), checked_against_the_ledger=len(want),
                without_a_digest_on_record=extra, wrong=wrong, wrong_extra=small, read_seconds=round(used, 1), read_MB_per_s=round(size / 1e6 / max(used, 1e-3), 1))


def main():
    done.mkdir(parents=True, exist_ok=True)
    bad = 0
    for item in plan['ledgers']:
        out = done / ('ACCEPTED_%s.json' % item['name'])
        if out.exists():
            continue
        rc = copy(item['name'])
        if rc != 1:
            log('STOPPED at', item['name'], 'code', rc)
            return rc
        z = accept(item)
        put(out if z['accepted'] else done / ('REFUSED_%s_%d.json' % (item['name'], time.time())), z)
        log(json.dumps(z, sort_keys=True))
        bad += not z['accepted']
    log('ALL ACCEPTED' if not bad else 'NOT ALL ACCEPTED')
    return 8 if bad else 0


if __name__ == '__main__':
    code = main()
    log('EXIT', code)
    sys.exit(code)
