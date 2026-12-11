
# ================================================================ CL v0.98 D0 step 1: read only (follows remote_lib_d0.py on stdin)
# Reads the daemon identity, the code and config it was started on, the status, a logical snapshot of the database on an immutable open, and this account's processes.  Writes nothing and sends nothing to any process.
# It judges nothing either: every criterion is applied by the runner to the rows that came back, and the step stops here whatever they say.
KEEP_SCAN_LABEL = 'process_scan'


def s_identity(ctx):
    S = 'identity_time'

    def ident():
        import pwd
        uid = os.getuid()
        return {'uid': uid, 'euid': os.geteuid(), 'user': pwd.getpwuid(uid).pw_name, 'hostname': socket.gethostname(), 'tool_version': TOOL_VERSION, 'payload_sha256': PAYLOAD_SHA, 'python': sys.version, 'executable': sys.executable, 'pid': os.getpid(), 'time_ns': time.time_ns(),
                'python_localtime': time.strftime('%Y-%m-%dT%H:%M:%S%z %Z', time.localtime())}
    ctx['identity'] = item(S, 'identity', ident)
    item(S, 'date', lambda: run_cmd(['date', '+%Y-%m-%dT%H:%M:%S%z %Z']))

    def boot():
        data, _ = read_capped(BOOT_ID_FILE)
        return {'state': PRESENT, 'text': data.decode('utf-8', 'replace').strip()}
    res = item(S, 'boot_id', boot)
    ctx['boot_id'] = (res or {}).get('text')


def s_daemon(ctx):
    """The named argv must match exactly one live process of this account.  The name is not what identifies it: pid, start ticks, uids, argv, cwd, exe and open files are read and reported side by side."""
    scan = ctx.get('scan') or {}
    rows = scan.get('ledger_daemons') or []
    emit('daemon', {'item': 'matches', 'count': len(rows), 'expected_argv': PAYLOAD['daemon_argv']})
    if len(rows) != 1:
        return None
    row = rows[0]
    pid = row['pid']
    fs = ProcFS()

    def links():
        out = {}
        for name in ('exe', 'cwd', 'root'):
            try:
                out[name] = fs.link(pid, name)
            except OSError as exc:
                out[name] = {'error': err_kind(exc)}
        return dict(out, cgroup=row.get('cgroup'), stat=fs.stat(pid), uids=fs.uids(pid), fd_targets=row.get('fd_targets'))
    ctx['daemon_row'] = row
    item('daemon', 'identity', links, pid=pid, start_ticks=row.get('start_ticks'), argv=row.get('cmdline'))
    item('daemon', 'signal_masks', lambda: proc_signal_masks(pid), pid=pid)
    return row


def s_config(ctx):
    path = PAYLOAD['config_path']

    def read():
        data, meta = bounded_read(path, PAYLOAD['caps']['config'])
        if data is not None:
            ctx['config'] = json.loads(data.decode('utf-8'))
            send_parts('config_content', 'config', data)
        return meta
    item('config', 'file', read)


def s_status(ctx):
    cfg = ctx.get('config') or {}
    endpoint = (cfg.get('endpoint') or {}).get('path')
    if endpoint != PAYLOAD['socket_path']:
        emit('status', {'item': 'status', 'state': NOT_CHECKED, 'reason': 'the config endpoint is not the named socket', 'config_endpoint': endpoint})
        return
    emit('status', dict(path_state(endpoint), item='socket'))

    def read():
        result, digest, size = read_status(endpoint)
        return dict(status_summary(result), state=PRESENT, response_sha256=digest, response_bytes=size, current_free_bytes=result.get('current_free_bytes'))
    item('status', 'status', read)


def s_code(ctx):
    code = PAYLOAD['code_dir']

    def listing():
        if not stat.S_ISDIR(check_components(code).st_mode):
            raise Refused('not a directory: %s' % code)
        names, hit = bounded_names(code)
        ctx['code_names'] = names
        return {'state': PRESENT, 'names': names, 'cap_hit': hit}
    item('code', 'listing', listing)
    for name in ctx.get('code_names') or []:
        path = code + '/' + name

        def one(path=path, name=name):
            st = check_components(path)
            if not stat.S_ISREG(st.st_mode):
                return {'name': name, 'state': PRESENT, 'kind': 'dir' if stat.S_ISDIR(st.st_mode) else 'other', 'sha256': None, 'complete': False}
            EXTRA_READ.add(path)
            data, meta = bounded_read(path, PAYLOAD['caps']['code_file'])
            if data is not None:
                send_parts('code_content', name, data)
            return dict(meta, name=name, kind='file')
        item('code', 'file', one)


def s_snapshot(ctx):
    cfg = ctx.get('config') or {}
    db = cfg.get('ledger_path')
    if db != PAYLOAD['ledger_path']:
        emit('snapshot', {'item': 'summary', 'state': NOT_CHECKED, 'reason': 'the config ledger path is not the named one', 'config_ledger_path': db})
        return

    def read():
        l2 = load_l2()
        snapshot, summary = read_snapshot(db, l2)
        metadata = snapshot['tables']['metadata']
        rows = snapshot['tables']['reservations'].values()
        summary.update(state=PRESENT, config_json=metadata.get(json.dumps(['config_json'], ensure_ascii=False, sort_keys=True, separators=(',', ':')), {}).get('value'),
                       budgets=snapshot['tables']['budgets'], active_rows=[r for r in rows if r.get('state') == 'ACTIVE'], held_rows=[r for r in rows if r.get('state') == 'HELD'], db_stat=path_state(db))
        raw = json.dumps(snapshot, sort_keys=True, ensure_ascii=True).encode('ascii')
        summary.update(snapshot_json_bytes=len(raw), content_sent=len(raw) <= PAYLOAD['caps']['snapshot'])
        if summary['content_sent']:
            send_parts('snapshot_content', 'snapshot', raw)
        return summary
    item('snapshot', 'summary', read)


def s_targets(ctx):
    for label, path in sorted(PAYLOAD['new_paths'].items()):
        emit('targets', dict(path_state(path), item=label))
    item('targets', 'free_bytes', lambda: (lambda v: {'state': PRESENT, 'free_bytes': v.f_bavail * v.f_frsize})(os.statvfs(PAYLOAD['project_root'])))


def main():
    ctx = {}
    item('nvidia_smi', 'nvidia-smi', lambda: run_cmd(['nvidia-smi']))
    item('nvidia_smi', 'query-compute-apps', lambda: run_cmd(['nvidia-smi', '--query-compute-apps=pid,process_name,used_memory', '--format=csv']))
    s_identity(ctx)

    def scan():
        res = scan_processes(ProcFS(), os.getpid(), os.geteuid(), PAYLOAD['project_root'], PAYLOAD['target_roots'], PAYLOAD['daemon_argv'], PAYLOAD['watch_names'], PAYLOAD['ledger_dir'])
        ctx['scan'] = {k: list(res[k]) for k in ('ledger_daemons',)}
        return bound_rec_lists(res)
    item(KEEP_SCAN_LABEL, 'scan', scan, scope='this account only')
    for fn in (s_daemon, s_config, s_status, s_code, s_snapshot, s_targets):
        try:
            fn(ctx)
        except Exception as exc:
            emit(fn.__name__, err(exc))
    emit('done', item_errors=dict(ITEM_ERRORS), tool_version=TOOL_VERSION, note='read only; a reading of this one observation; nothing here approves or starts the execution step')


if __name__ == '__main__':
    main()
