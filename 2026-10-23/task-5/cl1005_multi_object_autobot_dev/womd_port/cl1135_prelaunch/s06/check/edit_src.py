"""Version 3 -> version 4 (ruling CL1174, R-1 to R-3).  Each replacement must be found exactly once."""
OLD, NEW = '/womd/cl1135/s05', '/womd/cl1135/s06'


def edit(n, pairs, paths):
    t = open('src/' + n, encoding='utf-8', newline='').read().replace('\r\n', '\n')
    for a, b in pairs:
        assert t.count(a) == 1, (n, a, t.count(a))
        t = t.replace(a, b)
    assert t.count(OLD) == paths, (n, t.count(OLD))
    open('src/' + n, 'w', encoding='utf-8', newline='\n').write(t.replace(OLD, NEW))


edit('caller.sh.in', [], 1)
edit('wmo_start_common.sh.in', [
    ('''dispatch CL1164, P-5 to P-7).
''', '''dispatch CL1164, P-5 to P-7; ruling CL1174, R-1).
'''),
    ('''  echo "gates passed $(date -Iseconds) gpu0_free_mib=$f gate=$MIN_FREE_MIB evo_bytes=$e ram_kb=$r"
''', '''  # the last look before the start.  The report "not started" makes this mark first and looks for processes after it; this shell has the start line
  # in its command line: either the mark is seen here, or this call is seen there
  { [ -e "$LAUNCH/CLOSED_$LINE_SHA" ] || [ -L "$LAUNCH/CLOSED_$LINE_SHA" ]; } && wmo_no "this start line is closed: a report \\"not started\\" was asked for it"
  echo "gates passed $(date -Iseconds) gpu0_free_mib=$f gate=$MIN_FREE_MIB evo_bytes=$e ram_kb=$r"
''')], 1)
edit('wmo_evidence.py', [
    ('''dispatch CL1164, P-4 and P-7).
''', '''dispatch CL1164, P-4 and P-7; ruling CL1174, R-1 to R-3).
'''),
    ('''later reading into the new folder EV/again_TIME; the first evidence is only read
''', '''later reading into the new folder EV/again_TIME; RUN_DIR must be the one of EV's own call; the first evidence is only read
'''),
    ('''is it shown that no label process was started?
''', '''is it shown that no label process was started?  closes the start line for good
'''),
    ('''def again(ev, run_dir):
    r = obj(os.path.join(ev, 'RUN.json'))
    words = [ev]
    if isinstance(r, dict):
        words += [r[k] for k in ('run_root', 'shared_log_start_line_sha256') if r.get(k)]
    busy = alive(*words)
''', '''def again(ev, run_dir):
    r = obj(os.path.join(ev, 'RUN.json'))                    # whose folder this is, before anything of RUN_DIR is read
    if (not isinstance(r, dict) or not all(isinstance(r.get(k), str) and r[k] for k in RUN_KEYS) or r.get('run_dir') != run_dir
            or r['run_root'] != os.path.join(run_dir, 'root') or os.path.dirname(ev) != run_dir + '_launch'):
        print('NOT READ: the run folder given is not shown to be the one of this call')
        return 3
    busy = alive(ev, r['run_root'], r['shared_log_start_line_sha256'])
'''),
    ('''def notstarted(run_dir, mode, line_sha, out):
    root, launch = os.path.join(run_dir, 'root'), run_dir + '_launch'
    busy = alive(root, line_sha)                             # before the folders are read: nothing of this start can still arrive
    above = names(os.path.dirname(run_dir))
    log = rows(os.path.join(run_dir, LOG_NAME))
    L = names(launch) if os.path.lexists(launch) else []
    calls = [n for n in L or [] if n != 'REFUSALS.txt']
    inside = [names(os.path.join(launch, n)) for n in calls]
''', '''def close_line(launch, line_sha):
    """The mark that this start line is closed, on disk.  Made here or there already; the launcher looks for it right before a start."""
    try:
        try:
            os.mkdir(launch, 0o700)
        except FileExistsError:
            pass
        p = os.path.join(launch, 'CLOSED_' + line_sha)
        try:
            put(p, now() + '\\n')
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
        if n in N and text_of(os.path.join(d, n)) != '' or n in N and os.lstat(os.path.join(d, n)).st_size:
            out.append(n + ' not empty')
    if 'CLAIM' in N and 'REFUSED.txt' not in N:
        out.append('taken, and no refusal')
    return out


def notstarted(run_dir, mode, line_sha, out):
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
'''),
    ('''    items = {'the folder above''', '''    items = {'this start line is closed: no later call can start with it': closed,
             'the folder above'''),
    ('''             'no evidence folder holds a process number': L is not None and all(x is not None and 'PID' not in x for x in inside)}
''', '''             'no evidence folder holds a trace of a start': L is not None and not any(left.values())}
'''),
    (''''processes': busy, 'evidence_folders': calls,
''', ''''processes': busy, 'evidence_folders': calls, 'traces': left,
''')], 0)
edit('t_gate.sh', [], open('src/t_gate.sh', encoding='utf-8').read().count(OLD))
