
# ================================================================ CL v0.97 G3a: one start and a bounded observation (follows remote_lib_cl97.py on stdin)
# Order: re-read everything the start rests on; decide in three columns; make the one-shot launcher dir; start the wrapper once, detached; observe up to
# launcher.observe_seconds; return.  The observation ending says nothing about the acceptance.  Nothing here sends anything to any process, at any time.
# A broken stdout before the start ends this script before the start: an exception in emit() is never caught past main.  After the start the wrapper is
# independent of this script, its stdout and this SSH session.
LAUNCHER = PAYLOAD['launcher']
LDIR = TOKEN_DIR + '/' + LAUNCHER['dir_name']
WRAPPER_BYTES = base64.b64decode(LAUNCHER['wrapper_b64'])
HEAD_CAP = 8 * KIB
DRIVER_ARGV = PAYLOAD['driver_argv']
PRODUCT_FORBIDDEN = re.compile(r'^(?:supervisor_receipt.*|checker\..*|gate_report\.json|expected_set\.json|verification\.json)$')


def start_identity_problems():
    out = identity_problems()
    if sha(WRAPPER_BYTES) != LAUNCHER['wrapper_sha256']:
        out.append('wrapper bytes differ from the bound SHA')
    if not re.fullmatch(r'run-launcher-[0-9]+', LAUNCHER['dir_name']):
        out.append('launcher dir name not in the accepted format')
    if (DRIVER_ARGV[:5] != [PAYLOAD['python'], '-B', '-I', PAYLOAD['code_dir'] + '/serial_driver.py', PAYLOAD['driver_subcommand']] or '--ruling' in DRIVER_ARGV
            or DRIVER_ARGV[5:12] != [DEPLOYED['path'], DEPLOYED['sha256'], BATCH['batch_id'], TOKEN, OUT, EXPECTED_TREE, PAYLOAD['scene_manifest_sha256']] or len(DRIVER_ARGV) != 12):
        out.append('driver argv differs from the plan template')
    return out


def s_session_policy(ctx):
    """Registered only, never a criterion: what these say about a process outliving this SSH.  The detach and the identity / exit records carry the design, not these rows."""
    def linger():
        path = '/var/lib/systemd/linger/' + PAYLOAD['account']
        try:
            return path_state(path, 'file')
        except FileNotFoundError as exc:
            return dict(err(exc), path=path, exists=False)

    def logind():
        res = text_of('/etc/systemd/logind.conf')
        lines = [l for l in res.pop('text').splitlines() if 'KillUserProcesses' in l or 'KillOnlyUsers' in l or 'KillExcludeUsers' in l]
        return {**res, 'kill_lines': lines}
    item('session_policy', 'linger', linger, note='registered only')
    item('session_policy', 'logind_conf', logind, note='registered only; a drop-in directory is not read here')


def s_deployed_config(ctx):
    def read():
        s = check_components(DEPLOYED['path'])
        data, meta = safe_capped(DEPLOYED['path'], max(CONFIG_CAP, DEPLOYED['bytes']))
        meta.update(bound_sha256=DEPLOYED['sha256'], equal_to_bound=meta['sha256_whole_file'] == DEPLOYED['sha256'], mode=oct(s.st_mode), mode_is_0444=s.st_mode == stat.S_IFREG | 0o444, size_equal=s.st_size == DEPLOYED['bytes'])
        if not meta['equal_to_bound']:
            return meta
        cfg = json.loads(data.decode('utf-8'))
        ctx['cfg'] = cfg
        acc = cfg.get('acceptance')
        meta.update(acceptance_batch_ids=[a.get('batch_id') for a in acc] if isinstance(acc, list) else None, external_inflight_bytes=cfg.get('external_inflight_bytes'),
                    endpoint=cfg.get('endpoint'), python=cfg.get('python'), code_dir=cfg.get('code_dir'), control_dir=cfg.get('control_dir'))
        return meta
    item('deployed_config', 'config', read)


def s_base_config_read(ctx):
    def read():
        data, meta = safe_capped(CONFIG['path'], CONFIG_CAP)
        meta.update(bound_sha256=CONFIG['sha256'], equal_to_bound=meta['sha256_whole_file'] == CONFIG['sha256'])
        return meta
    item('base_config', 'server_config', read)


def s_scan(ctx, label):
    def fn():
        res = scan_processes(ProcFS(), os.getpid(), os.geteuid(), PAYLOAD['project_root'], PAYLOAD['target_roots'], PAYLOAD['ledger_daemon_argv'], PAYLOAD['watch_names'], OUT)
        ctx['scan'] = {k: res[k] for k in ('ok', 'references', 'project_processes', 'ledger_daemons')}
        return bound_rec_lists(res)
    item(label, 'scan', fn, scope='this account only')


def s_h5_stat(ctx):
    """The stat of 0.h5 only: the file is never opened here."""
    def fn():
        s = check_components(OUT + '/' + H5['name'])
        return {'state': PRESENT, 'regular': stat.S_ISREG(s.st_mode), 'size': s.st_size, 'bound_bytes': H5['bytes'], 'mtime_ns': s.st_mtime_ns, 'ino': s.st_ino, 'opened': False}
    item('h5_stat', H5['name'], fn)


def s_self_refs(ctx):
    """This process right before the start: no cwd and no open file under the product root."""
    def fn():
        me = os.getpid()
        fs = ProcFS()
        cwd = fs.link(me, 'cwd')
        fds = fs.fds(me)
        hits = sorted(t for t in list(fds.values()) + [cwd] if under(t[:-10] if t.endswith(' (deleted)') else t, OUT))
        return {'cwd': cwd, 'fd_count': len(fds), 'hits': hits}
    ctx['self_refs'] = item('self_refs', 'self', fn)


def load_budget_module():
    """shared_budget.py of the code dir, as the bytes whose SHA was just checked against the payload."""
    path = PAYLOAD['code_dir'] + '/shared_budget.py'
    guard(path)
    data, meta = read_capped(path, TEXT_CAP, os.lstat(path))
    if not meta['complete'] or sha(data) != named_files()[path]:
        raise Refused('shared_budget.py is not the bound file')
    ns = {'__name__': 'shared_budget_bound'}
    exec(compile(data, path, 'exec'), ns)
    return ns


class SBView:
    def __init__(self, ns):
        self.FLOOR, self.evaluate, self.BudgetRejected = ns['FLOOR'], ns['evaluate'], ns['BudgetRejected']


def is_count(n):
    return type(n) is int and n >= 0


NEXT_FUTURE = {'autobot_h5': 0}  # rulings 11:10 item 1: for this evaluation only


def four_gates(status, free, configured, fresh, SB):
    """run_g2_preflight_fix1.py four_gates, unchanged: shared_budget.evaluate with the inputs of serial_driver.py L841-846 and next = future = 0.  What cannot be computed is None, not a pass."""
    missing = []
    stages = status.get('stages') if status else None
    rows = status.get('active_held_rows') if status else None
    if not status or status.get('complete') is not True:
        missing.append('ledger status not complete')
    if not is_count(free):
        missing.append('free bytes')
    if not is_count(configured):
        missing.append('configured external_inflight_bytes (server config not read as bound)')
    if not is_count(fresh):
        missing.append('isolation ledger reading not complete')
    inflight = status.get('inflight_unwritten_bytes') if status else None
    if not is_count(inflight):
        missing.append('status in-flight')
    stages_ok = isinstance(stages, dict) and bool(stages) and 'autobot_h5' in stages and isinstance(rows, list) and status.get('complete') is True and all(
        isinstance(v, dict) and all(is_count(v.get(k)) for k in ('cap_bytes', 'fixed_overhead_bytes', 'committed_bytes', 'reserved_bytes')) for v in stages.values()) and all(
        isinstance(r, dict) and isinstance(r.get('stage'), str) and r.get('state') in ('ACTIVE', 'HELD') and is_count(r.get('reserved_bytes')) and is_count(r.get('actual_written_bytes')) for r in rows)
    if not stages_ok:
        missing.append('stage summaries or ACTIVE / HELD rows')
    floor_ok = bool(status) and status.get('reserve_free_bytes') == SB.FLOOR
    if status and not floor_ok:
        missing.append('status reserve_free_bytes %r differs from FLOOR %r' % (status.get('reserve_free_bytes'), SB.FLOOR))
    consistency = {}
    if stages_ok:
        for s, v in stages.items():
            total = sum(r.get('reserved_bytes', 0) for r in rows if r.get('stage') == s)
            consistency[s] = {'status_reserved': v['reserved_bytes'], 'sum_of_rows': total, 'equal': total == v['reserved_bytes']}
        unw = sum(max(r.get('reserved_bytes', 0) - r.get('actual_written_bytes', 0), 0) for r in rows)
        consistency['in_flight'] = {'status': inflight, 'sum_of_rows': unw, 'equal': unw == inflight}
        if not all(c['equal'] for c in consistency.values()):
            stages_ok = False
            missing.append('status summaries differ from the ACTIVE / HELD rows')
    disk_known = is_count(free) and is_count(configured) and is_count(fresh) and is_count(inflight) and floor_ok
    external = max(configured, fresh) if is_count(configured) and is_count(fresh) else None
    out = {'next': dict(NEXT_FUTURE), 'future': dict(NEXT_FUTURE),
           'inputs': {'free_bytes': free, 'status_inflight_unwritten_bytes': inflight, 'external_configured': configured, 'external_isolation_active_held_reserved': fresh, 'external_used': external,
                      'external_rule': 'max(configured, fresh)', 'floor': SB.FLOOR, 'status_reserve_free_bytes': status.get('reserve_free_bytes') if status else None},
           'status_consistency': consistency, 'stages_ok': stages_ok, 'floor_ok': floor_ok, 'missing_inputs': missing, 'evaluate_full': None}
    gates = {'realtime': None, 'completion': None, 'stage_next': None, 'stage_completion': None}
    per_stage = None
    try:
        budgets = {s: {'cap_bytes': v['cap_bytes'], 'fixed_overhead_bytes': v['fixed_overhead_bytes']} for s, v in stages.items()} if stages_ok else {}
        artifacts = [{'stage': s, 'actual_allocated_bytes': v['committed_bytes']} for s, v in stages.items()] if stages_ok else []
        reservations = [r for r in rows if r['state'] in ('ACTIVE', 'HELD')] if stages_ok else []
        if disk_known and stages_ok:
            r = SB.evaluate({'unwritten': inflight + external, 'artifacts': artifacts, 'reservations': reservations},
                            {'reserve_free_bytes': status['reserve_free_bytes'], 'budgets': budgets}, free, dict(NEXT_FUTURE), dict(NEXT_FUTURE))
            out['evaluate_full'] = r
            gates.update(realtime=r['gates']['realtime'], completion=r['gates']['completion'])
            per_stage = r['stages']
        elif disk_known:
            r = SB.evaluate({'unwritten': inflight + external, 'artifacts': [], 'reservations': []}, {'reserve_free_bytes': status['reserve_free_bytes'], 'budgets': {}}, free, {}, {})
            gates.update(realtime=r['gates']['realtime'], completion=r['gates']['completion'])
        elif stages_ok and floor_ok:
            r = SB.evaluate({'unwritten': 0, 'artifacts': artifacts, 'reservations': reservations}, {'reserve_free_bytes': status['reserve_free_bytes'], 'budgets': budgets}, 0, dict(NEXT_FUTURE), dict(NEXT_FUTURE))
            per_stage = r['stages']
    except SB.BudgetRejected as exc:
        out['evaluate_rejected'] = repr(exc)
        gates = {k: None for k in gates}
        per_stage = None
    if per_stage is not None:
        gates['stage_next'] = all(s['next_pass'] for s in per_stage.values())
        gates['stage_completion'] = all(s['completion_pass'] for s in per_stage.values())
        out['stages'] = per_stage
    out['gates'] = gates
    values = list(gates.values())
    out['passed'] = False if any(v is False for v in values) else None if any(v is None for v in values) else True
    return out


EXTERNAL_UNKNOWN = ('isolation_read_view_confirmed', 'gate_realtime', 'gate_completion', 'four_gates_passed')
EXTERNAL_MISSING_ONLY = ['isolation ledger reading not complete']


def judge_start(ctx, SB):
    """Approval note CL v0.97 item 2.  Every criterion True / False / None; a None is never read as a pass.  four_gates_passed is the overall reading, not a third disk gate."""
    rows = ROWS
    c = Crit()
    ident = one(rows, 'identity_time', 'identity')
    c('nvidia_smi_first', rows[0].get('section') == 'nvidia_smi' if rows else None)
    c('account_and_host', None if not ident or 'error' in ident else (ident.get('user'), ident.get('hostname')) == (PAYLOAD['account'], PAYLOAD['hostname']), user=ident.get('user'), host=ident.get('hostname'))
    c('boot_id_read', True if ctx.get('boot_id') else None)
    c('payload_identity', not start_identity_problems(), problems=start_identity_problems())
    dep = one(rows, 'deployed_config', 'config')
    c('deployed_config_sha_equal', dep.get('equal_to_bound'), sha256=dep.get('sha256_whole_file'), state=dep.get('state'), error=dep.get('error'))
    known = dep.get('equal_to_bound') is True
    c('deployed_config_0444_and_size', None if not known else dep.get('mode_is_0444') is True and dep.get('size_equal') is True, mode=dep.get('mode'))
    c('deployed_config_acceptance_has_this_batch', None if not known else BATCH['batch_id'] in (dep.get('acceptance_batch_ids') or []), got=dep.get('acceptance_batch_ids'))
    base = one(rows, 'base_config', 'server_config')
    c('base_config_sha_equal', base.get('equal_to_bound'), sha256=base.get('sha256_whole_file'), state=base.get('state'))

    rc = one(rows, 'history_files', 'BATCH_RECEIPT.json')
    close = rc.get('close_held') or {}
    known_close = rc.get('equal_to_bound') is True
    c('receipt_sha', rc.get('equal_to_bound'), sha256=rc.get('sha256_whole_file'), state=rc.get('state'))
    c('receipt_close_held_of_this_token', None if not known_close else (close.get('token') == TOKEN and close.get('state') == 'CLOSED_RESIDUAL' and close.get('files_modified_or_deleted') is False
                                                                         and (close.get('worker_exit_proof') or {}).get('mode') == 'PID_START_IDENTITY_EXITED'
                                                                         and (close.get('residual') or {}).get('tree_state_sha256') == EXPECTED_TREE))
    ck = one(rows, 'history_files', CHECKER['name'])
    c('checker_plan_sha', ck.get('equal_to_bound'), sha256=ck.get('sha256_whole_file'), state=ck.get('state'))
    c('checker_plan_target_equals_bound', ck.get('target_equal') if ck.get('equal_to_bound') is True else None)

    residual = close.get('residual') or {}
    t_rows = None
    for label in ('tree_before', 'tree_after'):
        t = one(rows, label, 'tree_state')
        complete = t.get('complete') is True and t.get('tree') is not None
        c(label + '_complete_and_equal', None if not complete else t['tree_state_sha256'] == EXPECTED_TREE, sha256=t.get('tree_state_sha256'), state=t.get('state'), cap_hit=t.get('cap_hit'), reason=t.get('reason') or t.get('error'))
        c(label + '_five_keys_equal_receipt_residual', None if not (complete and known_close and residual) else t['tree'] == {k: residual.get(k) for k in t['tree']}, tree=t.get('tree'))
        if label == 'tree_before' and complete and not t.get('rows_cap_hit'):
            t_rows = t.get('rows')
    if t_rows is None:
        c('product_listing', None, note='tree rows not complete')
        c('provenance_size_equals_registered', None)
    else:
        files = [r for r in t_rows if r[1] == 'f']
        odd = [r[0] for r in t_rows if r[1] not in ('f', 'd')]
        bad = [r[0] for r in files if PRODUCT_FORBIDDEN.match(r[0])]
        c('product_listing', len(files) == PAYLOAD['product_files'] and not odd and not bad, files=[r[0] for r in files], other_kinds=odd, forbidden_names=bad)
        size = next((r[2] for r in t_rows if r[0] == PROVENANCE['name']), None)
        c('provenance_size_equals_registered', size == PROVENANCE['bytes'], size=size, registered=PROVENANCE['bytes'], note='stat only; the file is not opened')
    h5 = one(rows, 'h5_stat', H5['name'])
    c('h5_stat_regular_and_size', None if h5.get('state') != PRESENT else h5.get('regular') is True and h5.get('size') == H5['bytes'], state=h5.get('state'), size=h5.get('size'), note='stat only: the driver hashes it itself')

    self_refs = ctx.get('self_refs') or {}
    c('self_holds_no_product_reference', None if 'hits' not in self_refs else not self_refs['hits'], hits=self_refs.get('hits'))
    gaps = process_criteria(rows, c, ('process_scan', 'process_scan_final'))

    status = one(rows, 'ledger_status', 'status')
    row_state = status.get('token_row_state')
    row = (status.get('token_rows') or [None])[0] if row_state == 'present' and len(status.get('token_rows') or []) == 1 else None
    if row is None:
        c('ledger_row', None if row_state != 'confirmed_absent' else False, state=row_state, error=status.get('error'))
    else:
        want_actual = PAYLOAD['ledger_actual_bytes']
        c('ledger_row', row.get('state') == 'CLOSED_RESIDUAL' and row.get('output_root') == OUT and row.get('task_id') == BATCH['task_id'] and row.get('actual_written_bytes') == want_actual and close.get('committed_residual_bytes') == want_actual, row=row)

    free_row = one(rows, 'free_bytes', 'statvfs')
    iso = one(rows, 'isolation_ledgers', 'summary')
    fresh = iso.get('fresh_active_held_reserved_total') if iso.get('complete') is True else None
    c('isolation_ledgers_all_read', True if iso.get('read_complete') is True else None, files=iso.get('files'), opened=iso.get('opened'), problems=iso.get('problem_files'), reason=iso.get('reason'))
    c('isolation_read_view_confirmed', True if iso.get('complete') is True else None, count=iso.get('view_unconfirmed_count'), sqlite_version=iso.get('sqlite_version'))
    gates = four_gates(status if status.get('ok') is True else None, free_row.get('free_bytes'), dep.get('external_inflight_bytes') if known else None, fresh, SB)
    for name in ('realtime', 'completion', 'stage_next', 'stage_completion'):
        c('gate_' + name, gates['gates'][name])
    c('four_gates_passed', gates['passed'], missing=gates['missing_inputs'], note='the overall reading, not a third disk gate')
    free, inflight = free_row.get('free_bytes'), status.get('inflight_unwritten_bytes')
    partial_known = is_count(free) and is_count(inflight) and gates['stages_ok'] and gates['floor_ok'] and status.get('complete') is True
    partial = free - inflight if partial_known else None
    c('partial_margin_free_minus_ledger_inflight_at_least_floor', None if not partial_known else partial >= SB.FLOOR, free=free, inflight=inflight, margin=partial, floor=SB.FLOOR,
      label='partial margin check without the unknown external; not the disk gates')
    acceptance_criteria(rows, c)
    code_criteria(rows, c)
    for group, name in (('identities', 'identities_sha_equal'), ('batch_input', 'batch_inputs_sha_equal'), ('acceptance_existing', 'existing_acceptance_record_sha_equal')):
        grp = [r for r in find_rows(rows, 'bound_inputs', 'named_sha') if r.get('group') == group]
        bad = [r.get('rel') for r in grp if (r.get('sha256') is not None and r.get('sha256') != r.get('bound_sha256')) or r.get('state') == 'confirmed_absent']
        none = [r.get('rel') for r in grp if r.get('sha256') is None and r.get('state') != 'confirmed_absent']
        want_n = sum(1 for f in BOUND_INPUTS if f['group'] == group)
        c(name, False if bad else None if none or len(grp) != want_n else True, wrong=bad, unread=none, count=len(grp), want=want_n)

    allowed = own_gap_allowed(gaps)
    view_is_the_only_cause = (iso.get('read_complete') is True and iso.get('complete') is not True and type(iso.get('view_unconfirmed_count')) is int and iso['view_unconfirmed_count'] > 0
                              and gates['missing_inputs'] == EXTERNAL_MISSING_ONLY)
    if view_is_the_only_cause and gates['gates']['stage_next'] is True and gates['gates']['stage_completion'] is True:
        allowed.update({k: 'external read view gap (approval note item 2): named risk exception' for k in EXTERNAL_UNKNOWN})
    columns = three_columns(c, allowed)
    columns.update(four_gates_inputs=gates, own_session_sshd_gaps=gaps, own_session_sshd_gap_accepted=[g['identity'] for g in gaps if g['accepted']],
                   partial_margin_bytes=partial, note='allowed under a named risk exception is not the same as the four gates passing')
    return columns


def write_new_file(path, data, mode):
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    try:
        done = 0
        while done < len(data):
            done += os.write(fd, data[done:])
        os.fsync(fd)
        os.fchmod(fd, mode)
    finally:
        os.close(fd)


def start_wrapper(ctx):
    """The one start: exclusive directories and files, then the wrapper in a new session.  Any failure here stops the run; nothing is removed or tried again."""
    os.mkdir(TOKEN_DIR)
    os.mkdir(LDIR)
    spec = {'schema': 'cl97-g3a-spec-v1', 'token': TOKEN, 'batch_id': BATCH['batch_id'], 'config_path': DEPLOYED['path'], 'config_sha256': DEPLOYED['sha256'], 'payload_sha256': PAYLOAD_SHA,
            'remote_script_sha256': PAYLOAD['remote_script_sha256'], 'wrapper_sha256': LAUNCHER['wrapper_sha256'], 'boot_id': ctx['boot_id'], 'driver_argv': DRIVER_ARGV, 'cwd': CONTROL, 'launcher_dir': LDIR,
            'written_ns': time.time_ns()}
    write_new_file(LDIR + '/launch_spec.json', (json.dumps(spec, sort_keys=True, ensure_ascii=True) + '\n').encode('ascii'), 0o444)
    write_new_file(LDIR + '/wait_wrapper.py', WRAPPER_BYTES, 0o444)
    log_fd = os.open(LDIR + '/wrapper.log', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    try:
        proc = subprocess.Popen([PAYLOAD['python'], '-B', '-I', '-S', LDIR + '/wait_wrapper.py', LDIR], stdin=subprocess.DEVNULL, stdout=log_fd, stderr=log_fd, cwd=CONTROL, start_new_session=True, close_fds=True)
    finally:
        os.close(log_fd)
    return spec, proc


def stat_or_none(pid):
    """The state of one bound pid; a zombie is not alive; a read failure other than absence stays visible."""
    try:
        st = ProcFS().stat(pid)
    except OSError as exc:
        return {'read_error': repr(exc)}
    return st


def read_small_json(name):
    path = LDIR + '/' + name
    try:
        check_components(path)
        data, meta = read_capped(path, TEXT_CAP, os.lstat(path))
    except FileNotFoundError:
        return None, 'absent'
    except OSError as exc:
        return None, 'read_failed: %r' % exc
    try:
        return json.loads(data.decode('utf-8')), 'present' if meta['complete'] else 'incomplete'
    except ValueError:
        return None, 'unparsable'


def log_head(name):
    path = LDIR + '/' + name
    try:
        data, meta = read_capped(path, HEAD_CAP, os.lstat(path))
    except OSError as exc:
        return {'name': name, 'error': repr(exc)}
    return {'name': name, 'size': meta['size'], 'head': data.decode('utf-8', 'replace'), 'cap_hit': meta['cap_hit']}


def observe(ctx, proc):
    """Up to observe_seconds.  Returns when the exit record is read or the time is up: only readings, never an action on either process."""
    deadline = time.monotonic() + LAUNCHER['observe_seconds']
    samples, exit_rec, exit_state, started, started_state = [], None, None, None, None
    while True:
        started, started_state = read_small_json('started.json')
        exit_rec, exit_state = read_small_json('exit_record.json')
        wrapper_rc = proc.poll()  # reaps the wrapper if it has ended; its own return code is not the driver's
        row = {'t_ns': time.time_ns(), 'started_state': started_state, 'exit_state': exit_state, 'wrapper_popen_pid': proc.pid, 'wrapper_rc_if_ended': wrapper_rc}
        if isinstance(started, dict):
            wrapper, driver = started.get('wrapper') or {}, started.get('driver') or {}
            ws, ds = stat_or_none(wrapper.get('pid', proc.pid)), stat_or_none(driver.get('pid', -1)) if driver.get('pid') else None
            row.update(wrapper_stat=ws, driver_stat=ds)
        samples.append(row)
        safe_emit('observe_sample', row)
        if exit_state != 'absent' or time.monotonic() >= deadline:
            break
        time.sleep(LAUNCHER['observe_step_seconds'])
    return samples, started, started_state, exit_rec, exit_state


def safe_emit(section, row=None, **kw):
    """After the start a broken stdout only ends the reporting: the wrapper does not depend on it."""
    try:
        emit(section, row, **kw)
    except OSError:
        pass


def receipt_of(samples, started, started_state, exit_rec, exit_state):
    """What this observation can say.  stable_identity needs the same driver pid and start ticks, alive, in every sample after started.json appeared, and more than one sample."""
    driver = (started or {}).get('driver') or {}
    wrapper = (started or {}).get('wrapper') or {}
    seen = [s.get('driver_stat') for s in samples if 'driver_stat' in s]
    stable = (len(seen) > 1 and type(driver.get('start_ticks')) is int and all(isinstance(d, dict) and d.get('start_ticks') == driver['start_ticks'] and d.get('state') not in ('Z', 'X') for d in seen))
    if exit_state == 'present' and isinstance(exit_rec, dict):
        kind = 'exit_record_obtained'
    elif exit_state != 'absent':
        kind = 'exit_record_unreadable'
    elif stable:
        kind = 'stable_identity_no_exit_record_yet'
    else:
        kind = 'identity_not_stable_or_missing'
    return {'receipt_kind': kind, 'wrapper': wrapper, 'driver': driver, 'exit_record': exit_rec, 'exit_state': exit_state, 'started_state': started_state, 'samples': len(samples),
            'observe_limit_seconds': LAUNCHER['observe_seconds'], 'launcher_dir': LDIR, 'boot_id_at_start': None,
            'note': 'a receipt only: no exit in this time is not a passed check, an exit record here is not the acceptance result until G3b reads it'}


def main():
    ctx = {'identity_problems': []}
    for fn in (s_nvidia_smi, s_binding, s_identity_time):
        fn(ctx)
    problems = start_identity_problems()
    if problems:
        emit('done', launched=False, reason='payload identity', problems=problems, tool_version=TOOL_VERSION)
        return
    s_background(ctx, 'start')
    s_session_policy(ctx)
    s_deployed_config(ctx)
    s_base_config_read(ctx)
    s_history(ctx)
    item('tree_before', 'tree_state', lambda: tree_state(OUT))
    s_h5_stat(ctx)
    s_scan(ctx, 'process_scan')
    for name, fn in (('ledger_status', s_ledger_status), ('isolation_ledgers', s_isolation), ('free_bytes', s_free_bytes), ('acceptance_dirs', s_acceptance), ('code_files', s_code_files), ('bound_inputs', s_bound_inputs)):
        try:
            fn(ctx)
        except Exception as exc:
            emit(name, err(exc))
    item('acceptance_listing', 'names', lambda: dict(zip(('names', 'cap_hit'), bounded_names(ACCEPT_ROOT))))
    item('control_listing', 'names', lambda: dict(zip(('names', 'cap_hit'), bounded_names(CONTROL))))
    item('tree_after', 'tree_state', lambda: tree_state(OUT))
    s_scan(ctx, 'process_scan_final')
    s_self_refs(ctx)
    columns = judge_start(ctx, SBView(load_budget_module()))
    emit('start_decision', **columns)
    if not columns['allowed_to_continue']:
        emit('done', launched=False, reason='start check', tool_version=TOOL_VERSION)
        return
    emit('start_attempt', launcher_dir=LDIR, boot_id=ctx['boot_id'], payload_sha256=PAYLOAD_SHA, note='from here the attempt counts as used whatever follows')
    try:
        spec, proc = start_wrapper(ctx)
    except Exception as exc:
        emit('start_failed', err(exc), note='not retried, not cleaned up')
        emit('done', launched=False, attempted=True, reason='start failed', tool_version=TOOL_VERSION)
        return
    safe_emit('wrapper_started', wrapper_pid=proc.pid, spec=spec)
    samples, started, started_state, exit_rec, exit_state = observe(ctx, proc)
    receipt = receipt_of(samples, started, started_state, exit_rec, exit_state)
    receipt['boot_id_at_start'] = ctx['boot_id']
    receipt['log_heads'] = [log_head(n) for n in ('driver.stdout.log', 'driver.stderr.log', 'wrapper.log')]
    safe_emit('start_receipt', receipt)
    safe_emit('done', launched=True, attempted=True, receipt_kind=receipt['receipt_kind'], tool_version=TOOL_VERSION, note='this says the start receipt was obtained; it says nothing about the acceptance')


if __name__ == '__main__':
    main()
