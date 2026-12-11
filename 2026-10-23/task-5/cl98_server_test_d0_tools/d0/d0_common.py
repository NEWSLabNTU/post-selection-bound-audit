"""CL v0.98 D0 local core (approval note d91d5584... part two, 366c7006... point 4, prompt e08c56ba... part B; earlier in this list wins).  Uses runner_common_cl98.py (651a0137...) as it is; the T0+T1 files are not changed.
No runner is to be called with --confirmed before its own approval: the first step, the execution step and every server action are unapproved.

Two steps, each one SSH.  Step 1 reads only and stops.  Its judge writes D0_EXECUTE_BINDING.json only when every criterion holds.  Step 2 is generated from that binding: its stdin SHA can only exist after step 1, so the approval of step 2 binds the binding file SHA and the
fixed remote file SHAs, and the runner prints the stdin SHA it derives."""
import base64
import json
import sys
from pathlib import Path

D0 = Path(__file__).resolve().parent
CL98 = D0.parent
sys.path.insert(0, str(CL98))
import runner_common_cl98 as C  # noqa: E402

T5 = CL98.parent
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
LEDGER_DIR = P + '/runtime/cross_stage_scheduler_v1'
PATHS = {'project_root': P, 'python': '/usr/bin/python3', 'ledger_dir': LEDGER_DIR, 'code_dir': P + '/code/task_C_cross_stage_ledger_v1_2', 'config_path': P + '/configs/task_C_cross_stage_ledger_v1_0/production.json', 'socket_path': LEDGER_DIR + '/scheduler.sock',
         'ledger_path': LEDGER_DIR + '/cross_stage_ledger.sqlite3', 'daemon_script_name': 'production_entry.py'}
NEW_PATHS = {'code_dir': P + '/code/task_CL98_ledger_autobot_training', 'config_dir': P + '/configs/task_CL98_ledger_autobot_training', 'new_config': P + '/configs/task_CL98_ledger_autobot_training/production.json', 'd0_dir': LEDGER_DIR + '/d0_cl98', 'backup': LEDGER_DIR + '/d0_cl98/cross_stage_ledger.sqlite3.before_d0'}
LEDGER_NAME = 'cross_stage_ledger.py'
BOUND_LEDGER_SHA = '81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f'
BOUND_LEDGER_REL = '../task-4/task_C_v1_2/code/cross_stage_ledger.py'
L2_REL = 'cl94_ledger_a_entrypoint_rev/rev2/src/ledger_migration_l2.py'
G2_PAYLOAD_REL = 'cl96_g2_preflight_tool/evidence/g2/attempt_01/PAYLOAD.json'
STAGE = 'autobot_training'
STAGE_CAP = 17179869184
FIXED_OVERHEAD = 0  # 18:26 part two: infrastructure, not this stage's fixed output; a training-stage fixed artifact found later is listed and ruled again
CAPS = {'config': 2 << 20, 'code_file': 2 << 20, 'snapshot': 64 << 20, 'database': 4 << 30, 'log': 2 << 20}  # proposed
LIMITS = {'interrupt_wait_seconds': 120, 'restart_wait_seconds': 60, 'poll_seconds': 0.5}  # proposed
PREFLIGHT_SSH_S, EXECUTE_SSH_S = 1800, 1800  # proposed
G2_ACCEPTED_IDENTITY = {'pid': 1510837, 'start_ticks': 690467013}  # valid for G2 attempt_01 only: here it is a refused value
BINDINGS = (('cl98_server_test_d0_tools/APPROVAL_NOTE_CL_v0_98_T0T1_execution.md', 'd91d5584f03a92f4c053e9efd376e15e6167f2f5e8045f3aa871125712420c0e'), ('cl98_server_test_d0_tools/APPROVAL_NOTE_CL_v0_98.md', '366c7006a36c2bf2b4271a9b62e0c7c54a74811e69ecfaae3e5cf09049df4073'),
            ('cl98_server_test_d0_tools/PROMPT_CL_v0_98_server_test_d0_tools_local.md', 'e08c56bac50cd02c570fc64a817350e2b3a0257d4a22975cce6a0448dca658fd'), ('cl98_server_test_d0_tools/RULINGS_2026-10-31_1811_cl98_scope.md', '3479f038e4f3b2f734f839830e75afe9da782d54c22771daad6ede8a8eea6868'),
            ('cl94_ledger_a_entrypoint_rev/APPROVAL_NOTE_CL_v0_94_rev1_supp1.md', '8592e232782e1d23f79a3563f7979ea2e33dc14d41ac2f4d48f58ea5bb6be99f'), ('cl94_ledger_a_entrypoint_rev/APPROVAL_NOTE_CL_v0_94_rev1_supp2.md', '2abd2a320b83f6964bf74e9c3773924542a9568332715d774cb9b247039cb42b'),
            ('cl94_ledger_a_entrypoint_rev/rev2/DELIVERY_MANIFEST_rev2.sha256', 'a1c7d508e5a6f89abf0a2f71f48ceb2eaa8d42d81d4438b5de72f37b209a4b54'), ('cl98_server_test_d0_tools/runner_common_cl98.py', '651a01377a6fa9b584f564a1fcefbcf8d6ce5c83481d07f80c04d11949bf8303'),
            (BOUND_LEDGER_REL, BOUND_LEDGER_SHA), (G2_PAYLOAD_REL, None))
PREFLIGHT_ALLOWED = (("exec(compile(data, 'ledger_migration_l2.py', 'exec'), ns)", 1),)
PREFLIGHT_COUNTS = {'subprocess.Popen(': 1, 'socket.socket(': 1, 'sqlite3.connect(': 1, '.sendall(': 1}
EXECUTE_ALLOWED = (("exec(compile(data, 'ledger_migration_l2.py', 'exec'), ns)", 1), ('os.kill(DAEMON[\'pid\'], SIGINT_NUMBER)', 1), ('os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 1), ("os.open(PAYLOAD['paths']['d0_dir'] + '/execute.jsonl', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1),
                   ('os.open(dst, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 1), ("os.open(paths['d0_dir'] + '/scheduler.stdout', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1), ("os.open(paths['d0_dir'] + '/scheduler.stderr', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1),
                   ("os.mkdir(paths['d0_dir'], 0o755)", 1), ("os.mkdir(paths['code_dir'], 0o755)", 1), ("os.mkdir(paths['config_dir'], 0o755)", 1), ('os.write(fd, data[done:])', 2), ('os.write(fd, block[done:])', 1), ('os.fsync(fd)', 2), ('os.fchmod(fd, mode)', 1), ('os.fchmod(fd, 0o444)', 1),
                   ('os.close(fd)', 2), ('os.close(out_fd)', 1), ('os.close(err_fd)', 1), ('import cross_stage_ledger as L', 1))
EXECUTE_COUNTS = {'subprocess.Popen(': 3, 'socket.socket(': 1, 'sqlite3.connect(': 1, '.sendall(': 1, 'start_new_session=True': 1, 'SIGTERM': 0, 'SIGKILL': 0}


class Joined:
    """The stdin script: library + gate, as one file for runner_common_cl98."""

    def __init__(self, name):
        self.name = name

    def read_bytes(self):
        return (D0 / 'remote_lib_d0.py').read_bytes() + (D0 / self.name).read_bytes()


def patch_ledger(source):
    """L1: the one line that admits the new stage.  Everything else of the bound file stays byte for byte."""
    old = b'            "autobot_h5": 1_100_000_000_000,\n'
    new = old + b'            "autobot_training": 17_179_869_184,\n'
    crlf = source.count(old.replace(b'\n', b'\r\n'))
    if crlf:
        old, new = old.replace(b'\n', b'\r\n'), new.replace(b'\n', b'\r\n')
    if source.count(old) != 1:
        raise ValueError('the line to extend is not there exactly once')
    return source.replace(old, new)


def l2_payload(root):
    data = (root / L2_REL).read_bytes()
    return {'b64': base64.b64encode(data).decode('ascii'), 'sha256': C.sha(data)}


def g2_fields(root):
    fields = json.loads((root / G2_PAYLOAD_REL).read_bytes().decode('utf-8'))['payload_fields']
    return {'daemon_argv': fields['ledger_daemon_argv'], 'target_roots': fields['target_roots'], 'watch_names': fields['watch_names']}


def base_payload(root, script_sha, paths=None, g2=None, account=C.ACCOUNT, hostname=C.HOSTNAME):
    paths = paths or PATHS
    g2 = g2 or g2_fields(root)
    return {'tool_version': C.TOOL_VERSION, 'account': account, 'hostname': hostname, 'python': paths['python'], 'project_root': paths['project_root'], 'ledger_dir': paths['ledger_dir'], 'code_dir': paths['code_dir'], 'config_path': paths['config_path'], 'socket_path': paths['socket_path'],
            'ledger_path': paths['ledger_path'], 'read_files': [paths['config_path']], 'daemon_argv': g2['daemon_argv'], 'target_roots': g2['target_roots'], 'watch_names': g2['watch_names'], 'g2_accepted_identity': dict(G2_ACCEPTED_IDENTITY), 'caps': dict(CAPS), 'limits': dict(LIMITS),
            'fixed_overhead_bytes': FIXED_OVERHEAD, 'remote_script_sha256': script_sha, 'l2': l2_payload(root)}


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def planned_config(raw_config_bytes, old_config_json, fixed=FIXED_OVERHEAD):
    """L3 and the new identity, mechanically: one budget added to the running config, nothing else; the identity is what cross_stage_ledger._config_identity will compute, and the step-2 dry load checks that on the server."""
    raw = json.loads(raw_config_bytes.decode('utf-8'))
    if STAGE in raw['budgets']:
        raise ValueError('the stage is already in the config')
    raw['budgets'][STAGE] = {'cap_bytes': STAGE_CAP, 'fixed_overhead_bytes': fixed}
    new_bytes = (json.dumps(raw, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
    identity = json.loads(old_config_json)
    identity['budgets'][STAGE] = {'cap_bytes': STAGE_CAP, 'fixed_overhead_bytes': fixed}
    return new_bytes, canonical(identity)


def join_parts(rows, section):
    parts, total = {}, {}
    for r in rows:
        if r.get('section') == section:
            parts.setdefault(r['item'], {})[r['part']] = r['b64']
            total[r['item']] = r['parts']
    return {k: b''.join(base64.b64decode(v[i]) for i in range(total[k])) for k, v in parts.items() if set(v) == set(range(total[k]))}


def judge_preflight(rows, payload, result, ev, adir, bound_ledger_sha=BOUND_LEDGER_SHA, new_paths=None):
    """Step 1, local: every criterion True / False / None; None is never a pass.  The binding for step 2 exists only if every criterion is True, or None under the structural own-session rule, and it adds nothing the rows did not show."""
    new_paths = new_paths or NEW_PATHS
    crit = {}

    def c(name, ok, **detail):
        crit[name] = dict(ok=ok, **detail)

    ident = C.one(rows, 'identity_time', 'identity')
    c('nvidia_smi_first', rows[0].get('section') == 'nvidia_smi' if rows else None)
    c('account_and_host', None if not ident or 'error' in ident else (ident.get('user'), ident.get('hostname')) == (payload['account'], payload['hostname']), user=ident.get('user'), host=ident.get('hostname'))
    boot = C.one(rows, 'identity_time', 'boot_id').get('text')
    c('boot_id_read', True if boot else None)
    matches = C.one(rows, 'daemon', 'matches').get('count')
    c('exactly_one_daemon', None if matches is None else matches == 1, count=matches)
    d = C.one(rows, 'daemon', 'identity')
    uids, argv = d.get('uids'), d.get('argv')
    c('daemon_identity_complete', None if not d else type(d.get('pid')) is int and type(d.get('start_ticks')) is int and isinstance(d.get('cwd'), str) and isinstance(d.get('exe'), str) and argv == payload['daemon_argv'], pid=d.get('pid'), cwd=d.get('cwd'), exe=d.get('exe'), argv=argv)
    c('daemon_uids_this_account', None if not uids or not ident else uids == [ident.get('uid')] * 4, uids=uids)
    masks = C.one(rows, 'daemon', 'signal_masks')
    c('daemon_acts_on_interrupt', None if not masks or 'interrupt_ignored' not in masks else (not masks['interrupt_ignored'] and not masks['interrupt_blocked'] and masks['interrupt_caught']), masks={k: masks.get(k) for k in ('SigIgn', 'SigCgt', 'SigBlk', 'interrupt_ignored', 'interrupt_caught', 'interrupt_blocked')},
      note='a process started with the interrupt ignored would not stop on the planned signal')
    fd = d.get('fd_targets') or []
    c('daemon_holds_the_named_database', None if not d else payload['ledger_path'] in fd, fd_targets=fd)
    config_row = C.one(rows, 'config', 'file')
    config_bytes = join_parts(rows, 'config_content').get('config')
    c('config_read', None if config_bytes is None else C.sha(config_bytes) == config_row.get('sha256'), sha256=config_row.get('sha256'), state=config_row.get('state'))
    raw = json.loads(config_bytes.decode('utf-8')) if config_bytes else {}
    c('config_names_the_paths', None if not raw else raw.get('ledger_path') == payload['ledger_path'] and (raw.get('endpoint') or {}) == {'kind': 'unix', 'path': payload['socket_path']} and raw.get('project_root') == payload['project_root'])
    sock = C.one(rows, 'status', 'socket')
    c('socket_present', None if not sock else sock.get('kind') == 'socket', state=sock.get('state'), kind=sock.get('kind'))
    status = C.one(rows, 'status', 'status')
    known = status.get('state') == 'present'
    c('status_read', True if known else None, state=status.get('state'), error=status.get('error'))
    c('no_active_reservation', None if not known else status.get('active_rows') == [], active=status.get('active_rows'))
    listing = C.one(rows, 'code', 'listing')
    code_rows = {r.get('name'): r for r in rows if r.get('section') == 'code' and r.get('item') == 'file'}
    code_ok = bool(listing.get('names')) and listing.get('cap_hit') is False and set(code_rows) == set(listing['names']) and all(r.get('kind') == 'file' and r.get('complete') is True for r in code_rows.values())
    c('code_directory_flat_and_read', None if not listing else code_ok, names=listing.get('names'), other=[n for n, r in code_rows.items() if r.get('kind') != 'file'])
    ledger_row = code_rows.get(LEDGER_NAME) or {}
    c('ledger_file_is_the_bound_one', None if not ledger_row.get('sha256') else ledger_row['sha256'] == bound_ledger_sha, sha256=ledger_row.get('sha256'), note='the file SHA; what the running process has in memory is not read')
    entry_row = code_rows.get(Path(payload['daemon_argv'][2]).name) or {}
    start_ns = C.one(rows, 'identity_time', 'identity').get('time_ns')
    c('daemon_script_is_in_the_named_directory', None if not argv else Path(argv[2]).parent.as_posix() == payload['code_dir'] and bool(entry_row.get('sha256')), script=argv[2] if argv else None, sha256=entry_row.get('sha256'))
    c('daemon_config_argument_is_the_named_one', None if not argv else payload['config_path'] in argv)
    snap = C.one(rows, 'snapshot', 'summary')
    snap_known = snap.get('state') == 'present'
    c('snapshot_read', True if snap_known else None, state=snap.get('state'), error=snap.get('error'), view=snap.get('view'))
    c('snapshot_no_active', None if not snap_known else snap.get('active_rows') == [], active=snap.get('active_rows'), view=snap.get('view'), note='when the view is unconfirmed, the status reading above is what counts')
    budgets = snap.get('budgets') or {}
    c('stage_not_yet_in_budgets', None if not snap_known else not any(STAGE in k for k in budgets), budgets=sorted(budgets))
    c('snapshot_held_fits_status', None if not (snap_known and known) else {r['token'] for r in snap.get('held_rows') or []} == {r['token'] for r in status.get('held_rows') or []} or snap.get('view') != 'confirmed', view=snap.get('view'))
    db_size = (snap.get('db_stat') or {}).get('size')
    c('database_under_the_copy_limit', None if type(db_size) is not int else db_size <= payload['caps']['database'], size=db_size, cap=payload['caps']['database'])
    targets = {r.get('item'): r for r in rows if r.get('section') == 'targets'}
    for label in sorted(payload['new_paths']):
        c('new_path_absent_' + label, None if label not in targets or targets[label].get('state') not in ('confirmed_absent', 'present') else targets[label].get('state') == 'confirmed_absent', path=targets.get(label, {}).get('path'))
    scan = C.one(rows, 'process_scan', 'scan')
    daemon_pid = d.get('pid')
    refs = [r for r in scan.get('driver_rule_references') or [] if r.get('pid') != daemon_pid]
    cov = scan.get('coverage') or {}
    gap_accepted = None
    if not scan or 'error' in scan:
        client_rule = None
    elif refs:
        client_rule = False
    elif cov.get('complete_in_scope') is True and scan.get('complete') is True:
        client_rule = True
    else:
        client_rule = None
        ns = _lib_namespace(payload)
        gap = ns['own_session_gap'](dict(scan, driver_rule_references=refs), ident.get('pid'), ident.get('euid'), payload['account'], payload['g2_accepted_identity'])
        gap_accepted = gap
    c('no_other_process_refers_to_the_ledger_directory', client_rule, references=refs, gaps=cov.get('gaps'), out_of_scope=cov.get('out_of_scope_other_accounts'), note='this account only; a client connected through the socket shows no path and is not seen here')
    c('scan_rules', scan.get('ok') if scan and 'error' not in scan else None, stop_reasons=scan.get('stop_reasons'), companion=[(r.get('pid'), r.get('exempt')) for r in scan.get('user_manager_companion') or []])
    c('no_h5_scope', None if not scan or 'error' in scan else not scan.get('h5_scope_processes'), rows=scan.get('h5_scope_processes'))
    false = sorted(k for k, v in crit.items() if v['ok'] is False)
    unknown = sorted(k for k, v in crit.items() if v['ok'] is None)
    allowed = {}
    if gap_accepted is not None and gap_accepted.get('accepted'):
        allowed['no_other_process_refers_to_the_ledger_directory'] = gap_accepted['identity']
    not_covered = [u for u in unknown if u not in allowed]
    verdict = {'gate': 'd0_preflight', 'tool_original': {'overall': 'STOP' if false else 'UNKNOWN_PRESENT' if unknown else 'ALL_CRITERIA_TRUE', 'false': false, 'unknown': unknown}, 'own_session_sshd_gap': gap_accepted, 'unknown_covered': allowed, 'unknown_not_covered': not_covered, 'criteria': crit,
               'status_summary': {k: status.get(k) for k in ('state_counts', 'reservation_rows', 'stages', 'held_rows', 'inflight_unwritten_bytes', 'current_free_bytes', 'reservations_sha256')}, 'snapshot': {k: snap.get(k) for k in ('view', 'sides_before', 'sides_after', 'sha256', 'row_counts', 'snapshot_json_bytes', 'content_sent', 'db_stat')}, 'free_bytes': targets.get('free_bytes', {}).get('free_bytes'),
               'daemon': {k: d.get(k) for k in ('pid', 'start_ticks', 'uids', 'argv', 'cwd', 'exe', 'root', 'cgroup', 'stat')}, 'remote_completion_unknown': result['remote_completion_unknown'], 'scope': 'a reading of this one observation; approves no stop, migration or restart; the execution step reads everything again'}
    files = adir / 'files'
    files.mkdir(exist_ok=True)
    if config_bytes:
        (files / 'production.json').write_bytes(config_bytes)
    snapshot_data = join_parts(rows, 'snapshot_content').get('snapshot')
    if snapshot_data:
        (files / 'logical_snapshot.json').write_bytes(snapshot_data)
    contents = join_parts(rows, 'code_content')
    (files / 'code').mkdir(exist_ok=True)
    for name, data in contents.items():
        (files / 'code' / name).write_bytes(data)
    fine = result['exit_code'] == 0 and not result['remote_completion_unknown'] and not false and not not_covered
    code = 1 if result['exit_code'] != 0 or result['remote_completion_unknown'] else 0 if fine else 6
    binding = None
    if fine:
        new_bytes, new_identity = planned_config(config_bytes, snap['config_json'])
        binding = {'schema': 'cl98-d0-execute-binding-v1', 'boot_id': boot, 'daemon': {k: d[k] for k in ('pid', 'start_ticks', 'uids', 'argv', 'cwd', 'exe', 'cgroup')}, 'config_sha256': C.sha(config_bytes), 'code_files': {n: r['sha256'] for n, r in sorted(code_rows.items())},
                   'old_config_json': snap['config_json'], 'new_config_json': new_identity, 'new_config_b64': base64.b64encode(new_bytes).decode('ascii'), 'new_config_sha256': C.sha(new_bytes),
                   'status': {k: status.get(k) for k in ('schema', 'stages', 'inflight_unwritten_bytes', 'reserve_free_bytes', 'state_counts', 'reservation_rows', 'active_rows', 'held_rows', 'reservations_sha256')}, 'snapshot': {k: snap.get(k) for k in ('view', 'sha256', 'row_counts')}, 'preflight_payload_sha256': ident.get('payload_sha256')}
        raw_binding = (json.dumps(binding, sort_keys=True, ensure_ascii=False, indent=1) + '\n').encode('utf-8')
        (adir / 'D0_EXECUTE_BINDING.json').write_bytes(raw_binding)
        verdict['binding_sha256'] = C.sha(raw_binding)
    verdict['summary'] = {'exit': code, 'overall': verdict['tool_original']['overall'], 'false': false, 'unknown_not_covered': not_covered, 'binding_sha256': verdict.get('binding_sha256'), 'state_counts': status.get('state_counts'), 'held_tokens': [r.get('token') for r in status.get('held_rows') or []], 'interrupt': crit['daemon_acts_on_interrupt']['masks']}
    return verdict, code


def _lib_namespace(payload):
    """The same own_session_gap the remote side runs, from the same library file."""
    ns = {'__name__': 'd0_lib', 'PAYLOAD_B64': base64.b64encode(json.dumps({'tool_version': 'judge'}).encode()).decode()}
    exec(compile((D0 / 'remote_lib_d0.py').read_bytes(), 'remote_lib_d0', 'exec'), ns)
    return ns


def execute_payload(root, binding, script_sha, paths=None, new_paths=None, g2=None, account=C.ACCOUNT, hostname=C.HOSTNAME):
    """Step 2: the bound values only.  The new argv is the old one with the two paths replaced."""
    paths, new_paths = paths or PATHS, new_paths or NEW_PATHS
    payload = base_payload(root, script_sha, paths, g2, account, hostname)
    source = (root / BOUND_LEDGER_REL).read_bytes()
    if C.sha(source) != BOUND_LEDGER_SHA:
        raise ValueError('the local bound ledger differs')
    patched = patch_ledger(source)
    old_argv = binding['daemon']['argv']
    new_argv = [(new_paths['code_dir'] + a[len(paths['code_dir']):]) if a.startswith(paths['code_dir'] + '/') else new_paths['new_config'] if a == paths['config_path'] else a for a in old_argv]
    payload.update(binding=binding, paths=dict(new_paths), new_daemon_argv=new_argv, patched_ledger={'name': LEDGER_NAME, 'b64': base64.b64encode(patched).decode('ascii'), 'sha256': C.sha(patched)})
    return payload


def judge_execute(rows, payload, result, ev, adir):
    done = result.get('done') or {}
    restart = [r for r in rows if r.get('section') == 'restart']
    verdict = {'gate': 'd0_execute', 'completed': done.get('completed'), 'stage': done.get('stage'), 'interrupt_sent': done.get('interrupt_sent'), 'reason': done.get('reason'), 'recheck': [r for r in rows if r.get('section') == 'recheck' and r.get('item') in ('daemon', 'status')],
               'interrupt_result': C.one(rows, 'interrupt_result'), 'backup': C.one(rows, 'backup'), 'migrate': [r for r in rows if r.get('section') == 'migrate'], 'read_back': C.one(rows, 'read_back'), 'restore': C.one(rows, 'restore'), 'restart': restart, 'new_daemon': done.get('new_daemon'),
               'remote_completion_unknown': result['remote_completion_unknown'], 'scope': 'what happened in this one run; the ledger having the new stage approves no test or training'}
    interrupt_seen = any(r.get('section') == 'interrupt' for r in rows)
    if result['exit_code'] != 0 or result['remote_completion_unknown']:
        code = 1
    elif done.get('completed') is True:
        code = 0
    elif interrupt_seen or done.get('interrupt_sent'):
        code = 7
    else:
        code = 6
    verdict['service_state_note'] = 'the service may be down: the interrupt row was sent' if interrupt_seen and done.get('completed') is not True else 'service not touched by this tool' if not interrupt_seen and code == 6 else None
    verdict['summary'] = {'exit': code, 'completed': done.get('completed'), 'stage': done.get('stage'), 'interrupt_sent': interrupt_seen, 'reason': done.get('reason'), 'new_daemon': done.get('new_daemon')}
    return verdict, code
