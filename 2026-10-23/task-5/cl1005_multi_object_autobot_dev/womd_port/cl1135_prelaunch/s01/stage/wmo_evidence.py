"""Evidence after the label process has ended, and the check of one evidence folder (supplement CL1142, P-6 and P-7).
Reads names, sizes, modes, digests, stage names and the server-side access log; opens no label and no result content.
usage: /usr/bin/python3 -I -S -B wmo_evidence.py post  EV RUN_DIR RC       writes EV/FILES.txt, SERVER_LOG_LINES.txt, POST_EXIT.json
       /usr/bin/python3 -I -S -B wmo_evidence.py check EV                  prints every item; exit 0 only if all hold"""
import datetime
import glob
import hashlib
import json
import os
import re
import stat
import sys

UNKNOWN = '未知'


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


def rows(p):
    """JSON lines of a file -> (rows, whole).  whole is False if a line does not parse or the last line has no line end."""
    try:
        with open(p, 'rb') as f:
            b = f.read()
    except FileNotFoundError:
        return None, None
    out, whole = [], b.endswith(b'\n') or not b
    for x in b.split(b'\n'):
        if x:
            try:
                out.append(json.loads(x))
            except ValueError:
                whole = False
    return out, whole


def post(ev, run_dir, rc):
    rc = int(rc)
    root, log = os.path.join(run_dir, 'root'), os.path.join(run_dir, 'ACCESS_LOG_WOMD_MULTI.jsonl')
    L = []
    for d, ds, fs in os.walk(run_dir):
        for n in ds + fs:
            s = os.lstat(os.path.join(d, n))
            L.append('%s %s %d %s' % ('d' if stat.S_ISDIR(s.st_mode) else 'f', oct(stat.S_IMODE(s.st_mode))[2:], s.st_size, os.path.relpath(os.path.join(d, n), run_dir)))
    put(os.path.join(ev, 'FILES.txt'), '\n'.join(sorted(L, key=lambda x: x.split(' ', 3)[3])) + '\n' if os.path.isdir(run_dir) else 'run folder absent\n')
    lines, whole = rows(log)
    if lines is None:
        put(os.path.join(ev, 'SERVER_LOG_LINES.txt'), 'server-side access log absent\n')
    else:
        with open(log, 'rb') as f, open(os.path.join(ev, 'SERVER_LOG_LINES.txt'), 'xb') as g:
            g.write(f.read())
    acc = sorted(glob.glob(os.path.join(root, 'run', 'ACCESS_*')))
    a_rows, a_whole = rows(acc[0]) if acc else (None, None)
    E, e_whole = rows(os.path.join(root, 'run', 'EVENTS.jsonl'))
    stages = [x.get('stage') for x in E or [] if x.get('event') == 'stage']
    final = [n for n in ('DONE.json', 'STOP.json') if os.path.isfile(os.path.join(root, 'run', n))]
    fin = None
    if len(final) == 1:
        try:
            with open(os.path.join(root, 'run', final[0]), encoding='utf-8') as f:
                fin = json.load(f)
        except ValueError:
            fin = UNKNOWN
    said = fin.get('label_openings') if isinstance(fin, dict) else None
    trouble = []
    if len(acc) > 1:
        trouble.append('more than one access record')
    if acc and not (a_whole and len(a_rows) == 1):
        trouble.append('access record incomplete')
    if len(final) > 1 or fin == UNKNOWN:
        trouble.append('final record')
    if isinstance(fin, dict) and (fin.get('exit_code') != rc or (said == 1) != bool(acc)):
        trouble.append('final record, exit status and access record do not agree')
    if lines is not None and not whole:
        trouble.append('server-side log incomplete')
    if ('labels_opening' in stages) != bool(acc):
        trouble.append('event log and access record do not agree')
    # the record file is created by the first act of the scan: once it exists the access is used
    openings = 1 if acc else (UNKNOWN if 'labels_opening' in stages or said == 1 else 0)
    out = {
        '1_access_record': {'exists': bool(acc), 'names': [os.path.basename(x) for x in acc], 'complete': bool(acc) and bool(a_whole) and len(a_rows) == 1, 'sha256': sha(acc[0]) if acc else None},
        '2_event_log': {'exists': E is not None, 'whole': e_whole, 'scan_started': 'labels_opening' in stages, 'scan_finished': 'labels_closed' in stages, 'last_stage': stages[-1] if stages else None, 'last_time': E[-1].get('time') if E else None},
        '3_server_log': {'exists': lines is not None, 'whole': whole, 'events': [x.get('event') for x in lines or []], 'sha256': sha(log)},
        '4_exit': {'returncode': rc if rc < 128 else None, 'signal': rc - 128 if rc > 128 else None, 'raw': rc},
        'final_record': {'name': final[0] if len(final) == 1 else None, 'sha256': sha(os.path.join(root, 'run', final[0])) if len(final) == 1 else None, 'outcome': fin.get('outcome') if isinstance(fin, dict) else None, 'stage': fin.get('stage') if isinstance(fin, dict) else None},
        'results_main_sha256': sha(os.path.join(root, 'RESULTS_MAIN.json')), 'results_descriptive_sha256': sha(os.path.join(root, 'RESULTS_DESCRIPTIVE.json')),
        'label_openings': openings, 'disagreements': trouble, 'written': datetime.datetime.now().astimezone().isoformat(timespec='seconds')}
    put(os.path.join(ev, 'POST_EXIT.json'), json.dumps(out, indent=1, ensure_ascii=False) + '\n')


CARD = re.compile(r'^gpu0 free_mib=\d+ used_mib=\d+$', re.M)


def check(ev):
    def rd(n):
        try:
            with open(os.path.join(ev, n), encoding='utf-8') as f:
                return f.read()
        except OSError:
            return ''
    t = lambda s: datetime.datetime.fromisoformat(s)  # noqa: E731
    res = []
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
    q = re.search(r'^pid=(\d+) ppid=\d+ exe=(\S+) cmd=(.*)$', p, re.M)
    res.append(('PID: the label process, not a shell', bool(q) and q.group(1) == pid and os.path.basename(q.group(2)).startswith('python') and q.group(3).startswith('python -B wmo_label.py --mode ')))
    srv = [json.loads(x) for x in rd('SERVER_LOG_LINES.txt').splitlines() if x.startswith('{')]
    said = [x['pid'] for x in srv if x.get('event') == 'reserved_before_open']
    res.append(('PID: equals the pid in the server-side start line, if there is one', all(str(x) == pid for x in said)))
    res.append(('FILES.txt', bool(rd('FILES.txt'))))
    res.append(('SERVER_LOG_LINES.txt', bool(rd('SERVER_LOG_LINES.txt'))))
    try:
        j = json.loads(rd('POST_EXIT.json'))
        res.append(('POST_EXIT.json: the four items, status equal to EXIT', [k[:2] for k in j][:4] == ['1_', '2_', '3_', '4_'] and bool(ex) and j['4_exit']['raw'] == int(ex.group(1))))
        print('disagreements reported:', j['disagreements'])
    except ValueError:
        res.append(('POST_EXIT.json', False))
    for k, v in res:
        print('OK      ' if v else 'MISSING ', k)
    print('failed samples recorded:', sum(rd(n).count('SAMPLE FAILED') for n in ('BEFORE.txt', 'DURING.txt', 'AFTER.txt')))
    print('EVIDENCE', 'COMPLETE' if all(v for _, v in res) else 'NOT COMPLETE')
    return 0 if all(v for _, v in res) else 5


if __name__ == '__main__':
    sys.exit(post(*sys.argv[2:]) if sys.argv[1] == 'post' else check(sys.argv[2]))
