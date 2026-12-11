"""CL v0.98 T4-T6 wait-and-run: one status read.  Sent on stdin to the server's Python with -B -I -S.  Read only: it writes nothing on the server and signals nothing.

It reads the named job files, logs, configs and the small records of the named run roots, each under a size cap, and ps for the job PID and the ledger daemon PID.  Checkpoints and sample lists stay where they are."""
import base64
import hashlib
import json
import os
import selectors
import socket
import stat
import subprocess
import sys
import time

PAYLOAD = json.loads(base64.b64decode(PAYLOAD_B64).decode('utf-8'))  # noqa: F821 (prepended by the runner)
PAYLOAD_SHA = hashlib.sha256(PAYLOAD_B64.encode('ascii')).hexdigest()  # noqa: F821
DDIR = PAYLOAD['deploy_dir']
WD = PAYLOAD['write_domain']
CAPS = PAYLOAD['caps']
CHUNK = 1 << 20
TEXT_CAP = 64 * 1024
PS_FIELDS = 'pid=,ppid=,pgid=,sid=,uid=,stat=,etimes=,lstart=,args='
TOTAL = {'bytes': 0}


def emit(section, row=None, **kw):
    out = {'section': section, 't_ns': time.time_ns()}
    if row:
        out.update(row)
    out.update(kw)
    sys.stdout.write(json.dumps(out, sort_keys=True, ensure_ascii=True, default=repr) + '\n')
    sys.stdout.flush()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def check_components(path):
    cur, s = '', None
    for part in path.split('/')[1:]:
        cur += '/' + part
        s = os.lstat(cur)
        if stat.S_ISLNK(s.st_mode):
            raise ValueError('unauthorized symlink component: %s' % cur)
    return s


def send_file(path):
    """One named file: what fits under its cap, the end of it if it is longer, since these files only grow at the end.  The whole-group cap stops further content; a file still gets its size."""
    row = {'path': path}
    try:
        s = check_components(path)
    except FileNotFoundError:
        emit('file_meta', row, state='absent')
        return
    except (OSError, ValueError) as exc:
        emit('file_meta', row, state='read_failed', error=repr(exc))
        return
    if not stat.S_ISREG(s.st_mode):
        emit('file_meta', row, state='not_a_file')
        return
    row.update(size=s.st_size, mtime_ns=s.st_mtime_ns)
    room = CAPS['total'] - TOTAL['bytes']
    if room <= 0:
        emit('file_meta', row, state='group_cap_reached')
        return
    want = min(CAPS['file'], room, s.st_size)
    with open(path, 'rb') as fh:
        if s.st_size > want:
            fh.seek(s.st_size - want)
        data = fh.read(want)
    TOTAL['bytes'] += len(data)
    emit('file_meta', row, state='read', sent=len(data), whole=len(data) == s.st_size, sha256=sha(data))
    parts = (len(data) + CHUNK - 1) // CHUNK
    for i in range(parts):
        emit('file_part', item=path, part=i, parts=parts, b64=base64.b64encode(data[i * CHUNK:(i + 1) * CHUNK]).decode('ascii'))


def ps_row(pid):
    argv = ['ps', '-o', PS_FIELDS, '-p', str(int(pid))]
    env = dict(os.environ)
    env['LC_ALL'] = 'C'
    proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, close_fds=True, env=env)
    bufs, open_pipes = {'out': b'', 'err': b''}, 2
    sel = selectors.DefaultSelector()
    sel.register(proc.stdout, selectors.EVENT_READ, 'out')
    sel.register(proc.stderr, selectors.EVENT_READ, 'err')
    while open_pipes:
        for key, _ in sel.select():
            data = os.read(key.fileobj.fileno(), 65536)
            if not data:
                sel.unregister(key.fileobj)
                open_pipes -= 1
            elif len(bufs[key.data]) < TEXT_CAP:
                bufs[key.data] += data[:TEXT_CAP - len(bufs[key.data])]
    sel.close()
    rc = proc.wait()
    proc.stdout.close()
    proc.stderr.close()
    return {'argv': argv, 'returncode': rc, 'stdout': bufs['out'].decode('utf-8', 'replace'), 'stderr': bufs['err'].decode('utf-8', 'replace')}


def lstart_of(row):
    """lstart is five fixed words in the C locale, after the seven fields before it."""
    fields = row['stdout'].split()
    return ' '.join(fields[7:12]) if row['returncode'] == 0 and len(fields) >= 12 else None


def job_identity():
    try:
        s = check_components(DDIR + '/job/job_started.json')
        if not stat.S_ISREG(s.st_mode) or s.st_size > TEXT_CAP:
            raise ValueError('the start record has another form')
        with open(DDIR + '/job/job_started.json', 'rb') as fh:
            return json.loads(fh.read(TEXT_CAP))
    except (OSError, ValueError) as exc:
        emit('job_identity', state='not_known', error=repr(exc))
        return None


def main():
    uid = os.getuid()
    emit('identity_time', uid=uid, euid=os.geteuid(), hostname=socket.gethostname(), payload_sha256=PAYLOAD_SHA, remote_script_sha256=PAYLOAD.get('remote_script_sha256'), python_localtime=time.strftime('%Y-%m-%dT%H:%M:%S%z %Z', time.localtime()), time_ns=time.time_ns())
    started = job_identity()
    job_row = None
    if started and isinstance(started.get('pid'), int):
        job_row = ps_row(started['pid'])
        now = lstart_of(job_row)
        same = None if now is None else (now == ' '.join(str(started.get('lstart')).split()))
        ended = job_row['returncode'] == 0 and job_row['stdout'].split()[5:6] and job_row['stdout'].split()[5].startswith('Z')
        emit('ps', who='job', row=job_row, recorded_pid=started['pid'], recorded_lstart=started.get('lstart'), recorded_start_ticks=started.get('start_ticks'), same_start=same, running=bool(same) and not ended)
    ledger_row = ps_row(PAYLOAD['ledger_pid'])
    emit('ps', who='ledger_daemon', row=ledger_row, recorded_pid=PAYLOAD['ledger_pid'], running=ledger_row['returncode'] == 0)
    for name in PAYLOAD['job_files']:
        send_file(DDIR + '/job/' + name)
    for run_id in PAYLOAD['run_ids']:
        send_file(DDIR + '/configs/' + run_id + '.json')
    for step_id in PAYLOAD['log_ids']:
        send_file(DDIR + '/logs/' + step_id + '.stdout')
        send_file(DDIR + '/logs/' + step_id + '.stderr')
    for run_id in PAYLOAD['run_ids']:
        root = WD + '/' + run_id
        for base, dirs, names in os.walk(root):
            dirs.sort()
            for name in sorted(names):
                if name in PAYLOAD['record_names']:
                    send_file(os.path.join(base, name))
    emit('done', all_read=True, content_bytes=TOTAL['bytes'], note='a reading at this moment; it changes nothing on the server and decides nothing')


if __name__ == '__main__':
    main()
