"""CL v0.98 CSHA job: one streaming SHA-256 of each named file, one after another, nothing in parallel.  Deployed by remote_csha_start.py, started detached in its own session with stdin /dev/null; no SSH is attached.

The source files are only read.  Each is read up to its registered size and never a byte further; the group is read up to the registered total.  Any anomaly (path missing, size differs, read error, change during the read) saves what is known, writes a failed terminal state and stops the group: the next target is not opened.
Digests already finished stay in the results, and a stopped group is never written as passed.  Nothing is retried, signalled or cleaned.  Every value this job obtains is a value read now, not one an old receipt recorded."""
import hashlib
import json
import os
import resource
import stat
import sys
import time

PAYLOAD_PATH, PAYLOAD_SHA256, JOB_PATH, JOB_SHA256 = sys.argv[1:5]
CHUNK = 1 << 20
ANOMALIES = ('path_missing', 'not_regular', 'size_mismatch', 'read_error', 'changed_during_read')


def emit(section, row=None, **kw):
    out = {'section': section, 't_ns': time.time_ns()}
    if row:
        out.update(row)
    out.update(kw)
    sys.stdout.write(json.dumps(out, sort_keys=True, ensure_ascii=True, default=repr) + '\n')
    sys.stdout.flush()


class Refused(ValueError):
    pass


def read_bound(path, want):
    with open(path, 'rb') as fh:
        data = fh.read()
    if hashlib.sha256(data).hexdigest() != want:
        raise Refused('%s differs from the SHA it was started with' % path)
    return json.loads(data)


def check_components(path):
    """lstat every component from the root down, never following a link; any symlink is an unauthorized link."""
    cur, s = '', None
    for part in path.split('/')[1:]:
        cur += '/' + part
        s = os.lstat(cur)
        if stat.S_ISLNK(s.st_mode):
            raise Refused('unauthorized symlink component: %s' % cur)
    return s


def facts(s):
    """What must not move between the look before the read and the look after it.  Access time is left out: reading changes it."""
    return {'size': s.st_size, 'mtime_ns': s.st_mtime_ns, 'ctime_ns': s.st_ctime_ns, 'inode': s.st_ino, 'device': s.st_dev, 'mode': oct(s.st_mode)}


def over_limit():
    return time.monotonic() - START >= PAYLOAD['limit_s']


def hash_one(index, target, ctx):
    """One target to one result row.  conclusion is read, an anomaly, or incomplete (the job limit passed during the read).  A digest that is not read is void: it is kept for the evidence under another name."""
    path, size = target['path'], target['size']
    row = {'index': index, 'path': path, 'registered_bytes': size, 'read_limit_bytes': size, 'bytes_read': 0, 'sha256': None, 'voided_sha256': None, 'stat_before': None, 'stat_after': None, 'stat_after_path': None, 'label': PAYLOAD['label'], 'time_start_ns': time.time_ns(), 'why': None}
    try:
        try:
            before = check_components(path)
        except FileNotFoundError as exc:
            return dict(row, conclusion='path_missing', why=repr(exc))
        except Refused as exc:
            return dict(row, conclusion='not_regular', why=str(exc))
        row['stat_before'] = facts(before)
        if not stat.S_ISREG(before.st_mode):
            return dict(row, conclusion='not_regular', why='not a regular file')
        if before.st_size != size:
            return dict(row, conclusion='size_mismatch', why='%d on disk, %d registered; not opened' % (before.st_size, size))
        digest = hashlib.sha256()
        emit('target_start', index=index, path=path, registered_bytes=size)
        with open(path, 'rb', buffering=0) as fh:
            opened = os.fstat(fh.fileno())
            if facts(opened) != facts(before):
                return dict(row, conclusion='changed_during_read', why='the file opened is not the one looked at', stat_after=facts(opened))
            done, next_progress = 0, PAYLOAD['progress_bytes']
            while done < size:
                if over_limit():
                    return dict(row, conclusion='incomplete', bytes_read=done, why='the job limit passed during this read')
                data = fh.read(min(CHUNK, size - done))
                if not data:
                    break
                digest.update(data)
                done += len(data)
                ctx['read_bytes'] += len(data)
                if done >= next_progress:
                    next_progress += PAYLOAD['progress_bytes']
                    emit('progress', index=index, bytes_read=done, group_bytes_read=ctx['read_bytes'])
            row['bytes_read'] = done
            after = os.fstat(fh.fileno())
        row['stat_after'] = facts(after)
        try:
            row['stat_after_path'] = facts(check_components(path))
        except (OSError, Refused) as exc:
            return dict(row, conclusion='changed_during_read', voided_sha256=digest.hexdigest(), why='the path after the read: %r' % (exc,))
        if done != size:
            return dict(row, conclusion='changed_during_read', voided_sha256=digest.hexdigest(), why='ended after %d of %d bytes' % (done, size))
        if row['stat_after'] != row['stat_before'] or row['stat_after_path'] != row['stat_before']:
            return dict(row, conclusion='changed_during_read', voided_sha256=digest.hexdigest(), why='the file differs after the read')
        return dict(row, conclusion='read', sha256=digest.hexdigest())
    except OSError as exc:
        return dict(row, conclusion='read_error', why=repr(exc)[:1500])


def append_result(fd, row):
    data = json.dumps(dict(row, time_end_ns=time.time_ns()), sort_keys=True, ensure_ascii=True, default=repr).encode('utf-8') + b'\n'
    done = 0
    while done < len(data):
        done += os.write(fd, data[done:])
    os.fsync(fd)


def write_terminal(row):
    """The state the job ended in, in one exclusive file.  One whole write or no terminal state at all: a status read shows the absence as gone without a terminal state, never as a pass."""
    fd = os.open(DDIR + '/job/terminal.json', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o444)
    try:
        data = json.dumps(row, sort_keys=True, ensure_ascii=True, default=repr).encode('utf-8') + b'\n'
        done = 0
        while done < len(data):
            done += os.write(fd, data[done:])
        os.fsync(fd)
    finally:
        os.close(fd)


def finish(ctx, state, reason, statuses):
    row = {'state': state, 'reason': reason, 'group_passed': state == 'completed', 'targets': statuses, 'targets_total': len(TARGETS), 'targets_read': sum(1 for s in statuses if s['status'] == 'read'), 'targets_not_opened': sum(1 for s in statuses if s['status'] == 'not_opened'),
           'group_bytes_read': ctx['read_bytes'], 'group_read_limit_bytes': PAYLOAD['total_read_limit_bytes'], 'elapsed_s': time.monotonic() - START, 'time_ns': time.time_ns(), 'label': PAYLOAD['label'],
           'scope': 'digests of the finished targets stay in the results; only state completed covers the group; this is no freeze and no acceptance'}
    emit('done', row)
    write_terminal(row)


def main():
    resource.setrlimit(resource.RLIMIT_FSIZE, (PAYLOAD['file_write_limit_bytes'], PAYLOAD['file_write_limit_bytes']))
    ctx = {'read_bytes': 0}
    statuses = [{'index': i, 'path': t['path'], 'status': 'not_opened'} for i, t in enumerate(TARGETS)]
    emit('job_start', pid=os.getpid(), argv=sys.argv, limit_s=PAYLOAD['limit_s'], targets=len(TARGETS), total_read_limit_bytes=PAYLOAD['total_read_limit_bytes'], file_write_limit_bytes=PAYLOAD['file_write_limit_bytes'])
    results = os.open(DDIR + '/job/results.jsonl', os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_APPEND, 0o644)
    try:
        for index, target in enumerate(TARGETS):
            if over_limit():
                finish(ctx, 'stopped_job_limit', 'the job limit passed before target %d; it was not opened' % index, statuses)
                return
            if ctx['read_bytes'] + target['size'] > PAYLOAD['total_read_limit_bytes']:
                finish(ctx, 'stopped_read_limit', 'target %d would pass the group read limit; it was not opened' % index, statuses)
                return
            row = hash_one(index, target, ctx)
            statuses[index]['status'] = row['conclusion']
            statuses[index]['sha256'] = row['sha256']
            append_result(results, row)
            if row['conclusion'] == 'incomplete':
                finish(ctx, 'stopped_job_limit', row['why'], statuses)
                return
            if row['conclusion'] in ANOMALIES:
                finish(ctx, 'stopped_anomaly', 'target %d %s: %s' % (index, row['conclusion'], row['why']), statuses)
                return
        if ctx['read_bytes'] != PAYLOAD['total_read_limit_bytes'] or any(s['status'] != 'read' for s in statuses):
            finish(ctx, 'stopped_anomaly', 'the group read %d bytes, registered %d' % (ctx['read_bytes'], PAYLOAD['total_read_limit_bytes']), statuses)
            return
        finish(ctx, 'completed', 'every target read whole, unchanged, at its registered size', statuses)
    except OSError as exc:
        finish(ctx, 'stopped_write_failure', 'a job file could not be written: %r' % (exc,), statuses)
    finally:
        os.close(results)


START = time.monotonic()
PAYLOAD = read_bound(PAYLOAD_PATH, PAYLOAD_SHA256)
JOB = read_bound(JOB_PATH, JOB_SHA256)
DDIR = PAYLOAD['deploy_dir']
TARGETS = PAYLOAD['targets']

if __name__ == '__main__':
    main()
