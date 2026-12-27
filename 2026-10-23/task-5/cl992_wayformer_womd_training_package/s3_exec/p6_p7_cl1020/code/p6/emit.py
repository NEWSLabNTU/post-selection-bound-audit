"""P6 step 1 (runs on 142, read-only): check every listed file against its bound digest, then write one tar to stdout.
Nothing is written on the host.  Messages go to stderr.  Nothing is sent unless every digest matches.
usage: python3 -I -S -B emit.py   (the manifest JSON is the variable MANIFEST_JSON put in front by make_p6.py)"""
import hashlib
import io
import json
import os
import stat
import sys
import tarfile


def emit(manifest, out, log):
    held, bad = [], []
    for row in manifest['files']:
        path = row['source']
        if os.path.realpath(path) != path or not stat.S_ISREG(os.lstat(path).st_mode):
            bad.append((path, 'not a regular file at its own path'))
            continue
        with open(path, 'rb') as handle:
            data = handle.read()
        got = hashlib.sha256(data).hexdigest()
        if got != row['sha256']:
            bad.append((path, 'digest ' + got))
        if row.get('bytes') is not None and len(data) != row['bytes']:
            bad.append((path, 'size %d' % len(data)))
        held.append((row['name'], data))
    if bad:
        for item in bad:
            log.write('REFUSED %s: %s\n' % item)
        log.write('NOTHING_SENT\n')
        return 3
    with tarfile.open(fileobj=out, mode='w|', format=tarfile.USTAR_FORMAT) as tar:
        for name, data in held:
            info = tarfile.TarInfo(name)
            info.size, info.mode = len(data), 0o444
            tar.addfile(info, io.BytesIO(data))
    out.flush()
    log.write('EMITTED files=%d bytes=%d\n' % (len(held), sum(len(d) for _, d in held)))
    return 0


if __name__ == '__main__':
    sys.exit(emit(json.loads(MANIFEST_JSON), sys.stdout.buffer, sys.stderr))  # noqa: F821
