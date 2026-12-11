"""CL528 package: the remote half of watcher v5.1: one read-only reading of 142 for the v3.2 layout.
Fed on stdin to `/usr/bin/python3 -I -S -`; standard library; prints one line "PROBE {json}".  Writes nothing.
Reads named paths of this task only: no recursion, and of processes only our own account's (pgrep -u thsxw)."""
import json
import os
import re
import subprocess

W, T = '/home/thsxw/wf_train', '/tmp3/thsxw_wf'
R = T + '/formal_v3_2'
PY = '/home/thsxw/cl464/venv310/bin/python'
LOG = T + '/formal_logs/formal_daemon_v3_2.log'
OUT, MK, XM = T + '/train', T + '/repack/markers', T + '/xfer/markers'
SUMS = T + '/repack/lzf/SHA256SUMS_LZF.txt'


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


def main():
    subprocess.run(['nvidia-smi', '-L'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30, check=True)
    d = {}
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
    state = state or {}
    d['prepared'] = bool(state.get('prepared'))
    d['blocked'] = (state.get('blocked') or {}).get('where')
    for rid, info in (state.get('runs') or {}).items():
        runs[rid] = info.get('state')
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
