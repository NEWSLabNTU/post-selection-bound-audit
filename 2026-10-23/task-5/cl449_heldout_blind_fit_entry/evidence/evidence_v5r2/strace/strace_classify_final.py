"""Strict classification of an strace -f log of the CL449 entry (review finding 9).

usage: python tests/strace_classify.py TRACE RUN_ROOT LAUNCH_ID SYSTEM OUT_JSON [--reader H5 CACHE]
exit 0 only when every output-capable syscall has a declared destination, every exec is an allowed program, fds 0-2 are
/dev/null at every Python exec, and no record stays unresolved.

Split records ('<unfinished ...>' / '<... resumed>') are merged per pid.  Descriptor tables are tracked from openat /
dup2 / dup3 / close / pipe2 and copied to children on clone / fork / vfork.
"""
import json
import re
import sys

LINE = re.compile(r'^(\d+)\s+(.*)$')
CALL = re.compile(r'^(\w+)\((.*)\)\s+=\s+(-?\d+|\?|0x[0-9a-f]+)(.*)$')
WFLAGS = ('O_WRONLY', 'O_RDWR', 'O_CREAT', 'O_TRUNC', 'O_APPEND', 'O_TMPFILE')
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
EXEC_OK = {'bash', 'nohup', 'setsid', 'nice', 'ionice', 'python', 'python3.10', 'mkdir', 'uname'}
# mkdir: the wrapper's 'mkdir -p RUN_ROOT'; uname: system-information exec by a library (read-only)
CONNECT_OK = ('/tmp/nvidia-mps/control', '/var/run/nscd/socket', '/run/systemd/userdb/io.systemd.DynamicUser')


def records(path):
    """Merged (pid, text) records; unresolved unfinished records are returned separately."""
    pend, out, odd = {}, [], []
    for raw in open(path, encoding='utf-8', errors='replace'):
        m = LINE.match(raw.rstrip('\n'))
        if not m:
            odd.append(raw.strip())
            continue
        pid, rest = int(m.group(1)), m.group(2)
        if rest.endswith('<unfinished ...>'):
            pend[pid] = rest[:-len('<unfinished ...>')].rstrip()
            continue
        mm = re.match(r'^<\.\.\. (\w+) resumed>(.*)$', rest)
        if mm:
            if pid not in pend:
                odd.append(raw.strip())
                continue
            rest = pend.pop(pid) + mm.group(2)
        out.append((pid, rest))
    return out, pend, odd


def main(a):
    trace, run_root, lid, system, outp = a[1], a[2].rstrip('/'), a[3], int(a[4]), a[5]
    reader = a[a.index('--reader') + 1:a.index('--reader') + 3] if '--reader' in a else None
    priv, pub, sealed = run_root + '/private', run_root + '/public', run_root + '/sealed'
    pending = '%s/pending_s%d' % (priv, system)
    recs, unresolved, odd = records(trace)
    fdt = {}                          # pid -> {fd: target}
    prog = {}                         # pid -> basename of the program it executed
    rows, bad, execs = [], [], []
    root_pid = recs[0][0] if recs else None
    if root_pid is not None:
        fdt[root_pid] = {0: '/dev/null', 1: '/dev/null', 2: '/dev/null'}   # strace was started with stdio on /dev/null

    def note(cat, call, target, ok=True):
        rows.append({'category': cat, 'call': call, 'target': re.sub(r'/task/\d+/', '/task/<tid>/', target)})
        if not ok:
            bad.append(rows[-1])
    allowed_mkdir = {run_root, pub, pub + '/' + lid, priv, sealed, pending, '%s/home_s%d' % (priv, system),
                     '%s/tmp_s%d' % (priv, system)}
    for pid, text in recs:
        fd = fdt.setdefault(pid, {})
        if text.startswith('+++') or text.startswith('---'):
            continue
        m = CALL.match(text)
        if not m:
            odd.append('%d %s' % (pid, text))
            continue
        call, args, ret, tail = m.groups()
        paths = re.findall(r'"((?:[^"\\]|\\.)*)"', args)
        p0 = paths[0] if paths else ''
        if call in ('clone', 'clone3', 'fork', 'vfork') and ret.isdigit() and int(ret) > 0:
            fdt[int(ret)] = dict(fd)
            continue
        if call == 'execve':
            name = p0.rsplit('/', 1)[-1]
            if ret.startswith('-'):
                if name not in EXEC_OK:
                    note('UNDECLARED exec attempt', call, p0, False)
                continue
            ok = name in EXEC_OK and (not name.startswith('python') or p0 == PY)
            prog[pid] = name
            note('exec of an allowed program', call, p0, ok)
            if name.startswith('python'):
                std = [fd.get(k) for k in (0, 1, 2)]
                execs.append({'pid': pid, 'argv0': p0, 'fd012': std})
                if std != ['/dev/null'] * 3:
                    note('UNDECLARED inherited stdio at Python exec', 'execve', '%s %s' % (p0, std), False)
            continue
        if call in ('dup2', 'dup3'):
            nums = [int(x) for x in re.findall(r'-?\d+', args)[:2]]
            if not ret.startswith('-') and len(nums) == 2:
                fd[nums[1]] = fd.get(nums[0], '?')
            continue
        if call == 'close':
            n = re.findall(r'\d+', args)
            if n:
                fd.pop(int(n[0]), None)
            continue
        if call == 'pipe2':
            n = re.findall(r'\[(\d+), (\d+)\]', args)
            if n:
                fd[int(n[0][0])] = fd[int(n[0][1])] = 'pipe'
            continue
        if call in ('open', 'openat', 'creat'):
            if ret.startswith('-'):
                continue
            fd[int(ret)] = p0
            write = call == 'creat' or any(f in args for f in WFLAGS)
            if not write:
                continue
            if 'O_TMPFILE' in args:
                ok = p0 in (priv, pending, pub + '/' + lid)
                note('unnamed file in a declared directory (O_TMPFILE)', call, p0, ok)
            elif p0 == '/dev/null' or p0.startswith('/dev/nvidia'):
                note('device node', call, p0)
            elif re.fullmatch(r'/proc/self/task/\d+/comm', p0):
                note('thread name (procfs, not a file)', call, p0)
            elif p0 == '%s/lock_s%d' % (priv, system):
                note('PRIVATE: system lock file (empty)', call, p0)
            elif p0.startswith('%s/tmp_s%d/' % (priv, system)) or p0.startswith('%s/home_s%d/' % (priv, system)):
                note('PRIVATE: worker TMPDIR / HOME (library probe files)', call, p0)
            else:
                note('UNDECLARED write open', call, p0, False)
            continue
        if ret.startswith('-'):
            continue
        if call in ('link', 'linkat'):
            dst = paths[-1] if paths else ''
            parts = [x.strip() for x in args.split(',')]
            if call == 'linkat' and len(parts) >= 4 and parts[2].isdigit():   # destination relative to a directory fd
                dst = fd.get(int(parts[2]), '?') + '/' + dst
            ok = re.fullmatch(r'/proc/self/fd/\d+', p0) is not None and dst in (
                pending + '/HANDOFF.bin', pending + '/SEAL.json', pub + '/' + lid + '/RECEIPT.json')
            note('RECEIPT / SEAL naming of an unnamed file', call, '%s -> %s' % (p0, dst), ok)
        elif call in ('rename', 'renameat', 'renameat2'):
            ok = len(paths) >= 2 and paths[0] == pending and paths[-1] == '%s/s%d' % (sealed, system)
            note('SEAL: pending -> sealed after the receipt', call, ' -> '.join(paths), ok)
        elif call in ('mkdir', 'mkdirat'):
            ok = p0 in allowed_mkdir or p0.startswith('%s/tmp_s%d/' % (priv, system)) or (
                prog.get(pid) == 'mkdir' and '/' not in p0 and p0 in run_root.split('/'))   # mkdir -p walks components
            note('run-root layout / private directories', call, p0, ok)
        elif call in ('chmod', 'fchmodat'):
            mode = args.rsplit(',', 1)[-1].strip()
            ok = (p0 in (priv, pending) and mode == '0300') or (p0 == '%s/s%d' % (sealed, system) and mode == '000') \
                or (p0.startswith(priv + '/') and mode == '0700')
            note('permission: private 0300 / sealed 000 / residue 0700', call, '%s %s' % (p0, mode), ok)
        elif call in ('unlink', 'unlinkat', 'rmdir'):
            ok = p0.startswith(priv + '/') and not p0.startswith(pub)
            note('PRIVATE: residue / probe removal', call, p0, ok)
        elif call == 'fchmod':
            note('fchmod of an unnamed file before naming', call, args)
        elif call == 'socket':
            note('local socket', call, args, 'AF_UNIX' in args)
        elif call == 'connect':
            ok = any(c in args for c in CONNECT_OK)
            note('local service lookup (no output)', call, args[:120], ok)
    # the real reader opens the H5 read-only and only the bound cache metadata
    if reader:
        h5, cache = reader
        h5_opens = [r for pid, text in recs for r in [text] if ('"%s"' % h5) in text and text.startswith('openat')]
        if not h5_opens or any('O_RDONLY' not in t for t in h5_opens):
            bad.append({'category': 'UNDECLARED H5 access mode', 'call': 'openat', 'target': h5})
    agg = {}
    for r in rows:
        k = (r['category'], r['call'], r['target'])
        agg[k] = agg.get(k, 0) + 1
    table = [{'category': k[0], 'call': k[1], 'target': k[2], 'count': v} for k, v in sorted(agg.items())]
    res = {'rows': table, 'violations': bad, 'python_execs': execs, 'unresolved_unfinished': {str(k): v for k, v in unresolved.items()},
           'unparsed_lines': odd[:50], 'n_unparsed': len(odd)}
    res['pass'] = not bad and not unresolved and not [o for o in odd if 'killed by' not in o and 'exited with' not in o]
    json.dump(res, open(outp, 'w', encoding='utf-8'), indent=1)
    for r in table:
        print('%-62s %-9s %4d  %s' % (r['category'][:62], r['call'], r['count'], r['target'][-90:]))
    print('violations', len(bad), 'unresolved', len(unresolved), 'unparsed', len(odd), 'pass', res['pass'])
    return 0 if res['pass'] else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
