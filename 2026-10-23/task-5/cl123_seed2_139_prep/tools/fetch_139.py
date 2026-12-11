"""CL123: copy files from the 139 sandbox to evidence/ through the wrapper only (one `cat` per file, then one `sha256sum` for all of them).
The bytes saved are the wrapper's own stdout.txt of that call; the local SHA must equal the remote sha256sum or the file is reported BAD.
  python -B tools/fetch_139.py LOCAL_DIR REMOTE_DIR NAME [NAME ...]     (NAME relative to REMOTE_DIR; saved under LOCAL_DIR by its basename)"""
import hashlib
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WRAP = os.path.join(HERE, 'sandbox_tool', 'sandbox_ssh.py')
LOG = os.path.join(HERE, 'sandbox_log')
SBX = '/mnt/wd/thsxw/cl123_sbx/'


def last_log():
    return sorted(d for d in os.listdir(LOG) if os.path.isdir(os.path.join(LOG, d)))[-1]


def call(cmd):
    p = subprocess.run([sys.executable, WRAP, '10.4.42.139', '--cmd', cmd, '--timeout', '600'], capture_output=True)
    return last_log(), p.returncode


def main(argv):
    local, remote, names = argv[0], argv[1].rstrip('/'), argv[2:]
    if not remote.startswith(SBX):
        raise SystemExit('only files under %s' % SBX)
    os.makedirs(local, exist_ok=True)
    log, _ = call('sha256sum ' + ' '.join('%s/%s' % (remote, n) for n in names))
    want = {}
    for line in open(os.path.join(LOG, log, 'stdout.txt'), encoding='utf-8'):
        sha, path = line.split(None, 1)
        want[path.strip()] = sha
    for n in names:
        log, _ = call('cat %s/%s' % (remote, n))
        dst = os.path.join(local, os.path.basename(n))
        if os.path.exists(dst):
            raise SystemExit('exists: %s' % dst)
        shutil.copyfile(os.path.join(LOG, log, 'stdout.txt'), dst)
        got = hashlib.sha256(open(dst, 'rb').read()).hexdigest()
        ok = got == want.get('%s/%s' % (remote, n))
        print('%s %s %s (%s)' % ('OK ' if ok else 'BAD', got, dst, log))


if __name__ == '__main__':
    main(sys.argv[1:])
