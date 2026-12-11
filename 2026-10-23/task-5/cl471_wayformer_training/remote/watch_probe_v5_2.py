"""CL555 ruling 2: the remote half of watcher v5.3 (probe v5.2): one read-only reading of 142 for the v3.2 layout.  NOT approved, NOT sent.
Fed on stdin to `/usr/bin/python3 -I -S -`; standard library; prints one line "PROBE {json}".  Writes nothing.
Reads named paths of this task only: no recursion, and of processes only our own account's (pgrep -u thsxw).
v5.2 (CL555 ruling 2, sealed items A1 and A2) only adds fields; every v5.1 count, pgrep pattern and field is unchanged:
  server_epoch (142's clock at the start of the reading), gpu_list (the lines of the nvidia-smi -L v5.1 already ran), ecc_gpu0 (GPU 0's
  volatile ECC totals; a failed query is kept as a string), state_mtime, timing (per run in the state: its run_dir found one level deep
  as the daemon finds it, then mtime and bytes of timing_rank0.jsonl), log_last_epoch (the daemon log's own stamp of its last line),
  finished (runs whose state is finished)."""
import datetime
import glob
import json
import os
import re
import subprocess
import time

W, T = '/home/thsxw/wf_train', '/tmp3/thsxw_wf'
R = T + '/formal_v3_2'
PY = '/home/thsxw/cl464/venv310/bin/python'
LOG = T + '/formal_logs/formal_daemon_v3_2.log'
OUT, MK, XM = T + '/train', T + '/repack/markers', T + '/xfer/markers'
SUMS = T + '/repack/lzf/SHA256SUMS_LZF.txt'
ECC_FIELDS = 'index,ecc.errors.uncorrected.volatile.total,ecc.errors.corrected.volatile.total,ecc.mode.current'  # to be confirmed on 142 (A3)


def pids(pattern):
    p = subprocess.run(['pgrep', '-u', 'thsxw', '-f', pattern], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20)
    if p.returncode > 1:
        raise RuntimeError('pgrep rc %d' % p.returncode)
    return [int(x) for x in p.stdout.split()]


def roots(found):
    """Those whose parent is not itself among them: a forked child keeps its parent's command line."""
    out = []
    for p in found:
        try:
            with open('/proc/%d/stat' % p) as f:
                parent = int(f.read().rsplit(')', 1)[1].split()[1])
        except OSError:
            continue  # gone since it was listed
        if parent not in found:
            out.append(p)
    return out


def argv(pid):
    try:
        with open('/proc/%d/cmdline' % pid, 'rb') as f:
            return f.read().decode('utf-8', 'replace').split('\0')[:-1]
    except OSError:
        return []


def names(d):
    try:
        return sorted(os.listdir(d))
    except FileNotFoundError:
        return []


def avail(path):
    v = os.statvfs(path)
    return v.f_bavail * v.f_frsize


def ident(path):
    try:
        v = os.lstat(path)
    except FileNotFoundError:
        return None
    return '%d:%d:%d:%o' % (v.st_dev, v.st_ino, v.st_uid, v.st_mode)


def read(path):
    try:
        with open(path, encoding='utf-8', errors='replace') as f:
            return f.read()
    except FileNotFoundError:
        return None


def mtime(path):
    try:
        return os.stat(path).st_mtime
    except FileNotFoundError:
        return None


def timing(out, rid):
    """v5.2: the daemon's run_dir (formal_daemon_v3_2.py:238-240: glob <out>/<run>/runs/*/, first match) and its timing_rank0.jsonl."""
    if not re.match(r'^formal-s\d+-v\d+$', rid):
        return 'unexpected run id'
    found = glob.glob(out + '/%s/runs/*/' % rid)
    row = {'dirs': len(found), 'mtime': None, 'bytes': None}
    if found:
        try:
            v = os.stat(found[0] + 'timing_rank0.jsonl')
        except FileNotFoundError:
            return row
        row['mtime'], row['bytes'] = v.st_mtime, v.st_size
    return row


def line_epoch(line):
    """v5.2: the daemon log's own stamp (%Y-%m-%dT%H:%M:%S%z, formal_daemon_v3_2.py:47) as an epoch, or None."""
    try:
        return datetime.datetime.strptime(line.split(' ', 1)[0], '%Y-%m-%dT%H:%M:%S%z').timestamp()
    except ValueError:
        return None


def ecc0():
    """v5.2: GPU 0's volatile ECC totals.  Any failure is returned as a string and never fails the reading (sealed item A1)."""
    try:
        p = subprocess.run(['nvidia-smi', '-i', '0', '--query-gpu=' + ECC_FIELDS, '--format=csv,noheader,nounits'],
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20)
        text = p.stdout.decode('utf-8', 'replace').strip()
        parts = [x.strip() for x in text.split(',')]
        if p.returncode != 0 or len(parts) != 4 or parts[0] != '0':
            return 'unexpected answer: rc %d, %r, %r' % (p.returncode, text[:160], p.stderr.decode('utf-8', 'replace').strip()[:160])
        return {'uncorrected': int(parts[1]), 'corrected': int(parts[2]), 'mode': parts[3]}
    except Exception as exc:
        return 'query failed: %r' % (exc,)


def main():
    server_epoch = time.time()
    listed = subprocess.run(['nvidia-smi', '-L'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30, check=True)
    d = {'server_epoch': server_epoch, 'gpu_list': listed.stdout.decode('utf-8', 'replace').splitlines(), 'ecc_gpu0': ecc0()}
    formal = roots(pids('[f]ormal_daemon[^ ]*[.]py'))
    d['daemon'] = [p for p in formal if argv(p) == [PY, '-B', 'tools/formal_daemon_v3_2.py']]
    d['other_daemons'] = [p for p in formal if p not in d['daemon']]
    repack = pids('[r]epack_daemon[.]sh')
    d['repack'] = len([p for p in roots(repack) if argv(p) == ['bash', T + '/cl471/code/repack_daemon.sh']])
    d['repack_processes'] = len(repack)
    training = pids('[t]rain_entry[.]py')
    d['trainers'] = len(roots(training))
    d['trainer_processes'] = len(training)

    log = read(LOG)
    lines = [] if log is None else log[:log.rfind('\n') + 1].splitlines()
    errors = [x for x in lines if re.match(r'^\S+ loop error ', x)]
    d['log_present'] = log is not None
    d['loop_errors'] = len(errors)
    d['loop_error_last'] = errors[-1][:240] if errors else None
    d['last'] = lines[-1][:240] if lines else ''
    d['log_last_epoch'] = line_epoch(lines[-1]) if lines else None
    d['exit_line'] = any(x.endswith(' all three seeds finished; daemon exits') for x in lines)
    d['alert_lines'] = len([x for x in lines if re.match(r'^\S+ ALERT', x)])
    launched = [m.group(1) for m in (re.match(r'^\S+ launched (\S+) pid ', x) for x in lines) if m]
    stopped = [m.group(1) for m in (re.match(r'^\S+ interrupted (\S+) ', x) for x in lines) if m]

    runs, state = {}, None
    text = read(R + '/daemon_state.json')
    if text is not None:
        try:
            state = json.loads(text)
        except ValueError:
            pass
    d['state_readable'] = state is not None
    d['state_mtime'] = mtime(R + '/daemon_state.json')
    state = state or {}
    d['prepared'] = bool(state.get('prepared'))
    d['blocked'] = (state.get('blocked') or {}).get('where')
    for rid, info in (state.get('runs') or {}).items():
        runs[rid] = info.get('state')
    d['finished'] = sorted(r for r, s in runs.items() if s == 'finished')
    d['timing'] = {r: timing(OUT, r) for r in runs}
    for rid in launched:
        runs.setdefault(rid, 'in_log_only')
    d['runs'] = runs

    out = names(OUT)
    suffix = '.INTERRUPTED_UNUSED.txt'
    d['interrupted'] = sorted({n[:-len(suffix)] for n in out if n.endswith(suffix)} | set(stopped)
                              | {r for r, s in runs.items() if s == 'interrupted_unused'})
    d['alerts'] = [n for n in out if n.startswith('ALERT_') and n.endswith('.txt')]
    d['first1000'] = [n[:-len('.first1000.json')] for n in out if n.endswith('.first1000.json')]
    status = read(OUT + '/STATUS_CL471.md')
    d['status_lines'] = len([x for x in status.splitlines() if '| formal-s' in x]) if status else 0

    d['nonfinite'] = len([x for x in status.splitlines() if 'loss finite: False' in x]) if status else 0

    marks = names(MK)
    d['ok'] = [n[:-3] for n in marks if n.endswith('.ok')]
    d['failed'] = [n for n in marks if n.endswith('.FAILED')]
    d['running'] = [n for n in marks if n.endswith('.running') and n != 'HOLD_CL522.running']
    d['hold'] = 'HOLD_CL522.running' in marks
    d['verified'] = [n[:-9] for n in names(XM) if n.endswith('.verified')]
    d['sums'] = os.path.exists(SUMS)

    d['home_avail'], d['tmp3_avail'], d['root_avail'] = avail('/home'), avail('/tmp3'), avail('/')
    d['identity'] = {'task_dir': ident(T), 'new_root': ident(R)}
    print('PROBE ' + json.dumps(d, sort_keys=True, separators=(',', ':')), flush=True)


main()
