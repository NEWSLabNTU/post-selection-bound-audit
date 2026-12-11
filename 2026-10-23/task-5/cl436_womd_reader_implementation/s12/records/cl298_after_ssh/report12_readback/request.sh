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
    'runs/formal/RUN.json',
    'out_part3/formal_check.txt',
    'SIZES_dev32_formal.json',
    'SIZES_dev33_formal.json',
    'BUDGET.json',
    'out_part3/budget.txt',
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
        return {
            'path': relative, 'source': source, 'resolved': resolved, 'before': before, 'after': after,
            'size': len(data), 'sha256': hashlib.sha256(data).hexdigest(),
            'data': base64.b64encode(data).decode('ascii'),
        }
    finally:
        for fd in reversed(descriptors):
            os.close(fd)


def frame(reader):
    rows = [reader(path) for path in PATHS]
    keys = {(row['before']['dev'], row['before']['ino']) for row in rows}
    if len(keys) != len(PATHS):
        raise ValueError('duplicate file identity')
    return '\n'.join(['CL298_READBACK_V1_BEGIN'] +
                     [json.dumps(row, sort_keys=True) for row in rows] +
                     ['CL298_READBACK_V1_END 6']) + '\n'


if __name__ == '__main__':
    print(frame(read_one), end='')
CL298_PY
