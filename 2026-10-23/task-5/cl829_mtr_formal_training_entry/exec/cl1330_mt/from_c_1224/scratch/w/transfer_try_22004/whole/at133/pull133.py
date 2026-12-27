"""On 133, inside tmux: pulls the eight MTR ledgers of seeds 07 and 08 from 139 with the key of 12-12 (133 -> 139) and writes them to the Lab Drive.
In pieces of about 2 GB; a piece counts once its marker lies in markers/, a broken piece is fetched again, a new start goes on behind
the last marker. On 139 it only reads (find, tar), at the lowest priority. It deletes nothing on any host. Before and after every piece the
Lab Drive must be a mount point, so nothing can fall onto the disk of 133. A file STOP beside this program ends it after the piece; LIMIT (MB/s) slows it.
Usage: pull133.py <plan.json>"""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
plan = json.loads(Path(sys.argv[1]).read_bytes())
mount, root = Path(plan['mount']), Path(plan['shared'])
marks = root / 'markers'
os.umask(0o077)


def log(*a):
    print(time.strftime('%F %T'), *a, flush=True)


def mounted():
    if plan.get('test') or os.path.ismount(mount):
        return True
    return False


def wire(x):
    return (json.dumps(x, sort_keys=True, separators=(',', ':')) + '\n').encode()


def put(path, x):
    t = path.with_name('.' + path.name)
    t.write_bytes(wire(x))
    os.replace(t, path)


def remote(command, stdin=b'', **k):
    return subprocess.run(plan['remote'] + [command], input=stdin, **k)


def listing(source):
    r = remote("cd '%s' && find . -type f -not -path './produce_*/*' -not -path './verify_*/*' -printf '%%s %%P\\n'" % source, capture_output=True, timeout=300)
    if r.returncode:
        return None
    rows = [(int(a), b) for a, b in (x.split(' ', 1) for x in r.stdout.decode().splitlines())]
    return sorted(rows, key=lambda x: ('/w/' in '/' + x[1], x[1]))


def pieces(rows):
    out, size = [[]], 0
    for a, b in rows:
        if out[-1] and size + a > plan['piece_bytes']:
            out.append([])
            size = 0
        out[-1].append((a, b))
        size += a
    return out


def limit():
    try:
        return float((HERE / 'LIMIT').read_text())
    except (OSError, ValueError):
        return 0


def fetch(source, target, rows):
    """tar on 139, through ssh, into the folder on the Lab Drive. True only if both ends returned 0 and every size is right."""
    names = b'\0'.join(b.encode() for _, b in rows) + b'\0'
    a = subprocess.Popen(plan['remote'] + ["cd '%s' && nice -n 19 %s tar --null -T - -cf -" % (source, plan['ionice'])], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    b = subprocess.Popen(['tar', '-C', plan['tar_target'] % target if 'tar_target' in plan else str(target), '--no-same-owner', '--no-same-permissions', '-xf', '-'], stdin=a.stdout)
    a.stdout.close()
    try:
        a.stdin.write(names)
        a.stdin.close()
    except OSError:
        pass
    rb, ra = b.wait(), a.wait()
    return ra == rb == 0 and all((target / n).stat().st_size == s for s, n in rows)


def main():
    if not mounted():
        log('STOPPED the Lab Drive is not mounted')
        return 3
    marks.mkdir(parents=True, exist_ok=True)
    for item in plan['ledgers']:
        name, source, target = item['name'], item['source'], root / item['name']
        whole, listed = marks / (name + '.ALL.json'), marks / (name + '.LIST.json')
        if whole.exists():
            log(name, 'already complete')
            continue
        if not listed.exists():
            rows = listing(source)
            if rows is None or len(rows) != item['files'] and item['files']:
                log('STOPPED', name, 'list from 139 is not as expected', None if rows is None else len(rows))
                return 4
            put(listed, dict(source=source, files=rows))
        rows = [tuple(x) for x in json.loads(listed.read_bytes())['files']]
        target.mkdir(exist_ok=True)
        todo = pieces(rows)
        log(name, 'files', len(rows), 'bytes', sum(a for a, _ in rows), 'pieces', len(todo))
        for k, part in enumerate(todo):
            mark = marks / ('%s.%04d.json' % (name, k))
            if mark.exists():
                continue
            for t in range(1, plan['tries'] + 1):
                if (HERE / 'STOP').exists():
                    log('STOPPED by the file STOP before', name, k)
                    return 0
                if not mounted():
                    log('STOPPED the Lab Drive is gone, at', name, k)
                    return 3
                t0, ok = time.time(), False
                try:
                    ok = fetch(source, target, part)
                except OSError as e:
                    log(name, k, 'error', type(e).__name__, e.errno)
                if ok and mounted():
                    break
                log(name, k, 'try', t, 'failed')
                time.sleep(plan['pause_s'])
            else:
                log('STOPPED', name, k, 'failed', plan['tries'], 'times')
                return 5
            size, used = sum(a for a, _ in part), time.time() - t0
            put(mark, dict(piece=k, files=part))
            log(name, k + 1, 'of', len(todo), 'MB/s %.0f' % (size / 1e6 / max(used, 1e-3)))
            if limit():
                time.sleep(max(0, size / 1e6 / limit() - used))
        put(whole, dict(pieces=len(todo), files=len(rows), bytes=sum(a for a, _ in rows)))
        log(name, 'COMPLETE')
    log('ALL COMPLETE')
    return 0


if __name__ == '__main__':
    code = main()
    log('EXIT', code)
    sys.exit(code)
