from pathlib import Path
import difflib
import hashlib
import io
import tarfile

root = Path(__file__).resolve().parents[1]
src = root / 'V1_3_PACKAGE_CL739_final.tar'
dst = root / 'v1_3_final2/code'
assert hashlib.sha256(src.read_bytes()).hexdigest() == 'dc4a9af0c9d3e683737b0d536a19f673a8968393fd2ada54c096c5db471c5c48'
dst.mkdir(parents=True, exist_ok=False)
diff = []
hashes = []
with tarfile.open(src) as old, tarfile.open(root / 'V1_3_PACKAGE_CL739_final2.tar', 'x') as new:
    for member in old:
        name = member.name
        assert member.isfile() and not Path(name).is_absolute() and '..' not in Path(name).parts
        before = old.extractfile(member).read()
        after = before
        if name == 'cl162/s07_watchdog.py':
            s = before.decode()
            a = s.index('  - deadline:')
            z = s.index('Only the standard', a)
            s = s[:a] + '''  - deadline: start best-effort publication, allow up to half the fixed margin for normal storage, then signal the
    parent independently of the writer. After pipe closure, confirm termination in an owned record if available.
    A process in uninterruptible kernel I/O can take the signal only after that I/O returns.
''' + s[z:]
            a = s.index('    # r5 fix')
            z = s.index('    elapsed =', a)
            s = s[:a] + s[z:]
            s = s.replace('    ours = write_new(final, rec)', '''    published = threading.Event()
    ours = False

    def publish():
        nonlocal ours
        try:
            ours = write_new(final, rec)
        except OSError:
            pass
        finally:
            published.set()

    threading.Thread(target=publish, daemon=True).start()
    published.wait(KILL_WAIT_S / 2)  # bounded chance for the record to be visible when the driver observes exit''')
            s = s.replace('if ours and gone:', 'if gone and published.is_set() and ours:')
            after = s.encode()
        if name == 'cl162/run_planted.py':
            s = before.decode().replace('import time\n', 'import time\nfrom contextlib import contextmanager\n', 1)
            s = s.replace('def main(argv=None):', '''@contextmanager
def atomic_output(path):
    # Each group attempt owns a fresh output directory and has a single 05 writer.
    tmp = path + '.partial'
    with open(tmp, 'x', encoding='utf-8') as stream:
        yield stream
    os.replace(tmp, path)


def main(argv=None):''')
            for filename in ('DONE.json', 'MANIFEST.json'):
                old_open = "with open(os.path.join(a.out, '%s'), 'w', encoding='utf-8')" % filename
                assert s.count(old_open) == 1
                s = s.replace(old_open, "with atomic_output(os.path.join(a.out, '%s'))" % filename)
            after = s.encode()
        if after != before:
            diff.extend(difflib.unified_diff(before.decode().splitlines(True), after.decode().splitlines(True),
                                             'final/' + name, 'final2/' + name))
        path = dst / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(after)
        hashes.append(hashlib.sha256(after).hexdigest() + '  ' + name)
        member.size = len(after)
        new.addfile(member, io.BytesIO(after))
for output, data in [('records/final2_vs_final.diff', ''.join(diff)), ('V1_3_FINAL2_FILE_SHA.txt', '\n'.join(hashes)+'\n')]:
    with (root / output).open('xb') as f:
        f.write(data.encode())
print('packaged', len(hashes), 'files')
