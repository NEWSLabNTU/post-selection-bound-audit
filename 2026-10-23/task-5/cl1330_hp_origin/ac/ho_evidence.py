"""Evidence after the label process has ended, and the check of one evidence folder (supplement CL1142, P-6 and P-7; dispatch CL1164, P-4 and P-7; ruling CL1174, R-1 to R-3).
Reads names, sizes, modes, digests, stage names and the server-side access log; opens no label and no result content.
usage: /usr/bin/python3 -I -S -B ho_evidence.py post  EV RUN_DIR RC       writes EV/FILES.txt, SERVER_LOG_LINES.txt, POST_EXIT.json
       /usr/bin/python3 -I -S -B ho_evidence.py check EV                  prints every item; exit 0 only if all hold
       /usr/bin/python3 -I -S -B ho_evidence.py again EV RUN_DIR          later reading into the new folder EV/again_TIME; RUN_DIR must be the one of EV's own call; the first evidence is only read
       /usr/bin/python3 -I -S -B ho_evidence.py notstarted RUN_DIR MODE START_LINE_SHA256 OUT      is it shown that no label process was started?  closes the start line for good
label_openings: 1 = one whole access record of this run; 0 = every item of `unused_proof` holds; anything else is unknown, and unknown counts as used."""
import datetime
import hashlib
import json
import os
import re
import stat
import sys

UNKNOWN = '未知'
LOG_NAME = 'ACCESS_LOG_HO7B_MULTI.jsonl'
RUN_KEYS = ('mode', 'run_root', 'config_sha256', 'release_sha256', 'shared_log_start_line_sha256')


from isolation import guard
namespace=globals().get('ordinary_namespace')
# Supplied independently by the trusted bootstrap, never read from argv or the launch folder.
expected=globals().get('authenticated_run')
caller_run=globals().get('caller_run')
expected_pid=globals().get('authenticated_pid')
expected_ev=globals().get('authenticated_ev')
PARENT_SHA=globals().get('verified_parent_sha')
binding_sha=globals().get('authenticated_binding')

def bound(ev,run_dir=None):
    guard(namespace,ev)
    if (not isinstance(binding_sha,str) or not re.fullmatch('[0-9a-f]{64}',binding_sha) or
            not isinstance(PARENT_SHA,str) or not re.fullmatch('[0-9a-f]{64}',PARENT_SHA) or
            not isinstance(expected,dict) or ev!=expected_ev or
            not isinstance(caller_run,str) or not re.fullmatch('[0-9a-f]{64}',caller_run) or
            caller_run!=namespace.plan.run or expected.get('release_sha256')!=namespace.plan.release or
            expected.get('parent_sha256')!=PARENT_SHA or
            expected.get('evidence_program_sha256')!=sha(__file__) or
            not all(isinstance(expected.get(k),str) and expected[k] for k in RUN_KEYS) or
            expected['run_root']!=os.path.join(expected['run_dir'],'root') or
            namespace.plan.receipt!=os.path.join(expected['run_root'],'WRITE_RECEIPT.json') or
            (run_dir is not None and run_dir!=expected['run_dir']) or
            obj(os.path.join(ev,'RUN.json'))!=expected):
        raise RuntimeError('unbound evidence')
    return expected

def same_pid(pid):
    return type(expected_pid) is int and expected_pid>0 and str(expected_pid)==pid

def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def sha(p):
    try:
        with open(p, 'rb') as f:
            return hashlib.sha256(f.read()).hexdigest()
    except FileNotFoundError:
        return None
    except OSError:
        return UNKNOWN


def put(p, text):
    with open(p, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())


def text_of(p):
    try:
        with open(p, encoding='utf-8') as f:
            return f.read()
    except (OSError, ValueError):
        return ''


def rows(p):
    """JSON lines of a file -> (rows, whole); (None, None) if absent.
    whole is False if the file cannot be read, a line is not an object or the last line has no line end."""
    try:
        with open(p, 'rb') as f:
            b = f.read()
    except FileNotFoundError:
        return None, None
    except OSError:
        return [], False
    out, whole = [], b.endswith(b'\n') or not b
    for x in b.split(b'\n'):
        if x:
            try:
                d = json.loads(x)
            except ValueError:
                d = None
            if isinstance(d, dict):
                out.append(d)
            else:
                whole = False
    return out, whole


def obj(p):
    """One JSON object of a file; None if absent, UNKNOWN if unreadable or broken."""
    try:
        with open(p, encoding='utf-8') as f:
            d = json.load(f)
    except FileNotFoundError:
        return None
    except (OSError, ValueError):
        return UNKNOWN
    return d if isinstance(d, dict) else UNKNOWN


def names(d):
    """Names in a folder that is really there and readable, else None."""
    try:
        return None if os.path.islink(d) else sorted(os.listdir(d))
    except OSError:
        return None


def command_line(r):
    return 'python -I -B site_bootstrap.py reader --mode %s --config %s --config-sha %s --root %s --release %s --release-sha %s --shared-line %s' % tuple(
        r.get(k) for k in ('mode', 'config', 'config_sha256', 'run_root', 'release', 'release_sha256', 'shared_log_start_line_sha256'))


def files(run_dir):
    guard(namespace,run_dir)
    L, failed = [], []
    for d, ds, fs in os.walk(run_dir, onerror=lambda e: failed.append(str(e.filename))):
        for n in ds + fs:
            s = os.lstat(os.path.join(d, n))
            L.append('%s %s %d %s' % ('d' if stat.S_ISDIR(s.st_mode) else 'f', oct(stat.S_IMODE(s.st_mode))[2:], s.st_size, os.path.relpath(os.path.join(d, n), run_dir)))
    if not os.path.isdir(run_dir):
        return 'run folder absent\n', failed
    return ''.join(x + '\n' for x in sorted(L, key=lambda x: x.split(' ', 3)[3]) + ['NOT READABLE ' + x for x in failed]), failed


def post(ev, run_dir, rc, out_dir=None):
    guard(namespace,ev,run_dir,out_dir or ev)
    r = bound(ev,run_dir)
    """rc: the process' own exit status, or None if it was not recorded."""
    out_dir = out_dir or ev
    rc = None if rc is None else int(rc)
    root, log = os.path.join(run_dir, 'root'), os.path.join(run_dir, LOG_NAME)
    run = os.path.join(root, 'run')
    listing, failed = files(run_dir)
    put(os.path.join(out_dir, 'FILES.txt'), listing)
    lines, whole = rows(log)
    if lines is None:
        put(os.path.join(out_dir, 'SERVER_LOG_LINES.txt'), 'server-side access log absent\n')
    else:
        with open(log, 'rb') as f, open(os.path.join(out_dir, 'SERVER_LOG_LINES.txt'), 'xb') as g:
            g.write(f.read())
    trouble = []
    # which run this is: the launcher's own record, against the folder given here and the process that was shown
    ident = isinstance(r, dict) and all(isinstance(r.get(k), str) and r[k] for k in RUN_KEYS)
    here = ident and r.get('run_dir') == run_dir and r['run_root'] == root
    pid = text_of(os.path.join(ev, 'PID')).strip()
    shown = re.search(r'^pid=(\d+) ppid=\d+ comm=\S+ exe=\S+ cmd=(.*)$', text_of(os.path.join(ev, 'PROCESS.txt')), re.M)
    shown = bool(ident and same_pid(pid) and shown and shown.group(1) == pid and shown.group(2) == command_line(r))
    if not ident:
        trouble.append('record of this call absent or broken')
    elif not here:
        trouble.append('the run folder read is not the one of this call')
    # what the run left
    N = None if os.path.islink(run_dir) or os.path.islink(root) else names(run)
    acc = [n for n in N or [] if n.startswith('ACCESS_')]
    a_rows, a_whole = rows(os.path.join(run, acc[0])) if acc else (None, None)
    record = len(acc) == 1 and bool(a_whole) and len(a_rows) == 1 and a_rows[0].get('attempt') == 1
    E, e_whole = rows(os.path.join(run, 'EVENTS.jsonl'))
    stages = [x.get('stage') for x in E or [] if x.get('event') == 'stage']
    final = [n for n in ('DONE.json', 'STOP.json') if n in (N or [])]
    fin = obj(os.path.join(run, final[0])) if len(final) == 1 else None
    said = fin.get('label_openings') if isinstance(fin, dict) else None
    reserved = [x for x in lines or [] if x.get('event') == 'reserved_before_open']
    closed = [x for x in lines or [] if x.get('event') == 'closed']
    mine = bool(ident) and all(x.get(k) == r[k] for x in reserved for k in RUN_KEYS) and all(str(x.get('pid')) == pid for x in reserved) and all(x.get('run_root') == r['run_root'] for x in closed)
    if (not isinstance(fin,dict) or fin.get('binding_sha256')!=binding_sha or
            any(d.get('binding_sha256')!=binding_sha for d in (lines or [])+(a_rows or []))):
        trouble.append('mismatched authenticated binding')
    if said == 'unknown':
        trouble.append('evaluation registration uncertain')
    if N is None:
        trouble.append('run folder absent or not readable')
    if failed:
        trouble.append('a part of the run folder is not readable')
    if len(acc) > 1:
        trouble.append('more than one access record')
    if acc and not record:
        trouble.append('access record incomplete')
    if not isinstance(fin, dict):
        trouble.append('no single whole final record')
    elif fin.get('exit_code') != rc or (said == 1) != bool(acc):
        trouble.append('final record, exit status and access record do not agree')
    if lines is not None and not whole:
        trouble.append('server-side log incomplete')
    if lines and not mine:
        trouble.append('server-side log names another run')
    if E is None or not e_whole:
        trouble.append('event log absent or incomplete')
    if ('labels_opening' in stages) != bool(acc):
        trouble.append('event log and access record do not agree')
    if rc is None:
        trouble.append('exit status not recorded')
    stop_ok = final == ['STOP.json'] and isinstance(fin, dict) and type(said) is int and said == 0 and fin.get('exit_code') == 3 and fin.get('outcome') == 'stopped' and bool(stages) and fin.get('stage') == stages[-1]
    nothing_reserved = not lines and whole is not False and 'start_line_written' not in stages
    reserved_and_closed = (bool(lines) and bool(whole) and mine and [x.get('event') for x in lines] == ['reserved_before_open', 'closed']
                           and type(closed[0].get('label_openings')) is int and closed[0]['label_openings'] == 0 and closed[0].get('exit_code') == 3)
    proof = {                                                # all must hold; each is something seen, not something missed
        'run folder of this call, read whole': bool(here) and N is not None and not failed,
        'the process shown has the command line of this call': shown,
        'no access record in the run folder': N is not None and not acc,
        'event log whole, from its first stage, without the opening stage': bool(E) and bool(e_whole) and stages[:1] == ['environment'] and 'labels_opening' not in stages,
        'one whole stop record: 0 openings, status 3, at the last stage logged': stop_ok,
        'exit status 3': rc == 3,
        'server-side log: nothing, or the reservation of this run and its end with 0 openings': nothing_reserved or reserved_and_closed,
        'nothing disagrees': not trouble}
    openings = 1 if record and here else 0 if all(v is True for v in proof.values()) else UNKNOWN
    seen = E is not None and bool(e_whole)
    out = {
        'run': dict({k: r.get(k) if isinstance(r, dict) else None for k in RUN_KEYS}, pid=pid or None, binding_sha256=binding_sha, caller_run=caller_run, parent_sha256=PARENT_SHA, evidence_program_sha256=expected['evidence_program_sha256']),
        '1_access_record': {'exists': bool(acc) if N is not None else UNKNOWN, 'names': acc, 'complete': record, 'sha256': sha(os.path.join(run, acc[0])) if acc else None},
        '2_event_log': {'exists': E is not None, 'whole': e_whole, 'scan_started': 'labels_opening' in stages if seen else UNKNOWN, 'scan_finished': 'labels_closed' in stages if seen else UNKNOWN,
                        'last_stage': stages[-1] if stages else None, 'last_time': E[-1].get('time') if E else None},
        '3_server_log': {'exists': lines is not None, 'whole': whole, 'events': [x.get('event') for x in lines or []], 'sha256': sha(log)},
        '4_exit': {'returncode': rc if rc is not None and rc < 128 else None, 'signal': rc - 128 if rc is not None and rc > 128 else None, 'raw': rc},
        'final_record': {'name': final[0] if len(final) == 1 else None, 'sha256': sha(os.path.join(run, final[0])) if len(final) == 1 else None,
                         'outcome': fin.get('outcome') if isinstance(fin, dict) else None, 'stage': fin.get('stage') if isinstance(fin, dict) else None},
        'results_main_sha256': sha(os.path.join(root, 'RESULTS_MAIN.json')), 'results_descriptive_sha256': sha(os.path.join(root, 'RESULTS_DESCRIPTIVE.json')),
        'label_openings': openings, 'unused_proof': proof, 'disagreements': trouble, 'written': now()}
    put(os.path.join(out_dir, 'POST_EXIT.json'), json.dumps(out, indent=1, ensure_ascii=False) + '\n')
    return 0


def alive(*words):
    """Other processes whose command line holds one of the words, this program and its ancestors left out."""
    skip, p = set(), os.getpid()
    while p > 1 and p not in skip:
        skip.add(p)
        p = int(re.search(r'^PPid:\s+(\d+)$', text_of('/proc/%d/status' % p), re.M).group(1))
    out = []
    for n in os.listdir('/proc'):
        if n.isdigit() and int(n) not in skip:
            try:
                with open('/proc/%s/comm' % n) as f:
                    if f.read().startswith('tmux: server'):      # keeps the words of the call that first opened it, runs nothing of it
                        continue
                with open('/proc/%s/cmdline' % n, 'rb') as f:
                    c = f.read().decode('utf-8', 'replace')
            except (FileNotFoundError, ProcessLookupError):
                continue
            if any(w in c for w in words):
                out.append(int(n))
    return out


def again(ev, run_dir):
    guard(namespace,ev,run_dir)
    r = bound(ev,run_dir)                    # whose folder this is, before anything of RUN_DIR is read
    if (not isinstance(r, dict) or not all(isinstance(r.get(k), str) and r[k] for k in RUN_KEYS) or r.get('run_dir') != run_dir
            or r['run_root'] != os.path.join(run_dir, 'root') or os.path.dirname(ev) != run_dir + '_launch'):
        print('NOT READ: the run folder given is not shown to be the one of this call')
        return 3
    busy = alive(ev, r['run_root'], r['shared_log_start_line_sha256'])
    if busy:
        print('NOT READ: processes of this start are still there:', busy)
        return 3
    d = os.path.join(ev, 'again_' + datetime.datetime.now().strftime('%Y%m%dT%H%M%S'))
    os.mkdir(d, 0o700)
    m = re.search(r'^rc=(\d+) signal=\S+ ended=\S+$', text_of(os.path.join(ev, 'EXIT')), re.M)
    try:
        post(ev, run_dir, m.group(1) if m else None, d)
    except Exception as e:  # noqa: BLE001
        put(os.path.join(d, 'SUPPLEMENT_INCOMPLETE'), '%s %s\n' % (now(), type(e).__name__))
        print('SUPPLEMENT NOT COMPLETE', d)
        return 5
    put(os.path.join(d, 'SUPPLEMENT_COMPLETE'), now() + '\n')                # about this folder only; the first evidence keeps its own mark
    print('SUPPLEMENT COMPLETE', d)
    return 0


def close_line(launch, line_sha):
    guard(namespace,launch)
    """The mark that this start line is closed, on disk.  Made here or there already; the launcher looks for it right before a start."""
    try:
        try:
            os.mkdir(launch, 0o700)
        except FileExistsError:
            pass
        p = os.path.join(launch, 'CLOSED_' + line_sha)
        try:
            put(p, now() + '\n')
        except FileExistsError:
            pass
        for d in (launch, os.path.dirname(launch)):
            fd = os.open(d, os.O_RDONLY)
            os.fsync(fd)
            os.close(fd)
        return stat.S_ISREG(os.lstat(p).st_mode)
    except OSError:
        return False


# what a call leaves in its folder if it ends before the start: the start itself makes stdout.log before the label process exists
BEFORE_START = ('CALL.txt', 'RUN.json', 'TOKEN_SHA256', 'CLAIM', 'console.log', 'stderr.log', 'DURING.txt', 'BEFORE.txt', 'GATE.txt', 'REFUSED.txt')


def traces(d):
    """What in an evidence folder a start may have left; a folder taken by the session must also say that it refused."""
    N = names(d)
    if N is None:
        return ['folder not readable']
    out = [n for n in N if n not in BEFORE_START]
    for n in ('stderr.log', 'DURING.txt'):                   # made empty by the session; only the label process and the watch over it write there
        if n in N and os.lstat(os.path.join(d, n)).st_size:
            out.append(n + ' not empty')
    if 'CLAIM' in N and 'REFUSED.txt' not in N:
        out.append('taken, and no refusal')
    return out


def notstarted(run_dir, mode, line_sha, out):
    guard(namespace,run_dir,out)
    if not re.fullmatch('[0-9a-f]{64}', line_sha) or not os.path.isabs(run_dir) or os.path.normpath(run_dir) != run_dir or os.path.lexists(out):
        print('NOTHING DONE: start line digest, run folder not in its plain form, or the report is there already')
        return 3
    root, launch = os.path.join(run_dir, 'root'), run_dir + '_launch'
    closed = close_line(launch, line_sha)                    # first the door, then the look: from here on no call can pass the launcher's last look
    busy = alive(root, line_sha)                             # before the folders are read: nothing of this start can still arrive
    above = names(os.path.dirname(run_dir))
    log = rows(os.path.join(run_dir, LOG_NAME))
    L = names(launch) if os.path.lexists(launch) else []
    calls = [n for n in L or [] if n != 'REFUSALS.txt' and not re.fullmatch('CLOSED_[0-9a-f]{64}', n)]
    left = {n: traces(os.path.join(launch, n)) for n in calls}
    items = {'this start line is closed: no later call can start with it': closed,
             'the folder above the run folder is there': above is not None and os.path.isabs(run_dir),
             'no process names this start line or this run root': not busy,
             'the run root does not exist': not os.path.lexists(root),
             'the server-side access log is absent or empty': log in ((None, None), ([], True)) and not os.path.islink(run_dir),
             'no evidence folder holds a trace of a start': L is not None and not any(left.values())}
    ok = all(items.values())
    put(out, json.dumps({'report': 'not_started', 'run': {'mode': mode, 'run_root': root, 'shared_log_start_line_sha256': line_sha}, 'items': items, 'processes': busy, 'evidence_folders': calls, 'traces': left,
                         'label_openings': 0 if ok else UNKNOWN, 'written': now()}, indent=1, ensure_ascii=False) + '\n')
    for k, v in items.items():
        print('OK      ' if v else 'NOT SO  ', k)
    print('NOT STARTED IS', 'SHOWN' if ok else 'NOT SHOWN', sha(out), out)
    return 0 if ok else 5


CARD = re.compile(r'^gpu0 free_mib=\d+ used_mib=\d+$', re.M)


def check(ev):
    guard(namespace,ev)
    def rd(n):
        return text_of(os.path.join(ev, n))
    t = lambda s: datetime.datetime.fromisoformat(s)  # noqa: E731
    res = []
    r = bound(ev)
    ident = isinstance(r, dict) and all(r.get(k) for k in RUN_KEYS)
    res.append(('RUN.json: which run this is', ident))
    res.append(('CALL.txt, GATE.txt', rd('CALL.txt').startswith('caller ') and rd('GATE.txt').startswith('gates passed ')))
    for n in ('BEFORE.txt', 'AFTER.txt'):
        x = rd(n)
        procs = 'processes: none, reading ok' in x or bool(re.search(r'^pid=\d+ user=\S+ used_mib=\d+$', x, re.M))
        res.append((n + ': one good card reading, processes, two disks, RAM', len(CARD.findall(x)) == 1 and procs and len(re.findall(r'^disk /\S+ \d+$', x, re.M)) == 2 and len(re.findall(r'^ram_available_kb \d+$', x, re.M)) == 1))
    ex = re.search(r'^rc=(\d+) signal=(\S+) ended=(\S+)$', rd('EXIT'), re.M)
    res.append(('EXIT: the process\' own status', bool(ex)))
    aft = re.search(r'^sample (\S+)$', rd('AFTER.txt'), re.M)
    res.append(('AFTER.txt: taken after the exit', bool(ex and aft) and t(aft.group(1)) >= t(ex.group(3))))
    d = rd('DURING.txt')
    smp = re.findall(r'^sample (\S+)$', d, re.M)
    res.append(('DURING.txt: samples, each with the time of the last event or its absence', len(smp) >= 1 and len(re.findall(r'^last_event .+$', d, re.M)) == len(smp)))
    pid, p = rd('PID').strip(), rd('PROCESS.txt')
    q = re.search(r'^pid=(\d+) ppid=\d+ comm=(\S+) exe=\S+ cmd=(.*)$', p, re.M)
    res.append(('PID: the label process of this call, not a shell', bool(q and ident and same_pid(pid)) and q.group(1) == pid and q.group(2).startswith('python') and q.group(3) == command_line(r)))
    srv = [json.loads(x) for x in rd('SERVER_LOG_LINES.txt').splitlines() if x.startswith('{') and x.endswith('}')]
    res.append(('PID: equals the pid in the server-side start line, if there is one', all(str(x.get('pid')) == pid for x in srv if x.get('event') == 'reserved_before_open')))
    res.append(('FILES.txt', bool(rd('FILES.txt'))))
    res.append(('SERVER_LOG_LINES.txt', bool(rd('SERVER_LOG_LINES.txt'))))
    j = obj(os.path.join(ev, 'POST_EXIT.json'))
    good = isinstance(j, dict) and all(k in j for k in ('run', '1_access_record', '2_event_log', '3_server_log', '4_exit', 'label_openings', 'disagreements'))
    res.append(('POST_EXIT.json: the four items, this run, status equal to EXIT', bool(good and ident and ex) and all(j['run'].get(k) == r[k] for k in RUN_KEYS) and j['4_exit']['raw'] == int(ex.group(1))
                and j['run'].get('pid')==pid and j['run'].get('caller_run')==caller_run
                and j['run'].get('binding_sha256')==binding_sha
                and j['run'].get('parent_sha256')==PARENT_SHA
                and j['run'].get('evidence_program_sha256')==expected['evidence_program_sha256']))
    if good:
        print('label openings reported:', j['label_openings'])
        print('disagreements reported:', j['disagreements'])
    for k, v in res:
        print('OK      ' if v else 'MISSING ', k)
    print('failed samples recorded:', sum(rd(n).count('SAMPLE FAILED') for n in ('BEFORE.txt', 'DURING.txt', 'AFTER.txt')))
    print('EVIDENCE', 'COMPLETE' if all(v for _, v in res) else 'NOT COMPLETE')
    return 0 if all(v for _, v in res) else 5


if __name__ == '__main__':
    os.umask(0o077)
    sys.exit({'post': post, 'check': check, 'again': again, 'notstarted': notstarted}[sys.argv[1]](*sys.argv[2:]))
