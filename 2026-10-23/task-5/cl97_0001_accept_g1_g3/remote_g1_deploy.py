
# ================================================================ CL v0.97 G1: deploy one config file (follows remote_lib_cl97.py on stdin)
# Order: nvidia-smi, identity and clock; checks before the write; one exclusive create (mode 0600 while writing, 0444 at the end); checks after the write;
# load_config of the deployed path in a child process.  A failed check before the write: nothing is written.  A failed write or check after it: report and
# stop; nothing is overwritten, removed or repaired, what was written stays and is registered.  The only file written is DEPLOYED['path'].
LOAD_CONFIG_SRC = ("import json, sys\n"
                   "sys.path.insert(0, sys.argv[1])\n"
                   "import serial_driver as S\n"
                   "cfg = S.load_config(sys.argv[2], sys.argv[3])\n"
                   "print(json.dumps({'loaded': True, 'schema': cfg.get('schema'), 'acceptance_batch_ids': [a.get('batch_id') for a in cfg['acceptance']], 'python': sys.version}))\n")
CONFIG_BYTES = base64.b64decode(PAYLOAD['config_b64'])
LOAD_CAP = 256 * KIB


def g1_identity_problems():
    out = identity_problems()
    if sha(CONFIG_BYTES) != DEPLOYED['sha256'] or len(CONFIG_BYTES) != DEPLOYED['bytes']:
        out.append('config bytes in the payload differ from the adopted SHA or size')
    return out


def s_target_absent(ctx):
    def fn():
        try:
            return path_state(DEPLOYED['path'], 'file')
        except FileNotFoundError as exc:
            return dict(err(exc), path=DEPLOYED['path'], exists=False)
    item('target_before', 'target', fn)


def s_base_config_read(ctx):
    def read():
        data, meta = safe_capped(CONFIG['path'], CONFIG_CAP)
        meta.pop('text', None)
        meta.update(bound_sha256=CONFIG['sha256'], equal_to_bound=meta['sha256_whole_file'] == CONFIG['sha256'])
        return meta
    item('base_config', 'server_config', read)


def judge_before_write(ctx):
    rows = ROWS
    c = Crit()
    ident = one(rows, 'identity_time', 'identity')
    c('nvidia_smi_first', rows[0].get('section') == 'nvidia_smi' if rows else None)
    c('account_and_host', None if not ident or 'error' in ident else (ident.get('user'), ident.get('hostname')) == (PAYLOAD['account'], PAYLOAD['hostname']), user=ident.get('user'), host=ident.get('hostname'))
    c('payload_identity', not g1_identity_problems(), problems=g1_identity_problems())
    t = one(rows, 'target_before', 'target')
    c('target_absent', True if t.get('state') == ABSENT else False if t.get('state') == PRESENT else None, state=t.get('state'))
    b = one(rows, 'base_config', 'server_config')
    c('base_config_sha_equal', b.get('equal_to_bound'), sha256=b.get('sha256_whole_file'), state=b.get('state'))
    code_criteria(rows, c)
    acceptance_criteria(rows, c)
    gaps = process_criteria(rows, c, ('process_scan',))
    tree = one(rows, 'tree_before', 'tree_state')
    c('out_tree_readable', True if tree.get('complete') is True else None, state=tree.get('state'), note='the value is only compared before and after the write here')
    return three_columns(c, own_gap_allowed(gaps)), gaps


def create_exclusive(path, data, stage):
    """O_CREAT | O_EXCL | O_WRONLY, 0600 while writing, then fsync, fchmod 0444, close.  Any failure is reported in stage and raised; nothing is removed."""
    stage['step'] = 'open'
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    try:
        stage['step'] = 'write'
        done = 0
        while done < len(data):
            done += os.write(fd, data[done:])
            stage['bytes_written'] = done
        stage['step'] = 'fsync'
        os.fsync(fd)
        stage['step'] = 'fchmod'
        os.fchmod(fd, 0o444)
    finally:
        stage['close_after'] = stage['step']
        os.close(fd)
    stage['step'] = 'closed'


def s_after_write(ctx):
    S = 'after_write'

    def target():
        s = check_components(DEPLOYED['path'])  # lstat every component; a link is refused
        out = {'state': PRESENT, 'path': DEPLOYED['path'], 'regular': stat.S_ISREG(s.st_mode), 'not_link': True, 'mode': oct(s.st_mode), 'size': s.st_size,
               'mode_is_0444': s.st_mode == stat.S_IFREG | 0o444, 'size_equal': s.st_size == DEPLOYED['bytes']}
        res = safe_sha(DEPLOYED['path'], max(CONFIG_CAP, DEPLOYED['bytes']))
        out.update(sha256=res['sha256'], sha_equal=res['sha256'] == DEPLOYED['sha256'], sha_state=res['sha_state'])
        out['all_ok'] = out['regular'] and out['mode_is_0444'] and out['size_equal'] and out['sha_equal']
        return out
    ctx['after_target'] = item(S, 'target', target)


def s_load_config(ctx):
    """The bound interpreter, -B -I, in a child process with cwd = the control dir; its arguments name the code dir and the deployed config, never the product."""
    def fn():
        argv = [PAYLOAD['python'], '-B', '-I', '-c', LOAD_CONFIG_SRC, PAYLOAD['code_dir'], DEPLOYED['path'], DEPLOYED['sha256']]
        proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, close_fds=True, cwd=CONTROL)
        out, error = proc.communicate()
        return {'argv_tail': argv[5:], 'returncode': proc.returncode, 'stdout': out[:LOAD_CAP].decode('utf-8', 'replace'), 'stdout_bytes': len(out),
                'stderr': error[-LOAD_CAP:].decode('utf-8', 'replace'), 'stderr_bytes': len(error), 'cap_hit': len(out) > LOAD_CAP or len(error) > LOAD_CAP}
    ctx['load_config'] = item('load_config', 'deployed_path', fn)


def main():
    ctx = {'identity_problems': []}
    for fn in (s_nvidia_smi, s_binding, s_identity_time):
        fn(ctx)
    problems = g1_identity_problems()
    if problems:
        emit('done', deployed=False, reason='payload identity', problems=problems, tool_version=TOOL_VERSION)
        return
    s_target_absent(ctx)
    s_base_config_read(ctx)
    item('tree_before', 'tree_state', lambda: tree_state(OUT))
    s_code_files(ctx)
    s_acceptance(ctx)
    item('process_scan', 'scan', lambda: bound_rec_lists(scan_processes(ProcFS(), os.getpid(), os.geteuid(), PAYLOAD['project_root'], PAYLOAD['target_roots'], PAYLOAD['ledger_daemon_argv'], PAYLOAD['watch_names'], OUT)), scope='this account only')
    columns, gaps = judge_before_write(ctx)
    emit('write_decision', **columns, own_session_sshd_gaps=gaps, own_session_sshd_gap_accepted=[g['identity'] for g in gaps if g['accepted']], risk_note='a gap accepted stays unknown; it is registered, not closed')
    if not columns['allowed_to_continue']:
        emit('done', deployed=False, reason='check before the write', tool_version=TOOL_VERSION)
        return
    stage = {'path': DEPLOYED['path'], 'bytes_written': 0}
    try:
        create_exclusive(DEPLOYED['path'], CONFIG_BYTES, stage)
    except Exception as exc:
        emit('write', err(exc), written=False, stage=stage, note='not overwritten, not removed, not repaired')
        emit('done', deployed=False, reason='write failed', tool_version=TOOL_VERSION)
        return
    emit('write', written=True, stage=stage)
    s_after_write(ctx)
    item('tree_after', 'tree_state', lambda: tree_state(OUT))
    before = one(ROWS, 'code_files', 'code_dir_listing').get('listing')
    code_rows = find_rows(ROWS, 'code_files', 'named_sha')
    code_before = [(r.get('rel'), r.get('sha256'), r.get('mode')) for r in code_rows]
    ROWS[:] = [r for r in ROWS if r.get('section') != 'code_files']
    s_code_files(ctx)
    after = one(ROWS, 'code_files', 'code_dir_listing').get('listing')
    code_after = [(r.get('rel'), r.get('sha256'), r.get('mode')) for r in find_rows(ROWS, 'code_files', 'named_sha')]
    t0, t1 = one(ROWS, 'tree_before', 'tree_state'), one(ROWS, 'tree_after', 'tree_state')
    unchanged = {'code_listing_unchanged': before is not None and before == after, 'code_sha_mode_unchanged': bool(code_before) and code_before == code_after,
                 'out_tree_unchanged': t0.get('complete') is True and t1.get('complete') is True and t0.get('tree') == t1.get('tree') and t0.get('rows') == t1.get('rows')}
    target_ok = bool(ctx.get('after_target')) and ctx['after_target'].get('all_ok') is True
    emit('after_write_summary', target_ok=target_ok, **unchanged)
    if not target_ok or not all(unchanged.values()):
        emit('done', deployed=False, reason='check after the write failed; the file stays as it is', load_config_run=False, tool_version=TOOL_VERSION)
        return
    s_load_config(ctx)
    lc = ctx.get('load_config') or {}
    emit('done', deployed=True, load_config_returncode=lc.get('returncode'), load_config_ok=lc.get('returncode') == 0, tool_version=TOOL_VERSION,
         note='the deployed file is a config adoption step; it is not an acceptance of any product')


if __name__ == '__main__':
    main()
