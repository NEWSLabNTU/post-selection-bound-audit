"""Fixed-file read-only collector. REQUEST is prepended locally; never imports SDK."""
import ast
import base64
import hashlib
import json
import os
from pathlib import Path
import signal
import stat
import sys
import time


def emit(row):
    sys.stdout.write(json.dumps(row, ensure_ascii=True, separators=(',', ':')) + '\n')
    sys.stdout.flush()


def snapshot(st):
    return {k: getattr(st, k) for k in ('st_dev', 'st_ino', 'st_mode', 'st_size', 'st_mtime_ns', 'st_ctime_ns')}


def expire(signum, frame):
    raise TimeoutError('60-second read deadline')


def checked_path(path):
    p = Path(path)
    if not p.is_absolute() or '..' in p.parts or not str(p).startswith(REQUEST['project'] + '/'):
        raise RuntimeError('path outside fixed project')
    for part in reversed((p,) + tuple(p.parents)):
        st = part.lstat()
        if stat.S_ISLNK(st.st_mode):
            raise RuntimeError('symlink in fixed path: ' + str(part))
        if part != p and not stat.S_ISDIR(st.st_mode):
            raise RuntimeError('non-directory parent: ' + str(part))
    st = p.lstat()
    if not stat.S_ISREG(st.st_mode):
        raise RuntimeError('not a regular file: ' + path)
    return p, st


def imported_modules(raw):
    tree = ast.parse(raw)
    result = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            result.update(n.name for n in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            result.add(node.module)
    return sorted(result)


def main():
    signal.signal(signal.SIGALRM, expire)
    signal.alarm(60)
    started = time.time_ns()
    counts = {'source': 0, 'metadata': 0}
    completed = []
    conditional = []
    stage = None
    try:
        for row in REQUEST['remote_files']:
            stage = row['path']
            raw, report = read_one(row, counts)
            emit(report)
            completed.append(stage)
            if row.get('dependency_root'):
                imports = imported_modules(raw)
                conditional.append({'source': stage, 'imports': imports})
                if 'tempfile' in imports:
                    temp = REQUEST['conditional_files']['tempfile']
                    stage = temp['path']
                    temp_raw, report = read_one(temp, counts)
                    emit(report)
                    completed.append(stage)
                    temp_imports = imported_modules(temp_raw)
                    conditional.append({'source': stage, 'imports': temp_imports})
                    if 'shutil' in temp_imports:
                        sh = REQUEST['conditional_files']['shutil']
                        stage = sh['path']
                        _, report = read_one(sh, counts)
                        emit(report)
                        completed.append(stage)
                    else:
                        conditional.append({'path': REQUEST['conditional_files']['shutil']['path'], 'status': 'NOT_SELECTED_NO_DIRECT_IMPORT'})
                else:
                    conditional.append({'path': REQUEST['conditional_files']['tempfile']['path'], 'status': 'NOT_SELECTED_NO_DIRECT_IMPORT'})
        stage = 'project filesystem statvfs'
        usage = os.statvfs(REQUEST['project'])
        emit({'kind': 'filesystem', 'path': REQUEST['project'], 'observed_server_ns': time.time_ns(),
              'f_bavail': usage.f_bavail, 'f_frsize': usage.f_frsize,
              'available_bytes': usage.f_bavail * usage.f_frsize, 'ledger_read': False,
              'four_gates': 'NOT_RUN'})
        status = 'READ_ONLY_COMPLETE'
        error = None
    except BaseException as exc:
        status = 'STOPPED'
        error = {'type': type(exc).__name__, 'message': str(exc), 'errno': getattr(exc, 'errno', None),
                 'filename': getattr(exc, 'filename', None), 'stage': stage}
    finally:
        signal.alarm(0)
    emit({'kind': 'final', 'status': status, 'started_server_ns': started, 'finished_server_ns': time.time_ns(),
          'completed_paths': completed, 'counts_bytes': counts, 'conditional_imports': conditional,
          'error': error, 'no_sdk_import': True, 'server_business_writes': False})
    return 0 if status == 'READ_ONLY_COMPLETE' else 1


def read_one(row, counts):
    p, before = checked_path(row['path'])
    limit = row['max_bytes']
    category = row['category']
    if before.st_size > limit:
        raise RuntimeError('per-file size cap: ' + str(p))
    if counts[category] + before.st_size > REQUEST['totals'][category]:
        raise RuntimeError('aggregate size cap: ' + category)
    fd = os.open(str(p), os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC)
    try:
        opened = os.fstat(fd)
        if snapshot(opened) != snapshot(before):
            raise RuntimeError('identity/stat changed before read')
        chunks = []
        amount = 0
        while True:
            part = os.read(fd, min(1024 * 1024, limit + 1 - amount))
            if not part:
                break
            amount += len(part)
            if amount > limit:
                raise RuntimeError('grew over per-file cap')
            chunks.append(part)
        after_fd = os.fstat(fd)
    finally:
        os.close(fd)
    after = p.lstat()
    if snapshot(before) != snapshot(after_fd) or snapshot(before) != snapshot(after):
        raise RuntimeError('file changed during read')
    raw = b''.join(chunks)
    digest = hashlib.sha256(raw).hexdigest()
    counts[category] += len(raw)
    report = {'kind': 'file', 'path': str(p), 'mode': row['mode'], 'bytes': len(raw), 'sha256': digest,
              'expected_sha256': row.get('expected_sha256'), 'before': snapshot(before),
              'after': snapshot(after), 'stable': True, 'observed_server_ns': time.time_ns()}
    if row.get('expected_sha256') and digest != row['expected_sha256']:
        report['status'] = 'HASH_MISMATCH'
        emit(report)
        raise RuntimeError('expected SHA mismatch: ' + str(p))
    report['status'] = 'HASH_VERIFIED' if row['mode'] == 'hash_only' else 'CAPTURED'
    if row['mode'] == 'capture':
        report['data_b64'] = base64.b64encode(raw).decode('ascii')
    return raw, report


if __name__ == '__main__':
    raise SystemExit(main())
