
# ================================================================ CL v0.97 G3b: one read-only retrieval (follows remote_lib_cl97.py on stdin)
# Reads only the launcher dir the payload names, the token dir beside it, the run dir found there and the record of this token, never a "latest" anything.
# The identities come from started.json in that named dir; the runner compares them with what G3a brought back.  State reported: RUNNING, EXIT_RECORDED or
# UNKNOWN with a reason.  RUNNING and UNKNOWN never lead to a restart, a cleanup or any action.  While the driver may be alive nothing under the product root
# or the run dir is opened.  Over a cap or changed during the read: incomplete, no content sent.  This script opens files with 'rb' only and creates nothing.
KEEP['rows'] = False
LAUNCHER = PAYLOAD['launcher']
LDIR = TOKEN_DIR + '/' + LAUNCHER['dir_name']
CAPS = PAYLOAD['retrieval_caps']
CHUNK = 1 << 20
LOG_NAMES = ('driver.stdout.log', 'driver.stderr.log', 'wrapper.log')
LAUNCHER_NAMES = ('launch_spec.json', 'wait_wrapper.py', 'started.json', 'exit_record.json') + LOG_NAMES
RUN_RE = re.compile(r'^run-[0-9]+$')
RUN_CAPPED = {'expected_set.json': 'expected_set', 'verification.json': 'verification', 'ACCEPT_RESIDUAL_REPORT.json': 'report'}
RUN_OTHER = ('plan_accept_expect.json', 'plan_accept_verify.json', 'shell_accept_expect.stderr', 'shell_accept_verify.stderr',
             'supervisor_receipt_accept_expect.json', 'supervisor_receipt_accept_verify.json')
EXIT_OUTCOMES = {'driver_exited', 'driver_killed_by_signal', 'spawn_failed'}


def retrieve(path, cap, label, tail=False):
    """One bounded whole-file read.  Size over the cap: nothing is read.  The content goes out in base64 parts only if the read was complete and unchanged."""
    EXTRA_READ.add(path)
    guard(path)
    s = os.lstat(path)
    out = {'item': label, 'path': path, 'state': PRESENT, 'size': s.st_size, 'mode': oct(s.st_mode), 'mtime_ns': s.st_mtime_ns, 'cap_bytes': cap, 'complete': False, 'cap_hit': False, 'sha256': None, 'retrieved_bytes': 0}
    if s.st_size > cap:
        out.update(cap_hit=True, incomplete_reason='over_cap')
        emit('retrieved', out)
        return out
    data, meta = read_capped(path, cap, s)
    final = os.lstat(path)
    if not meta['complete'] or (final.st_size, final.st_mtime_ns, final.st_ino) != (s.st_size, s.st_mtime_ns, s.st_ino):
        out.update(changed_during_read=True, incomplete_reason='changed_during_read')
        emit('retrieved', out)
        return out
    out.update(complete=True, sha256=sha(data), retrieved_bytes=len(data), parts=(len(data) + CHUNK - 1) // CHUNK)
    emit('retrieved', out)
    for i in range(out['parts']):
        emit('retrieved_part', {'item': label, 'part': i, 'b64': base64.b64encode(data[i * CHUNK:(i + 1) * CHUNK]).decode('ascii')})
    return out


def retrieve_row(path, cap, label):
    """retrieve() with its failure as a row; absence is confirmed_absent, nothing else is."""
    try:
        return retrieve(path, cap, label), None
    except Exception as exc:
        row = dict(err(exc), item=label, path=path, complete=False, sha256=None)
        emit('retrieved', row)
        return row, exc


def small_json(name):
    path = LDIR + '/' + name
    EXTRA_READ.add(path)
    try:
        guard(path)
        data, meta = read_capped(path, TEXT_CAP, os.lstat(path))
    except FileNotFoundError:
        return None, ABSENT, None
    except Exception as exc:
        return None, FAILED, repr(exc)
    if not meta['complete']:
        return None, 'incomplete', 'over the cap or changed'
    try:
        return json.loads(data.decode('utf-8')), PRESENT, None
    except ValueError as exc:
        return None, 'unparsable', repr(exc)


def alive(identity, boot_now, boot_then):
    """True / False / None for one bound identity: same boot, same pid, same start ticks, not a zombie.  Another boot means that process is gone.  A failed read is None."""
    if not isinstance(identity, dict) or type(identity.get('pid')) is not int or type(identity.get('start_ticks')) is not int:
        return None
    if not boot_now or not boot_then:
        return None
    if boot_now != boot_then:
        return False
    try:
        st = ProcFS().stat(identity['pid'])
    except OSError:
        return None
    if st is None or st['start_ticks'] != identity['start_ticks']:
        return False
    return st['state'] not in ('Z', 'X')


BINDING_KEYS = ('token', 'config_sha256', 'payload_sha256', 'wrapper_sha256', 'remote_script_sha256', 'boot_id')


def contradictions(spec, started, exit_rec):
    """Every mismatch between the three records and the payload.  Any one makes the state UNKNOWN."""
    out = []
    if spec.get('token') != TOKEN or spec.get('config_sha256') != DEPLOYED['sha256'] or spec.get('launcher_dir') != LDIR or spec.get('wrapper_sha256') != LAUNCHER['wrapper_sha256']:
        out.append('launch_spec differs from the payload')
    for name, doc in (('started', started), ('exit_record', exit_rec)):
        if isinstance(doc, dict) and any(doc.get(k) != spec.get(k) for k in BINDING_KEYS):
            out.append('%s binding differs from launch_spec' % name)
    if isinstance(started, dict) and isinstance(exit_rec, dict):
        for who in ('wrapper', 'driver'):
            a, b = started.get(who) or {}, exit_rec.get(who) or {}
            if (a.get('pid'), a.get('start_ticks')) != (b.get('pid'), b.get('start_ticks')):
                out.append('%s identity differs between started and exit_record' % who)
    if isinstance(exit_rec, dict):
        rc, sg, outcome = exit_rec.get('returncode'), exit_rec.get('term_signal'), exit_rec.get('outcome')
        if outcome not in EXIT_OUTCOMES or (outcome == 'driver_exited' and (type(rc) is not int or sg is not None)) or (outcome == 'driver_killed_by_signal' and (type(sg) is not int or rc is not None)):
            out.append('exit_record fields do not fit its outcome')
    return out


def classify(spec, spec_state, started, started_state, exit_rec, exit_state, boot_now):
    """(state, reason, facts).  Only a complete record whose identity fits everything is EXIT_RECORDED."""
    facts = {'launch_spec_state': spec_state, 'started_state': started_state, 'exit_record_state': exit_state, 'boot_id_now': boot_now}
    if spec_state != PRESENT or not isinstance(spec, dict):
        return 'UNKNOWN', 'launch_spec_missing_or_unreadable', facts
    boot_then = spec.get('boot_id')
    facts['boot_id_at_start'] = boot_then
    wrong = contradictions(spec, started, exit_rec)
    facts['contradictions'] = wrong
    wrapper, driver = (started or exit_rec or {}).get('wrapper'), (started or exit_rec or {}).get('driver')
    a_w, a_d = alive(wrapper, boot_now, boot_then), alive(driver, boot_now, boot_then)
    facts.update(wrapper_identity=wrapper, driver_identity=driver, wrapper_alive=a_w, driver_alive=a_d)
    if wrong:
        return 'UNKNOWN', 'identity_contradiction', facts
    if exit_state not in (ABSENT, PRESENT):
        return 'UNKNOWN', 'exit_record_unreadable', facts
    if exit_state == PRESENT:
        if exit_rec.get('outcome') == 'spawn_failed':
            return 'EXIT_RECORDED', 'driver_never_started', facts
        if a_d is not False:
            return 'UNKNOWN', 'exit_record_present_but_driver_not_proved_gone', facts
        return 'EXIT_RECORDED', 'exit_record_identity_fits', facts
    if started_state != PRESENT:
        return 'UNKNOWN', 'started_missing_and_no_exit_record', facts
    if a_d is True:
        return 'RUNNING', 'driver_identity_alive', facts
    if a_d is None:
        return 'UNKNOWN', 'driver_state_not_readable', facts
    if a_w is True:
        return 'UNKNOWN', 'driver_gone_wrapper_alive_no_record_yet', facts
    return 'UNKNOWN', 'exit_record_missing_both_gone' if a_w is False else 'exit_record_missing_wrapper_state_not_readable', facts


def list_tree(root, limit=LISTING_LIMIT):
    """Names, sizes and modes below the token dir (no link followed, no file opened); bounded."""
    rows, stack, hit, total = [], [root], False, 0
    while stack and not hit:
        base = stack.pop()
        with os.scandir(base) as it:
            for e in it:
                if len(rows) >= limit:
                    hit = True
                    break
                s = e.stat(follow_symlinks=False)
                kind = 'dir' if stat.S_ISDIR(s.st_mode) else 'file' if stat.S_ISREG(s.st_mode) else 'other'
                rows.append({'path': base + '/' + e.name, 'kind': kind, 'size': s.st_size, 'mode': oct(s.st_mode)})
                if kind == 'file':
                    total += s.st_size
                if kind == 'dir':
                    stack.append(base + '/' + e.name)
    return {'rows': sorted(rows, key=lambda r: r['path']), 'cap_hit': hit, 'complete': not hit, 'file_bytes_total': total, 'note': 'registered only, not a criterion'}


def token_listing():
    """The token dir as it is: the launcher dir, and the run dirs the driver made; more than one run dir is reported, not chosen among."""
    if not stat.S_ISDIR(check_components(TOKEN_DIR).st_mode):
        raise Refused('not a directory: %s' % TOKEN_DIR)
    names, hit = bounded_names(TOKEN_DIR)
    runs = [n for n in names if RUN_RE.match(n)]
    return {'names': names, 'cap_hit': hit, 'run_dirs': runs, 'launcher_present': LAUNCHER['dir_name'] in names, 'other_names': [n for n in names if n not in runs and n != LAUNCHER['dir_name']]}


def s_after_exit(ctx, full):
    """Files the driver wrote.  Reached only when the driver is not alive.  full = the exit record fits, so the product tree and the code dir are also read."""
    listing = item('token_dir', 'listing', token_listing)
    runs = (listing or {}).get('run_dirs') or []
    if len(runs) == 1:
        run = TOKEN_DIR + '/' + runs[0]
        for name, cap_key in RUN_CAPPED.items():
            retrieve_row(run + '/' + name, CAPS[cap_key], name)
        for name in RUN_OTHER:
            retrieve_row(run + '/' + name, CAPS['other'], name)
    else:
        emit('token_dir', {'item': 'run_dir_choice', 'run_dirs': runs, 'read': False, 'note': 'none or more than one: no choice is made, no run file is read'})
    retrieve_row(RECORD_PATH, CAPS['acceptance'], 'ACCEPTANCE')
    item('token_dir', 'tree_listing', lambda: list_tree(TOKEN_DIR))
    item('acceptance_listing', 'names', lambda: dict(zip(('names', 'cap_hit'), bounded_names(ACCEPT_ROOT))))
    item('control_listing', 'names', lambda: dict(zip(('names', 'cap_hit'), bounded_names(CONTROL))))
    ctx['cfg'] = {'endpoint': PAYLOAD['endpoint']}
    try:
        s_ledger_status(ctx)
    except Exception as exc:
        emit('ledger_status', err(exc))
    if not full:
        emit('product_tree', {'item': 'tree_state', 'state': NOT_CHECKED, 'read': False, 'reason': 'the exit record does not fit: the product root is not touched'})
        return
    item('product_tree', 'tree_state', lambda: tree_state(OUT))
    s_code_files(ctx)


def main():
    ctx = {'identity_problems': []}
    for fn in (s_nvidia_smi, s_binding, s_identity_time):
        fn(ctx)
    if identity_problems():
        emit('done', state='UNKNOWN', reason='payload identity', problems=identity_problems(), tool_version=TOOL_VERSION)
        return
    if not re.fullmatch(r'run-launcher-[0-9]+', LAUNCHER['dir_name']):
        emit('done', state='UNKNOWN', reason='launcher dir name not in the accepted format', tool_version=TOOL_VERSION)
        return
    spec, spec_state, spec_err = small_json('launch_spec.json')
    started, started_state, started_err = small_json('started.json')
    exit_rec, exit_state, exit_err = small_json('exit_record.json')
    emit('launcher_records', launcher_dir=LDIR, spec=spec, spec_state=spec_state, spec_error=spec_err, started=started, started_state=started_state, started_error=started_err,
         exit_record=exit_rec, exit_state=exit_state, exit_error=exit_err)
    state, reason, facts = classify(spec, spec_state, started, started_state, exit_rec, exit_state, ctx.get('boot_id'))
    emit('state', state=state, reason=reason, facts=facts, note='RUNNING and UNKNOWN are reports: no restart, no cleanup, no action; whether to read again is a separate approval')
    for name in LAUNCHER_NAMES[1:2] + LOG_NAMES:
        retrieve_row(LDIR + '/' + name, CAPS['other'], 'launcher/' + name)
    if state == 'EXIT_RECORDED':
        s_after_exit(ctx, True)
    elif facts.get('driver_alive') is False and reason.startswith(('exit_record_missing', 'identity_contradiction')):
        s_after_exit(ctx, False)
    emit('done', state=state, reason=reason, tool_version=TOOL_VERSION, note='a reading of this one observation; not an acceptance')


if __name__ == '__main__':
    main()
