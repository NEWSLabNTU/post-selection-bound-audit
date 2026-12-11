set -eu
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Ins
PYTHONDONTWRITEBYTECODE=1 python3 -B - <<'CL298_PY'
import base64
import hashlib
import json
import os
import stat

ROOT = '/home/thsxw/cl436_womd_reader/t33s'
PATHS = (
    'out/t1_check.txt',
    't1/rehearsal_real/REHEARSAL_EVIDENCE.json',
    'out/t3.txt',
    't3/normal.json',
    't3/frozen_not_on_path.json',
    't3/addendum_altered.json',
    't1/rehearsal.time',
    'out/release_overhead.txt',
    'layout.json',
)
LIMIT = 2 * 1024 * 1024


def identity(st):
    return {
        'dev': st.st_dev, 'ino': st.st_ino, 'mode': st.st_mode,
        'size': st.st_size, 'mtime_ns': st.st_mtime_ns, 'ctime_ns': st.st_ctime_ns,
    }


def read_one(relative):
    source = ROOT + '/' + relative
    parts = source.split('/')[1:]
    descriptors = []
    try:
        descriptors.append(os.open('/', os.O_RDONLY | os.O_DIRECTORY))
        for component in parts[:-1]:
            descriptors.append(os.open(component, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW,
                                       dir_fd=descriptors[-1]))
        parent = descriptors[-1]
        fd = os.open(parts[-1], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=parent)
        descriptors.append(fd)
        fd_link = '/proc/self/fd/%d' % fd
        resolved = os.readlink(fd_link)
        before = identity(os.fstat(fd))
        if resolved != source or not stat.S_ISREG(before['mode']) or not 0 < before['size'] <= LIMIT:
            raise ValueError('unexpected path, type or size')
        with os.fdopen(os.dup(fd), 'rb') as stream:
            data = stream.read(before['size'] + 1)
        after = identity(os.fstat(fd))
        named = identity(os.stat(parts[-1], dir_fd=parent, follow_symlinks=False))
        if before != after or after != named or os.readlink(fd_link) != source or len(data) != before['size']:
            raise ValueError('unstable or partial read')
        row = {
            'path': relative, 'source': source, 'resolved': resolved, 'before': before, 'after': after,
            'size': len(data), 'sha256': hashlib.sha256(data).hexdigest(),

        }
        if relative == 'layout.json':
            count = json.loads(data)['prenative']
            if type(count) is not int or count < 0:
                raise ValueError('invalid layout count')
            row['prenative'] = count
        else:
            row['data'] = base64.b64encode(data).decode('ascii')
        return row
    except FileNotFoundError:
        if len(descriptors) == len(parts) + 1:
            raise
        return {'path': relative, 'status': 'missing'}
    finally:
        for fd in reversed(descriptors):
            os.close(fd)


def frame(reader):
    rows = [reader(path) for path in PATHS]
    keys = {(row['before']['dev'], row['before']['ino']) for row in rows if 'before' in row}
    if len(keys) != sum('before' in row for row in rows):
        raise ValueError('duplicate file identity')
    return '\n'.join(['CL298_ORIGINALS_V1_BEGIN'] +
                     [json.dumps(row, sort_keys=True) for row in rows] +
                     ['CL298_ORIGINALS_V1_END 9']) + '\n'


if __name__ == '__main__':
    print(frame(read_one), end='')
CL298_PY
