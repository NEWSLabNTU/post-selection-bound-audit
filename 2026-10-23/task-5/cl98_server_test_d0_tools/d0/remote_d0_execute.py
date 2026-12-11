
# ================================================================ CL v0.98 D0 step 2: one execution (follows remote_lib_d0.py on stdin)
# Order: re-read everything the first step bound; write the new files to new paths; check the new code and config load to the planned identity; one interrupt to the bound process; wait with a limit for it to be gone and its socket gone;
# check no client is left; exclusive backup; one migration transaction; independent read-back; start the new daemon detached; read status back.
# Before the interrupt any difference stops with the service untouched.  After it, any failure stops where it is: the service stays down, for a person.  There is no other signal, no second start, no retry and no cleanup.  Old files stay.
# The only automatic repair is the approved restore, only when a committed migration reads back wrong, with the service stopped; it never restarts anything afterwards.
SIGINT_NUMBER = 2
B = PAYLOAD['binding']
DAEMON = B['daemon']
L2 = load_l2()
STEP = {'name': 'start', 'interrupt_sent': False}


def step(name):
    STEP['name'] = name
    emit('step', step=name, interrupt_sent=STEP['interrupt_sent'])


class Stop(Exception):
    pass


def write_exclusive(path, data, mode):
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    try:
        done = 0
        while done < len(data):
            done += os.write(fd, data[done:])
        os.fsync(fd)
        os.fchmod(fd, mode)
    finally:
        os.close(fd)


def open_log():
    fd = os.open(PAYLOAD['paths']['d0_dir'] + '/execute.jsonl', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)

    def write(data):
        done = 0
        while done < len(data):
            done += os.write(fd, data[done:])
    LOG['writer'] = write


def daemon_state():
    """running / gone / unknown for the bound identity.  gone only on absence or another start ticks; a zombie is not gone yet; a read failure is unknown."""
    state, row = stat_of(DAEMON['pid'])
    if state == 'unreadable':
        return 'unknown', row
    if state == 'gone' or row['start_ticks'] != DAEMON['start_ticks']:
        return 'gone', row
    return 'running', row


def check_scan(label, daemon_pid):
    """Own-account scan.  The bound daemon is the only process allowed to refer to the ledger directory.  A gap passes only as the structural own-session rule of the approval."""
    identity = {'pid': os.getpid(), 'euid': os.geteuid()}
    res = bound_rec_lists(scan_processes(ProcFS(), identity['pid'], identity['euid'], PAYLOAD['project_root'], PAYLOAD['target_roots'], PAYLOAD['daemon_argv'], PAYLOAD['watch_names'], PAYLOAD['ledger_dir']))
    res['driver_rule_references'] = [r for r in res['driver_rule_references'] if r.get('pid') != daemon_pid]
    res['ledger_daemons'] = [r for r in res['ledger_daemons'] if r.get('pid') == daemon_pid] + [r for r in res['ledger_daemons'] if r.get('pid') != daemon_pid]
    ok, gap = process_columns(res, identity['pid'], identity['euid'], PAYLOAD['account'], PAYLOAD['g2_accepted_identity'])
    others = [r for r in res['ledger_daemons'] if r.get('pid') != daemon_pid]
    allowed = res.get('ok') is True and not res.get('h5_scope_processes') and not others and (ok is True or (ok is None and gap is not None and gap['accepted']))
    emit(label, res, item='scan', allowed=allowed, driver_rule=ok, own_session_sshd_gap=gap, other_daemons=others)
    if not allowed:
        raise Stop('%s: the process scan does not allow going on' % label)


def recheck_before_stop(ctx):
    """Every item of the first step's binding, read again now.  Identity alone is not enough: code, config, open rows and status must also be what was bound."""
    step('recheck')
    import pwd
    res = item('identity_time', 'identity', lambda: {'user': pwd.getpwuid(os.getuid()).pw_name, 'hostname': socket.gethostname(), 'payload_sha256': PAYLOAD_SHA, 'pid': os.getpid(), 'python': sys.version, 'executable': sys.executable})
    if (res or {}).get('user') != PAYLOAD['account'] or res.get('hostname') != PAYLOAD['hostname']:
        raise Stop('account or host differs')
    data, _ = read_capped(BOOT_ID_FILE)
    boot = data.decode('utf-8', 'replace').strip()
    emit('recheck', item='boot_id', value=boot, bound=B['boot_id'])
    if boot != B['boot_id']:
        raise Stop('boot id differs from the first step')
    state, row = daemon_state()
    fs = ProcFS()
    argv = [a.decode('utf-8', 'replace') for a in fs.cmdline(DAEMON['pid']).split(b'\0') if a] if state == 'running' else None
    now = {'state': state, 'stat': row, 'uids': fs.uids(DAEMON['pid']) if state == 'running' else None, 'argv': argv}
    emit('recheck', item='daemon', **now)
    if state != 'running':
        raise Stop('the bound daemon identity is not running: %s' % state)
    if argv != DAEMON['argv'] or now['uids'] != DAEMON['uids']:
        raise Stop('daemon argv or uids differ from the first step')
    if fs.link(DAEMON['pid'], 'cwd') != DAEMON['cwd'] or fs.link(DAEMON['pid'], 'exe') != DAEMON['exe']:
        raise Stop('daemon cwd or exe differ from the first step')
    masks = proc_signal_masks(DAEMON['pid'])
    emit('recheck', item='signal_masks', **masks)
    if masks['interrupt_ignored'] or masks['interrupt_blocked'] or not masks['interrupt_caught']:
        raise Stop('the daemon would not act on the interrupt')
    cfg_data, meta = bounded_read(PAYLOAD['config_path'], PAYLOAD['caps']['config'])
    emit('recheck', item='config', sha256=meta['sha256'], bound=B['config_sha256'])
    if meta['sha256'] != B['config_sha256']:
        raise Stop('the running config file differs from the first step')
    ctx['code_bytes'] = {}
    for name, want in sorted(B['code_files'].items()):
        path = PAYLOAD['code_dir'] + '/' + name
        EXTRA_READ.add(path)
        data, meta = bounded_read(path, PAYLOAD['caps']['code_file'])
        emit('recheck', item='code', name=name, sha256=meta['sha256'], bound=want)
        if meta['sha256'] != want:
            raise Stop('code file %s differs from the first step' % name)
        ctx['code_bytes'][name] = data
    names, hit = bounded_names(PAYLOAD['code_dir'])
    if hit or names != sorted(B['code_files']):
        raise Stop('the code directory listing differs from the first step: %s' % names)
    result, digest, size = read_status(PAYLOAD['socket_path'])
    summary = status_summary(result)
    wrong = sorted(k for k in summary if summary[k] != B['status'].get(k))
    emit('recheck', item='status', differs=wrong, summary=summary)
    if wrong:
        raise Stop('status differs from the first step: %s' % wrong)
    if summary['active_rows']:
        raise Stop('ACTIVE reservations exist')
    for label, path in sorted(PAYLOAD['paths'].items()):
        row = path_state(path)
        emit('recheck', dict(row, item='new_path', label=label))
        if row.get('state') != ABSENT:
            raise Stop('new path is not confirmed absent: %s' % path)
    check_scan('process_scan_before', DAEMON['pid'])


def write_new_files(ctx):
    """L1 and L3 to new paths, before the service is touched, so a failure here leaves it running.  Old files are not changed."""
    step('new_files')
    paths = PAYLOAD['paths']
    os.mkdir(paths['d0_dir'], 0o755)
    open_log()
    os.mkdir(paths['code_dir'], 0o755)
    os.mkdir(paths['config_dir'], 0o755)
    patched = base64.b64decode(PAYLOAD['patched_ledger']['b64'])
    if sha(patched) != PAYLOAD['patched_ledger']['sha256']:
        raise Stop('patched ledger bytes differ from the bound SHA')
    for name, data in sorted(ctx['code_bytes'].items()):
        body = patched if name == PAYLOAD['patched_ledger']['name'] else data
        path = paths['code_dir'] + '/' + name
        write_exclusive(path, body, 0o444)
        EXTRA_READ.add(path)
        back, meta = bounded_read(path, PAYLOAD['caps']['code_file'])
        emit('new_files', item='code', name=name, sha256=meta['sha256'], patched=name == PAYLOAD['patched_ledger']['name'])
        if back != body:
            raise Stop('new code file %s reads back differently' % name)
    cfg = base64.b64decode(B['new_config_b64'])
    if sha(cfg) != B['new_config_sha256']:
        raise Stop('new config bytes differ from the bound SHA')
    write_exclusive(PAYLOAD['paths']['new_config'], cfg, 0o444)
    EXTRA_READ.add(paths['new_config'])
    back, meta = bounded_read(paths['new_config'], PAYLOAD['caps']['config'])
    emit('new_files', item='config', path=paths['new_config'], sha256=meta['sha256'])
    if back != cfg:
        raise Stop('new config reads back differently')


def dry_load():
    """In a child process, before the service is touched: the new code loads the new config, and its identity is the one the migration will store.  No database is opened."""
    step('dry_load')
    src = ("import json, sys, types\nfrom pathlib import Path\nsys.path.insert(0, sys.argv[1])\nimport cross_stage_ledger as L\n"
           "cfg = L.LedgerConfig.load(Path(sys.argv[2]))\nprint(L.LedgerScheduler._config_identity(types.SimpleNamespace(config=cfg)))\n")
    proc = subprocess.Popen([PAYLOAD['python'], '-B', '-c', src, PAYLOAD['paths']['code_dir'], PAYLOAD['paths']['new_config']], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, close_fds=True, cwd=PAYLOAD['paths']['code_dir'])
    out, error = proc.communicate()
    seen = out.decode('utf-8', 'replace').strip()
    equal = proc.returncode == 0 and seen == B['new_config_json']
    emit('dry_load', returncode=proc.returncode, identity_equal=equal, stderr=error.decode('utf-8', 'replace')[-2000:])
    if not equal:
        raise Stop('the new code and config do not load to the planned identity')


def stop_service():
    """One interrupt to the bound identity, re-read right before.  Success needs both: that identity gone and the socket gone.  Past the limit this reports and stops, and nothing else is sent."""
    step('interrupt')
    state, row = daemon_state()
    if state != 'running':
        raise Stop('the bound daemon identity is not running right before the interrupt: %s' % state)
    STEP['interrupt_sent'] = True
    emit('interrupt', pid=DAEMON['pid'], start_ticks=DAEMON['start_ticks'], number=SIGINT_NUMBER)
    os.kill(DAEMON['pid'], SIGINT_NUMBER)
    deadline = time.monotonic() + PAYLOAD['limits']['interrupt_wait_seconds']
    while True:
        state, row = daemon_state()
        sock = path_state(PAYLOAD['socket_path'])
        if state == 'gone' and sock.get('state') == ABSENT:
            emit('interrupt_result', stopped=True, daemon_state=state, socket_state=sock.get('state'))
            return
        if time.monotonic() >= deadline:
            emit('interrupt_result', stopped=False, daemon_state=state, stat=row, socket=sock, note='no other signal, no socket removal: report and stop')
            raise Stop('the service did not stop inside the limit: daemon %s, socket %s' % (state, sock.get('state')))
        time.sleep(PAYLOAD['limits']['poll_seconds'])


def copy_exclusive(src, dst):
    """Whole bytes to a new path, 0444; the source must not change during the copy."""
    s = check_components(src)
    if s.st_size > PAYLOAD['caps']['database']:
        raise Stop('database %d B is over the copy limit' % s.st_size)
    digest = hashlib.sha256()
    fd = os.open(dst, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    try:
        with open(src, 'rb') as fh:
            while True:
                block = fh.read(CHUNK)
                if not block:
                    break
                digest.update(block)
                done = 0
                while done < len(block):
                    done += os.write(fd, block[done:])
        os.fsync(fd)
        os.fchmod(fd, 0o444)
    finally:
        os.close(fd)
    after = check_components(src)
    if (after.st_ino, after.st_size, after.st_mtime_ns) != (s.st_ino, s.st_size, s.st_mtime_ns):
        raise Stop('the database changed during the copy')
    return digest.hexdigest(), s.st_size


def backup_and_check(ctx):
    step('after_stop_checks')
    check_scan('process_scan_after', -1)
    db = PAYLOAD['ledger_path']
    snapshot, summary = read_snapshot(db, L2)
    rows = list(snapshot['tables']['reservations'].values())
    active = [r for r in rows if r.get('state') == 'ACTIVE']
    held = {r['token']: r for r in rows if r.get('state') == 'HELD'}
    wrong = []
    if summary['view'] != 'confirmed':
        wrong.append('side files remain after the stop: %s' % summary['sides_after'])
    if active:
        wrong.append('ACTIVE reservations exist')
    for bound in B['status']['held_rows']:
        have = held.get(bound['token']) or {}
        if {k: have.get(k) for k in bound} != bound:
            wrong.append('HELD row %s differs from the first step' % bound['token'])
    if set(held) != {r['token'] for r in B['status']['held_rows']}:
        wrong.append('the set of HELD rows differs from the first step')
    if len(rows) != B['status']['reservation_rows']:
        wrong.append('reservation count differs from the first step')
    if B['snapshot']['view'] == 'confirmed' and summary['sha256'] != B['snapshot']['sha256']:
        wrong.append('logical snapshot differs from the first step')
    emit('after_stop', summary, problems=wrong, compared_to_first_step_snapshot=B['snapshot']['view'] == 'confirmed')
    if wrong:
        raise Stop('; '.join(wrong))
    ctx['before'] = snapshot
    step('backup')
    backup = PAYLOAD['paths']['backup']
    file_sha, size = copy_exclusive(db, backup)
    copy_snapshot, copy_summary = read_snapshot(backup, L2)
    emit('backup', path=backup, sha256=file_sha, size=size, logical_sha256=copy_summary['sha256'], logical_equal=copy_summary['sha256'] == summary['sha256'])
    if copy_summary['sha256'] != summary['sha256']:
        raise Stop('the backup does not read back as the database')


def migrate(ctx):
    step('migrate')
    db = PAYLOAD['ledger_path']
    try:
        res = L2['migrate'](db, B['old_config_json'], B['new_config_json'], PAYLOAD['fixed_overhead_bytes'], {'ledger_code_sha256': PAYLOAD['patched_ledger']['sha256'], 'old_config_sha256': B['config_sha256'], 'new_config_sha256': B['new_config_sha256']}, fail_after=PAYLOAD.get('test_fail_after'))
    except Exception as exc:
        emit('migrate', err(exc), committed=False, note='the transaction rolled back')
        after, summary = read_snapshot(db, L2)
        emit('migrate', item='after_rollback', sha256=summary['sha256'], equal_to_before=L2['snapshot_sha256'](ctx['before']) == summary['sha256'])
        raise Stop('migration refused: %r' % (exc,))
    emit('migrate', committed=True, before_sha256=res['before_sha256'], after_sha256=res['after_sha256'], diff=res['diff'], held_rows=res['held_rows'])
    step('read_back')
    after, summary = read_snapshot(db, L2)
    diff = L2['logical_diff'](ctx['before'], after)
    row = {'stage': L2['STAGE_NAME'], 'cap_bytes': L2['STAGE_CAP_BYTES'], 'fixed_overhead_bytes': PAYLOAD['fixed_overhead_bytes']}
    problems = L2['diff_problems'](diff, row)
    if PAYLOAD.get('test_force_readback_problem'):
        problems = problems + ['test: forced read-back problem']
    emit('read_back', sha256=summary['sha256'], problems=problems, diff=diff)
    if problems:
        step('restore')
        restored = L2['restore_from_backup'](db, PAYLOAD['paths']['backup'], B['new_config_json'], PAYLOAD['fixed_overhead_bytes'], True)
        check, check_summary = read_snapshot(db, L2)
        emit('restore', restored=True, diff=restored, sha256=check_summary['sha256'], equal_to_before=check_summary['sha256'] == L2['snapshot_sha256'](ctx['before']), note='service stays stopped')
        raise Stop('the migration read back wrong; restored from the backup: %s' % problems)


def restart(ctx):
    """One detached start, as the old daemon's argv with only the code and config paths replaced.  Same cwd.  Status is then read back.  A failed start is reported; nothing is started twice."""
    step('restart')
    paths = PAYLOAD['paths']
    argv = PAYLOAD['new_daemon_argv']
    out_fd = os.open(paths['d0_dir'] + '/scheduler.stdout', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    err_fd = os.open(paths['d0_dir'] + '/scheduler.stderr', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    try:
        proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out_fd, stderr=err_fd, cwd=DAEMON['cwd'], start_new_session=True, close_fds=True)
    finally:
        os.close(out_fd)
        os.close(err_fd)
    state, row = stat_of(proc.pid)
    emit('restart', pid=proc.pid, argv=argv, stat=row)
    deadline = time.monotonic() + PAYLOAD['limits']['restart_wait_seconds']
    result = None
    last = None
    while time.monotonic() < deadline:
        rc = proc.poll()
        if rc is not None:
            break
        if path_state(PAYLOAD['socket_path']).get('kind') == 'socket':
            try:
                result, digest, size = read_status(PAYLOAD['socket_path'])
                break
            except Exception as exc:
                last = repr(exc)
        time.sleep(PAYLOAD['limits']['poll_seconds'])
    rc = proc.poll()
    if result is None:
        tail = {}
        for name in ('scheduler.stdout', 'scheduler.stderr'):
            path = paths['d0_dir'] + '/' + name
            EXTRA_READ.add(path)
            data, meta = bounded_read(path, PAYLOAD['caps']['log'])
            tail[name] = {'size': meta['size'], 'text': data.decode('utf-8', 'replace')[-4000:] if data is not None else None}
        emit('restart', started=False, returncode=rc, last_status_error=last, logs=tail, note='not started again')
        raise Stop('the new daemon gave no status inside the limit (rc %r)' % (rc,))
    summary = status_summary(result)
    stages, bound = summary.get('stages') or {}, B['status']['stages']
    new_stage = stages.get(L2['STAGE_NAME']) or {}
    checks = {'new_stage_cap': new_stage.get('cap_bytes') == L2['STAGE_CAP_BYTES'], 'new_stage_fixed_is_the_approved_value': new_stage.get('fixed_overhead_bytes') == PAYLOAD['fixed_overhead_bytes'],
              'new_stage_empty': new_stage.get('committed_bytes') == 0 and new_stage.get('reserved_bytes') == 0, 'other_stages_unchanged': {k: v for k, v in stages.items() if k != L2['STAGE_NAME']} == bound,
              'held_rows_still_billed': summary['held_rows'] == B['status']['held_rows'], 'no_active': summary['active_rows'] == [], 'state_counts_unchanged': summary['state_counts'] == B['status']['state_counts'],
              'reservations_unchanged': summary['reservations_sha256'] == B['status']['reservations_sha256'], 'inflight_unchanged': summary['inflight_unwritten_bytes'] == B['status']['inflight_unwritten_bytes']}
    state, row = stat_of(proc.pid)
    masks = proc_signal_masks(proc.pid) if state == 'present' else None
    emit('restart', started=True, pid=proc.pid, stat=row, signal_masks=masks, summary=summary, checks=checks)
    if not all(checks.values()):
        raise Stop('the new daemon status differs: %s' % sorted(k for k, v in checks.items() if not v))
    ctx['new_daemon'] = {'pid': proc.pid, 'start_ticks': (row or {}).get('start_ticks')}


def main():
    ctx = {}
    item('nvidia_smi', 'nvidia-smi', lambda: run_cmd(['nvidia-smi']))
    item('nvidia_smi', 'query-compute-apps', lambda: run_cmd(['nvidia-smi', '--query-compute-apps=pid,process_name,used_memory', '--format=csv']))
    try:
        recheck_before_stop(ctx)
        write_new_files(ctx)
        dry_load()
        stop_service()
        backup_and_check(ctx)
        migrate(ctx)
        restart(ctx)
    except (Stop, Refused, OSError, ValueError, KeyError, TypeError) as exc:
        emit('done', completed=False, stage=STEP['name'], interrupt_sent=STEP['interrupt_sent'], reason=str(exc)[:2000], error_type=type(exc).__name__, tool_version=TOOL_VERSION,
             note='stopped here; no retry, no cleanup; if the interrupt was sent, the service is not running under the old identity and nothing restarts it')
        return
    emit('done', completed=True, stage=STEP['name'], interrupt_sent=True, new_daemon=ctx.get('new_daemon'), tool_version=TOOL_VERSION, note='the ledger now has the new stage; this does not approve any test or training')


if __name__ == '__main__':
    main()
