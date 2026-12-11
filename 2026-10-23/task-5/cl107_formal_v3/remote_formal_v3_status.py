"""CL107 formal v3: one status read, from tpack_t7r1/remote_t7_status.py (4d016635...) with read-only additions: ps of the job's children and of their sessions, nvidia-smi at read time, the size and mtime (no content) of every .ckpt under the run root; r2: the sha256 of each file named in hash_only_names (hashed in place, never sent back), and two samples, proc_gap_s apart, of /proc/<pid>/stat for the job and every process in the children's sessions plus /proc/stat, for CPU use and iowait; r3: for every process of this account seen on the GPU (now, by nvidia-smi, or earlier, in the job's own gpu_other / gpu_sample rows) its command line and start time from /proc and ps, or that it is gone.  Otherwise as T7: one status read.  Sent on stdin to the server's Python with -B -I -S.  Read only: it writes nothing on the server and signals nothing.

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
    return run_cmd(['ps', '-o', PS_FIELDS, '-p', str(int(pid))])


def ps_select(flag, pid):
    return run_cmd(['ps', '-o', PS_FIELDS, flag, str(int(pid))])


def run_cmd(argv):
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


def read_small(path):
    try:
        with open(path, 'rb') as fh:
            return fh.read(TEXT_CAP).decode('ascii', 'replace')
    except OSError as exc:
        return {'error': repr(exc)}


def proc_sample(label, pids):
    emit('proc_sample', label=label, monotonic_s=time.monotonic(), time_ns=time.time_ns(), clk_tck=os.sysconf('SC_CLK_TCK'), cpu_count=os.cpu_count(),
         proc_stat=read_small('/proc/stat'), pid_stat={str(p): read_small('/proc/%d/stat' % p) for p in pids})


def hash_in_place(path):
    """sha256 of the whole file, read in chunks here; no byte of it is sent back."""
    try:
        s = check_components(path)
        h = hashlib.sha256()
        with open(path, 'rb') as fh:
            while True:
                block = fh.read(CHUNK)
                if not block:
                    break
                h.update(block)
        emit('hash_only', path=path, size=s.st_size, mtime_ns=s.st_mtime_ns, sha256=h.hexdigest())
    except (OSError, ValueError) as exc:
        emit('hash_only', path=path, state='failed', error=repr(exc))


def proc_uid(pid):
    text = read_small('/proc/%d/status' % pid)
    if not isinstance(text, str):
        return None
    for line in text.splitlines():
        if line.startswith('Uid:'):
            fields = line.split()
            return int(fields[1]) if len(fields) > 1 and fields[1].isdigit() else None
    return None


def own_gpu_processes(apps_stdout, uid):
    """This account's processes seen on the GPU: pids from the nvidia-smi apps query now, and pids the job recorded (gpu_other with
    this uid, gpu_sample's own pid).  For each: /proc cmdline, the starttime field of /proc stat, ps lstart and args; gone if absent.
    Other accounts' processes are counted, not described."""
    seen = {}
    for line in apps_stdout.splitlines():
        fields = [f.strip() for f in line.split(',')]
        if len(fields) >= 2 and fields[1].isdigit():
            seen.setdefault(int(fields[1]), {'now': True, 'recorded_uids': [], 'first_t_ns': None, 'last_t_ns': None, 'recorded_name': fields[3] if len(fields) > 3 else None})
    try:
        with open(DDIR + '/job/rows.jsonl', 'rb') as fh:
            for raw in fh:
                try:
                    row = json.loads(raw)
                except ValueError:
                    continue
                if row.get('section') == 'gpu_other' and str(row.get('pid', '')).isdigit():
                    pid, uids = int(row['pid']), row.get('uids') or []
                elif row.get('section') == 'gpu_sample' and isinstance(row.get('pid'), int):
                    pid, uids = row['pid'], [uid]
                else:
                    continue
                e = seen.setdefault(pid, {'now': False, 'recorded_uids': [], 'first_t_ns': None, 'last_t_ns': None, 'recorded_name': None})
                for u in uids:
                    if u not in e['recorded_uids']:
                        e['recorded_uids'].append(u)
                e['first_t_ns'] = e['first_t_ns'] or row.get('t_ns')
                e['last_t_ns'] = row.get('t_ns')
                e['recorded_name'] = row.get('name') or e['recorded_name']
    except OSError as exc:
        emit('own_gpu_process', state='rows_unreadable', error=repr(exc))
    others = 0
    for pid in sorted(seen):
        e = seen[pid]
        live_uid = proc_uid(pid)
        if live_uid != uid and not (live_uid is None and uid in e['recorded_uids']):
            others += 1
            continue
        cmd = read_small('/proc/%d/cmdline' % pid)
        st = read_small('/proc/%d/stat' % pid)
        start_ticks = None
        if isinstance(st, str) and ')' in st:
            rest = st[st.rfind(')') + 2:].split()
            start_ticks = int(rest[19]) if len(rest) > 19 and rest[19].isdigit() else None
        emit('own_gpu_process', pid=pid, live=live_uid is not None, live_uid=live_uid, on_gpu_now=e['now'], recorded_uids=e['recorded_uids'], recorded_name=e['recorded_name'],
             first_seen_t_ns=e['first_t_ns'], last_seen_t_ns=e['last_t_ns'], cmdline=cmd.split(chr(0)) if isinstance(cmd, str) else cmd, start_ticks=start_ticks,
             ps=ps_select('-p', pid) if live_uid is not None else None)
    emit('own_gpu_process_summary', own_uid=uid, candidates=len(seen), other_accounts_not_described=others)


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
    proc_pids = []
    if started and isinstance(started.get('pid'), int):
        job_row = ps_row(started['pid'])
        now = lstart_of(job_row)
        same = None if now is None else (now == ' '.join(str(started.get('lstart')).split()))
        ended = job_row['returncode'] == 0 and job_row['stdout'].split()[5:6] and job_row['stdout'].split()[5].startswith('Z')
        emit('ps', who='job', row=job_row, recorded_pid=started['pid'], recorded_lstart=started.get('lstart'), recorded_start_ticks=started.get('start_ticks'), same_start=same, running=bool(same) and not ended)
        kids = ps_select('--ppid', started['pid'])
        emit('ps', who='job_children', row=kids, parent_pid=started['pid'])
        proc_pids.append(int(started['pid']))
        for line in kids['stdout'].splitlines():
            fields = line.split()
            if fields and fields[0].isdigit():
                sess = ps_select('-s', int(fields[0]))
                emit('ps', who='child_session', row=sess, session_id=int(fields[0]))
                for member in sess['stdout'].splitlines():
                    mf = member.split()
                    if mf and mf[0].isdigit() and int(mf[0]) not in proc_pids:
                        proc_pids.append(int(mf[0]))
    proc_sample('first', proc_pids)
    time.sleep(PAYLOAD['proc_gap_s'])
    proc_sample('second', proc_pids)
    apps_stdout = ''
    for argv in (['nvidia-smi', '--query-gpu=index,uuid,pci.bus_id,name,memory.used,memory.total,utilization.gpu,compute_mode', '--format=csv,noheader,nounits'],
                 ['nvidia-smi', '--query-compute-apps=gpu_uuid,pid,used_memory,process_name', '--format=csv,noheader,nounits'], ['nvidia-smi']):
        try:
            res = run_cmd(argv)
            emit('nvidia_smi', row=res, local_time_ns=time.time_ns())
            if len(argv) > 1 and argv[1].startswith('--query-compute-apps'):
                apps_stdout = res['stdout']
        except OSError as exc:
            emit('nvidia_smi', argv=argv, state='failed', error=repr(exc), local_time_ns=time.time_ns())
    own_gpu_processes(apps_stdout, uid)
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
                if name.endswith('.ckpt'):
                    try:
                        s = check_components(os.path.join(base, name))
                        emit('ckpt_meta', path=os.path.join(base, name), size=s.st_size, mtime_ns=s.st_mtime_ns, regular=stat.S_ISREG(s.st_mode))
                    except (OSError, ValueError) as exc:
                        emit('ckpt_meta', path=os.path.join(base, name), state='stat_failed', error=repr(exc))
                if name in PAYLOAD['hash_only_names']:
                    hash_in_place(os.path.join(base, name))
                if name in PAYLOAD['record_names']:
                    send_file(os.path.join(base, name))
    emit('done', all_read=True, content_bytes=TOTAL['bytes'], note='a reading at this moment; it changes nothing on the server and decides nothing')


if __name__ == '__main__':
    main()
