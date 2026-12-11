"""CL v0.83.3: unit tests of scan_processes (remote_c2_v4_1.py v0.83.3) against a fake /proc.

Derived from the v0.83.2 file (tests_v0832/test_proc_scan.py, unchanged copy kept): its 42 cases with one fixture
change and no changed expectation, plus the D-k cases (prompt §2, approval note 21:33 items 2 and 4).
  * FakeFS answers exe_stat() (stat of the running file of /proc/<pid>/exe) from the table key `exe_stat`; the
    baseline user manager's running file is owned by root (st_uid 0);
  * D-k: the stage B server values, the four allowed exe strings, the suffix and path variants, the owner, a failed
    stat, the other conditions under the deleted form, visible references; each stop case changes one thing.
CL v0.83.2:

Derived from the v0.83.1 file (tests_v0831/test_proc_scan.py, unchanged copy kept): the same 20 cases, with two
fixture changes and one changed expectation, plus the (sd-pam) cases of prompt §2 / approval note item 1.
  * baseline user manager 1722553 now has the shape of a real one: exe /usr/lib/systemd/systemd (v0.83.1 fixture: the
    placeholder /usr/bin/systemd), cmdline /lib/systemd/systemd --user, PPID 1, cgroup
    /user.slice/user-<uid>.slice/user@<uid>.service/init.scope; FakeFS answers cgroup();
  * changed expectation (the only one): `sd_pam_of_this_account_unreadable_stops` (v0.83.1: stop) becomes
    `sd_pam_companion_of_real_user_manager_exempt` (pass, recorded) -- the approved exception.
Every new stop case changes one condition of the real-user-manager fixture."""
import base64
import copy
import hashlib
import json
import sys
import traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
sys.dont_write_bytecode = True

ns = {'PAYLOAD_B64': base64.b64encode(b'{}').decode(), '__name__': 'remote_c2_v4_1'}
exec(compile((TOOLS / 'remote_c2_v4_1.py').read_text(encoding='utf-8'), 'remote_c2_v4_1.py', 'exec'), ns)
scan_processes = ns['scan_processes']

P = '/mnt/disk1/thsxw/unitraj_av2_v1'
U = 1000090
DEV = P + '/data/h5/dev-v1-autobot-full'
TARGETS = [P + '/data/h5', P + '/runtime/task_CL75_h5_serial', P + '/code/task_CL83_h5_serial_v4_1',
           P + '/code/task_CL75_h5_serial_v4', P + '/code/task_CL76_supplement_v1', P + '/isolation']
DAEMON = ['/usr/bin/python3', '-B', P + '/code/task_C_cross_stage_ledger_v1_2/production_entry.py', '--config',
          P + '/configs/task_C_cross_stage_ledger_v1_0/production.json', 'serve']
WATCH = ['serial_driver.py', 'supervisor.py', 'run_full_autobot_h5.py', 'expected_set.py', 'verify_full_h5.py',
         'dev_filter_confirm.py', 'supplement_committed.py', 'd_parent.py', 'run_dynamic_autobot_sample.py',
         'corrected_target_gate.py', 'production_entry.py']
PY = P + '/env/miniforge3/envs/unitraj_cu128/bin/python'
SELF = 2003
DENIED, GONE = PermissionError(13, 'Permission denied'), FileNotFoundError(2, 'No such file')
UM = 1722553
UM_CG = '0::/user.slice/user-%d.slice/user@%d.service/init.scope\n' % (U, U)
SESSION_CG = '0::/user.slice/user-%d.slice/session-7.scope\n' % U


def proc(comm, ppid, start, uid, cmdline, exe=None, cwd='/', root='/', fd=None, state='S', real=None, cgroup=SESSION_CG):
    return {'comm': comm, 'ppid': ppid, 'start': start, 'uids': [uid if real is None else real, uid, uid, uid], 'state': state,
            'cmdline': cmdline, 'exe': exe if exe is not None else ('/usr/bin/' + comm), 'cwd': cwd, 'root': root,
            'fd': fd if fd is not None else {'0': '/dev/null', '1': 'pipe:[1]', '2': 'pipe:[2]'}, 'cgroup': cgroup}


def unreadable(p, items=('exe', 'cwd', 'root', 'fd')):
    for k in items:
        p[k] = DENIED
    return p


def exe_stat(uid=0, nlink=1, ino=2621530, dev=2049, size=1744592, mode=0o100755):
    return {'st_uid': uid, 'st_nlink': nlink, 'st_ino': ino, 'st_dev': dev, 'st_size': size, 'st_mode': mode}


def user_manager(**kw):
    p = proc('systemd', 1, 700, U, ['/lib/systemd/systemd', '--user'], exe='/usr/lib/systemd/systemd', cwd='/', cgroup=UM_CG)
    p['exe_stat'] = exe_stat()
    p.update(kw)
    return p


def sdpam(pid=1722555, ppid=UM, start=701, **kw):
    p = unreadable(proc('(sd-pam)', ppid, start, U, ['(sd-pam)'], cgroup=UM_CG), ('exe', 'cwd', 'fd'))
    p.update(kw)
    return {pid: p}


def baseline():
    return {
        1: unreadable(proc('systemd', 0, 1, 0, ['/sbin/init'], cgroup='0::/init.scope\n')),
        2: unreadable(proc('kthreadd', 0, 1, 0, []), ('exe',)),
        500: unreadable(proc('sshd', 1, 50, 0, ['sshd: /usr/sbin/sshd -D [listener] 0 of 10-100 startups'])),
        893054: proc('python3', 1, 600, U, DAEMON, exe='/usr/bin/python3.10', cwd='/home/thsxw',
                     fd={'0': '/dev/null', '3': P + '/runtime/cross_stage_scheduler_v1/ledger.sqlite3',
                         '4': P + '/runtime/cross_stage_scheduler_v1/ledger.sqlite3-wal', '5': 'socket:[77]'}),
        UM: user_manager(),
        2000: unreadable(proc('sshd', 500, 100, 0, ['sshd: thsxw [priv]'])),
        2001: unreadable(proc('sshd', 2000, 101, U, ['sshd: thsxw@notty'])),          # non-dumpable session process
        2002: proc('sh', 2001, 102, U, ['sh', '-c', PY + ' -B -I -'], exe='/usr/bin/dash', cwd='/home/thsxw'),
        SELF: proc('python', 2002, 103, U, [PY, '-B', '-I', '-'], exe=PY, cwd='/home/thsxw'),
        3000: unreadable(proc('bash', 1, 400, 1001, ['-bash'])),                       # another user
        3001: unreadable(proc('kworker/3:1', 2, 5, 0, []), ('exe',)),
    }


class FakeFS:
    """restart: start ticks change from the 2nd stat on (PID reuse within the item reads); restart_after {pid: n}:
    from the (n+1)-th stat on (after the item reads, i.e. at the end-of-scan re-check); reparent_after {pid: (n, ppid)}."""

    def __init__(self, table, vanish=(), restart=(), restart_after=None, reparent_after=None):
        self.t, self.vanish, self.restart, self.reads = table, set(vanish), set(restart), {}
        self.restart_after, self.reparent_after = dict(restart_after or {}), dict(reparent_after or {})

    def pids(self):
        return sorted(self.t)

    def stat(self, pid):
        if pid not in self.t:
            return None
        self.reads[pid] = self.reads.get(pid, 0) + 1
        n = self.reads[pid]
        if pid in self.vanish and n > 1:
            return None
        p = self.t[pid]
        moved = (pid in self.restart and n > 1) or (pid in self.restart_after and n > self.restart_after[pid])
        ppid = p['ppid']
        if pid in self.reparent_after and n > self.reparent_after[pid][0]:
            ppid = self.reparent_after[pid][1]
        return {'comm': p['comm'], 'state': p['state'], 'ppid': ppid, 'pgid': pid, 'sid': pid, 'start_ticks': p['start'] + (1000 if moved else 0)}

    def uids(self, pid):
        return list(self.t[pid]['uids']) if pid in self.t else None

    def _get(self, pid, key):
        v = self.t[pid][key]
        if isinstance(v, BaseException):
            raise v
        return copy.deepcopy(v)

    def cmdline(self, pid):
        return self._get(pid, 'cmdline')

    def link(self, pid, name):
        return self._get(pid, name)

    def fds(self, pid):
        return self._get(pid, 'fd')

    def cgroup(self, pid):
        return self._get(pid, 'cgroup')

    def exe_stat(self, pid):  # v0.83.3: what os.stat (following the link) of /proc/<pid>/exe gives
        if 'exe_stat' not in self.t.get(pid, {}):
            raise FileNotFoundError(2, 'No such file')
        return self._get(pid, 'exe_stat')


def run(table, **kw):
    return scan_processes(FakeFS(table, **kw), SELF, U, P, TARGETS, DAEMON, WATCH)


RESULTS, DETAILS = {}, {}


def case(name, table, want_ok, check=None, **kw):
    try:
        r = run(table, **kw)
        assert r['ok'] is want_ok, (r['ok'], r['stop_reasons'], [(c['pid'], c['failed']) for c in r['user_manager_companion']])
        if check:
            assert check(r) is not False, {k: r[k] for k in ('stop_reasons', 'project_processes', 'references', 'unreadable_same_account',
                                                             'exited_during_scan', 'user_manager_companion', 'own_session_confirmation')}
        RESULTS[name] = 'PASS'
        DETAILS[name] = {'ok': r['ok'], 'stop_reasons': r['stop_reasons'], 'confirmation': r['own_session_confirmation'],
                         'own_session': [p['pid'] for p in r['own_session']],
                         'flagged': {k: [p['pid'] for p in r[k]] for k in ('project_processes', 'references', 'unreadable_same_account',
                                                                            'exited_during_scan', 'blind_spots_other_users',
                                                                            'real_uid_own_but_privileged', 'ledger_daemons')},
                         'sd_pam': [{k: c.get(k) for k in ('pid', 'exempt', 'only_one', 'failed', 'unreadable', 'history_comparison',
                                                           'parent', 'child_cgroup', 'cgroup_errors')} for c in r['user_manager_companion']]}
    except Exception as exc:
        RESULTS[name] = 'FAIL: %r %s' % (exc, traceback.format_exc()[-900:])


def with_(extra=None, drop=(), edit=None):
    t = baseline()
    for pid in drop:
        t.pop(pid)
    t.update(extra or {})
    if edit:
        edit(t)
    return t


def pids(r, key):
    return [p['pid'] for p in r[key]]


def companion(r):
    return r['user_manager_companion']


def failed_one(r, cond, pid=1722555):
    c = next(c for c in companion(r) if c['pid'] == pid)
    return c['exempt'] is False and cond in c['failed'] and pid in pids(r, 'unreadable_same_account')


DELETED = '/usr/lib/systemd/systemd (deleted)'
ALLOWED = ('/usr/lib/systemd/systemd', '/lib/systemd/systemd', '/usr/lib/systemd/systemd (deleted)', '/lib/systemd/systemd (deleted)')
SERVER_CHILD, SERVER_UM = 1722555, 1722553


def server_table(exe=DELETED, st=None, um=None, child=None):
    """The stage B scan values (STAGE_B_process_scan_pre_deploy.jsonl ca1b65e4): parent 1722553 exe `exe`, cmdline
    /lib/systemd/systemd --user, PPID 1, start 529841778; child 1722555 `(sd-pam)` start 529841779, cwd / exe / fd /
    root denied; both cgroups .../user@1000090.service/init.scope.  st: the stat of the running file (default uid 0)."""
    c = unreadable(proc('(sd-pam)', SERVER_UM, 529841779, U, ['(sd-pam)'], cgroup=UM_CG))
    c.update(child or {})
    t = with_({SERVER_CHILD: c}, drop=(UM,))
    t[SERVER_UM] = user_manager(start=529841778, exe=exe, exe_stat=exe_stat() if st is None else st)
    t[SERVER_UM].update(um or {})
    return t


def comp_of(r):
    return next(c for c in companion(r) if c['pid'] == SERVER_CHILD)


def exempt_ok(form=None):
    def check(r):
        c = comp_of(r)
        assert c['exempt'] is True and c['failed'] == [] and c['checks']['parent_exe_target_root_owned'] is True, c['failed']
        assert set(c['parent']['exe_stat']) == {'st_uid', 'st_nlink', 'st_ino', 'st_dev', 'st_size', 'st_mode'}
        assert form is None or c['parent']['exe_form'] == form, c['parent']['exe_form']
        assert not r['unreadable_same_account']
    return check


def stops_exactly(conds, extra=None):
    def check(r):
        c = comp_of(r)
        assert c['exempt'] is False and c['failed'] == sorted(conds), c['failed']
        assert SERVER_CHILD in pids(r, 'unreadable_same_account')
        assert extra is None or extra(c) is not False
    return check


def dk_cases():
    # the server form: exempt with a root-owned running file, stops with any other owner
    case('dk_server_form_deleted_root_owned_exempt', server_table(), True,
         lambda r: exempt_ok('deleted')(r) is None and comp_of(r)['parent']['exe'] == DELETED
         and all(comp_of(r)['history_comparison'][k]['equal'] for k in ('pid', 'start_ticks', 'ppid')))
    case('dk_server_form_deleted_owner_1000090_stops', server_table(st=exe_stat(uid=U)), False,
         stops_exactly({'parent_exe_target_root_owned'}, lambda c: c['parent']['exe_stat']['st_uid'] == U))
    case('dk_server_form_deleted_owner_1_stops', server_table(st=exe_stat(uid=1)), False, stops_exactly({'parent_exe_target_root_owned'}))
    # the four allowed strings, each with st_uid 0 (approval note item 4; reviewer note (a))
    for i, exe in enumerate(ALLOWED):
        case('dk_allowed_%d_%s_root_owned_exempt' % (i + 1, exe.replace('/', '_').replace(' ', '_')), server_table(exe=exe), True,
             exempt_ok('deleted' if exe.endswith(' (deleted)') else 'plain'))
        case('dk_allowed_%d_%s_owner_not_root_stops' % (i + 1, exe.replace('/', '_').replace(' ', '_')), server_table(exe=exe, st=exe_stat(uid=U)), False,
             stops_exactly({'parent_exe_target_root_owned'}))
    # st_nlink is recorded only: 0 (unlinked) or 2 with a root-owned running file still exempt
    case('dk_nlink_0_recorded_not_a_condition', server_table(st=exe_stat(nlink=0)), True,
         lambda r: exempt_ok('deleted')(r) is None and comp_of(r)['parent']['exe_stat']['st_nlink'] == 0)
    case('dk_nlink_2_recorded_not_a_condition', server_table(st=exe_stat(nlink=2)), True, exempt_ok('deleted'))
    # suffix variants (both bases) and leading / trailing characters: each fails exactly the path condition
    for base in ('/usr/lib/systemd/systemd', '/lib/systemd/systemd'):
        for tag, exe in (('no_space', base + '(deleted)'), ('trailing_space', base + ' (deleted) '), ('twice', base + ' (deleted) (deleted)'),
                         ('fullwidth_parens', base + ' （deleted）'), ('upper_case', base + ' (DELETED)'), ('leading_space', ' ' + base + ' (deleted)'),
                         ('two_spaces', base + '  (deleted)'), ('tab', base + '\t(deleted)'), ('trailing_newline', base + ' (deleted)\n'),
                         ('fullwidth_space', base + '　(deleted)'), ('plain_trailing_slash', base + '/')):
            case('dk_suffix_%s_%s_stops' % (tag, base.replace('/', '_')), server_table(exe=exe), False,
                 stops_exactly({'parent_exe_is_system_systemd'}, lambda c, exe=exe: c['parent']['exe'] == exe and c['parent']['exe_form'] is None))
    # other paths with ` (deleted)` (root-owned running file, so only the path fails)
    for tag, exe in (('home', '/home/thsxw/systemd (deleted)'), ('tmp', '/tmp/systemd (deleted)'), ('systemd_x', '/usr/lib/systemd/systemd-x (deleted)'),
                     ('usr_local', '/usr/local/lib/systemd/systemd (deleted)'), ('usr_bin', '/usr/bin/systemd (deleted)'),
                     ('relative', 'usr/lib/systemd/systemd (deleted)'), ('dotdot', '/usr/lib/systemd/../systemd/systemd (deleted)')):
        case('dk_other_path_%s_deleted_stops' % tag, server_table(exe=exe), False, stops_exactly({'parent_exe_is_system_systemd'}))
    case('dk_other_path_and_owner_both_fail', server_table(exe='/tmp/systemd (deleted)', st=exe_stat(uid=U)), False,
         stops_exactly({'parent_exe_is_system_systemd', 'parent_exe_target_root_owned'}))
    # the stat of the running file fails -> does not hold (recorded)
    case('dk_exe_stat_denied_stops', server_table(st=DENIED), False,
         stops_exactly({'parent_exe_target_root_owned'}, lambda c: c['parent']['exe_stat'] is None and c['parent']['exe_stat_error'] == 'denied'))
    case('dk_exe_stat_gone_stops', server_table(st=GONE), False,
         stops_exactly({'parent_exe_target_root_owned'}, lambda c: c['parent']['exe_stat_error'] == 'gone'))
    case('dk_exe_stat_unexpected_error_stops', server_table(st=OSError(5, 'I/O error')), False,
         stops_exactly({'parent_exe_target_root_owned'}, lambda c: c['parent']['exe_stat_error'] == 'error:OSError'))
    case('dk_exe_stat_without_uid_stops', server_table(st={'st_nlink': 0}), False, stops_exactly({'parent_exe_target_root_owned'}))
    # a fixture whose plain disk path would be root-owned but the RUNNING file is not: only exe_stat counts (the fake
    # gives the implementation no other source; the real-kernel distinction is wsl_dk_real_kernel.py)
    case('dk_running_file_not_root_although_path_name_is_system', server_table(st=exe_stat(uid=U, nlink=0)), False,
         stops_exactly({'parent_exe_target_root_owned'}))
    # the four strings right, one of the other conditions not (deleted form, root-owned running file)
    case('dk_deleted_ppid_not_1_stops', server_table(um={'ppid': 2002}), False, stops_exactly({'parent_ppid_is_1'}))
    case('dk_deleted_no_user_flag_stops', server_table(um={'cmdline': ['/lib/systemd/systemd', '--system']}), False,
         stops_exactly({'parent_cmdline_has_--user'}))
    case('dk_deleted_parent_cgroup_session_scope_stops', server_table(um={'cgroup': SESSION_CG}, child={'cgroup': SESSION_CG}), False,
         stops_exactly({'parent_cgroup_in_user_manager_service'}))
    case('dk_deleted_child_cgroup_differs_stops', server_table(child={'cgroup': SESSION_CG}), False, stops_exactly({'child_cgroup_equals_parent'}))
    case('dk_deleted_parent_child_relation_changed_stops', server_table(), False, stops_exactly({'parent_child_relation_unchanged'}),
         reparent_after={SERVER_CHILD: (2, 1)})
    case('dk_deleted_parent_start_ticks_changed_stops', server_table(), False, stops_exactly({'parent_start_ticks_unchanged'}),
         restart_after={SERVER_UM: 3})
    case('dk_deleted_child_start_ticks_changed_stops', server_table(), False, stops_exactly({'child_start_ticks_unchanged'}),
         restart_after={SERVER_CHILD: 2})
    case('dk_deleted_parent_other_account_stops', server_table(um={'uids': [0, 0, 0, 0]}), False, stops_exactly({'parent_same_account'}))
    case('dk_deleted_parent_fd_unreadable_stops', server_table(um={'fd': DENIED}), False, stops_exactly({'parent_fully_readable'}))
    case('dk_deleted_parent_started_after_child_stops', server_table(um={'start': 529841780}), False, stops_exactly({'parent_started_before_child'}))
    case('dk_deleted_parent_vanished_stops', with_({SERVER_CHILD: unreadable(proc('(sd-pam)', 1722999, 529841779, U, ['(sd-pam)'], cgroup=UM_CG))}, drop=(UM,)),
         False, lambda r: comp_of(r)['exempt'] is False and 'parent_alive' in comp_of(r)['failed'] and 'parent_exe_target_root_owned' in comp_of(r)['failed'])
    case('dk_deleted_second_sd_pam_stops_both', server_table(child=None) | {1722556: unreadable(proc('(sd-pam)', SERVER_UM, 529841790, U, ['(sd-pam)'], cgroup=UM_CG))},
         False, lambda r: 'more_than_one_sd_pam' in r['stop_reasons'] and not any(c['exempt'] for c in companion(r)))
    # visible references still stop, whatever the exe form and owner
    case('dk_deleted_readable_target_reference_stops', server_table(child={'cwd': DEV}), False,
         lambda r: comp_of(r)['exempt'] is False and comp_of(r)['failed'] == [] and pids(r, 'references') == [SERVER_CHILD])
    case('dk_deleted_readable_project_root_reference_stops', server_table(child={'fd': {'3': P + '/logs/x.log'}}), False,
         lambda r: comp_of(r)['exempt'] is False and pids(r, 'project_processes') == [SERVER_CHILD] and not r['references'])
    case('dk_deleted_parent_fd_on_target_is_not_the_child_but_parent_is_scanned', server_table(um={'fd': {'0': '/dev/null', '7': DEV + '/0.h5'}}), False,
         lambda r: SERVER_UM in pids(r, 'references'))


def main():
    # ---------- the 20 cases of v0.83.1 (one with a changed expectation, marked) ----------
    def base_check(r):
        assert pids(r, 'own_session') == [2001, 2002, SELF], pids(r, 'own_session')
        assert r['own_session_confirmation'].startswith('CONFIRMED')
        assert next(p for p in r['own_session'] if p['pid'] == 2001)['unreadable'] == {'cwd': 'denied', 'exe': 'denied', 'fd': 'denied', 'root': 'denied'}
        assert pids(r, 'ledger_daemons') == [893054] and not r['references'] and not companion(r)
        assert sorted(p['pid'] for p in r['blind_spots_other_users']) == [1, 2, 500, 2000, 3000, 3001]
        assert pids(r, 'unrelated_same_account') == [UM]
    case('baseline_clean_own_session_exempt_blind_spots_recorded', baseline(), True, base_check)
    case('another_v4_1_driver_running_no_reservation_yet', with_({4000: proc('python', 1, 900, U,
         [PY, '-B', '-I', P + '/code/task_CL83_h5_serial_v4_1/serial_driver.py', 'run', 'x', 'y', 'train-s02-batch-0002'], exe=PY)}), False,
         lambda r: pids(r, 'project_processes') == [4000])
    case('writer_job_by_script_name_outside_project_path', with_({4001: proc('python', 1, 900, U, ['python3', '/tmp/copy/supervisor.py', 'plan.json'],
         cwd='/tmp/copy')}), False, lambda r: r['project_processes'][0]['watch_names'] == ['supervisor.py'])
    case('cmdline_without_project_path_but_cwd_in_dev_residual', with_({4002: proc('python3', 1, 900, U, ['python3', 'analyze.py'], cwd=DEV)}), False,
         lambda r: pids(r, 'project_processes') == [4002] and pids(r, 'references') == [4002])
    case('fd_open_on_dev_residual', with_({4003: proc('python3', 1, 900, U, ['python3', 'holder.py'], cwd='/tmp',
         fd={'0': '/dev/null', '3': DEV + '/0.h5'})}), False, lambda r: r['references'][0]['hits'][0]['source'] == 'fd:3')
    case('other_user_visible_reference_to_products', with_({4004: unreadable(proc('rsync', 1, 900, 0,
         ['rsync', '-a', P + '/data/h5/train-s02-batch-0009-autobot-full', '/backup']))}), False,
         lambda r: pids(r, 'references') == [4004] and r['references'][0]['role'] == 'other_user')
    case('ledger_daemon_fd_into_products', with_(edit=lambda t: t[893054]['fd'].update({'9': DEV + '/provenance.jsonl'})), False,
         lambda r: r['references'][0]['role'] == 'ledger_daemon')
    case('ledger_daemon_with_other_config_is_a_project_process', with_(edit=lambda t: t[893054].update(
         cmdline=DAEMON[:4] + [P + '/configs/other/production.json', 'serve'])), False, lambda r: pids(r, 'project_processes') == [893054])
    case('supplement_tool_running', with_({4005: proc('python', 1, 900, U, [PY, '-B', '-I', P + '/code/task_CL76_supplement_v1/supplement_committed.py', 'run'])}),
         False, lambda r: pids(r, 'references') == [4005])
    case('other_ssh_session_of_this_account_unreadable', with_({2100: unreadable(proc('sshd', 500, 200, 0, ['sshd: thsxw [priv]'])),
         2101: unreadable(proc('sshd', 2100, 201, U, ['sshd: thsxw@pts/3']))}), False,
         lambda r: pids(r, 'unreadable_same_account') == [2101])
    case('chain_start_ticks_inconsistent_session_process_not_exempt', with_(edit=lambda t: t[2001].update(start=105)), False,
         lambda r: r['own_session_confirmation'].startswith('UNCONFIRMED') and pids(r, 'unreadable_same_account') == [2001])
    case('own_script_absent_from_listing', with_(edit=lambda t: t.pop(SELF)), False,
         lambda r: 'own_script_not_identified' in r['stop_reasons'])
    case('own_child_process_readable_is_ordinary', with_({SELF + 1: proc('nvidia-smi', SELF, 104, U, ['nvidia-smi'])}), True,
         lambda r: SELF + 1 in pids(r, 'unrelated_same_account'))
    case('setuid_helper_real_uid_ours_effective_root', with_({4006: unreadable(proc('fusermount3', 1, 900, 0, ['fusermount3', '-o', 'x'], real=U))}), True,
         lambda r: pids(r, 'real_uid_own_but_privileged') == [4006] and 4006 in [p['pid'] for p in r['blind_spots_other_users']])
    # CHANGED (the approved exception): v0.83.1 `sd_pam_of_this_account_unreadable_stops` -> pass, recorded
    case('sd_pam_companion_of_real_user_manager_exempt', with_(sdpam()), True,
         lambda r: companion(r)[0]['exempt'] is True and companion(r)[0]['unreadable'] == {'cwd': 'denied', 'exe': 'denied', 'fd': 'denied'}
         and not r['unreadable_same_account'] and companion(r)[0]['parent']['exe'] == '/usr/lib/systemd/systemd'
         and companion(r)[0]['history_comparison']['pid']['equal'] is True and companion(r)[0]['history_comparison']['start_ticks']['equal'] is False)
    case('same_account_only_root_link_unreadable_stops', with_({4007: unreadable(proc('bash', 1, 900, U, ['bash']), ('root',))}), False,
         lambda r: pids(r, 'unreadable_same_account') == [4007])
    case('exited_during_scan_recorded_apart', with_({4008: unreadable(proc('python3', 1, 900, U, ['python3', 'x.py']), ('cmdline', 'fd'))}), True,
         lambda r: pids(r, 'exited_during_scan') == [4008] and not r['unreadable_same_account'], vanish={4008})
    case('pid_reused_during_scan_recorded_apart', with_({4009: proc('python3', 1, 900, U, ['python3', P + '/x.py'])}), True,
         lambda r: pids(r, 'exited_during_scan') == [4009], restart={4009})
    case('zombie_recorded_apart', with_({4010: unreadable(proc('python3', 1, 900, U, [], state='Z'), ('exe', 'cwd', 'root', 'fd'))}), True,
         lambda r: r['exited_during_scan'][0]['when'] == 'zombie')
    case('same_account_unrelated_readable_process', with_({4011: proc('bash', 1, 900, U, ['-bash'], cwd='/home/thsxw')}), True,
         lambda r: 4011 in pids(r, 'unrelated_same_account'))

    # ---------- new: (sd-pam) (prompt §2, approval note item 1) ----------
    def hist(equal):
        return lambda r: (companion(r)[0]['exempt'] is True
                          and all(companion(r)[0]['history_comparison'][k]['equal'] is equal for k in ('pid', 'start_ticks', 'ppid')))
    case('sd_pam_with_the_10_24_identity_exempt_comparison_equal', with_(sdpam(start=529841779), edit=lambda t: t[UM].update(start=529841700)), True, hist(True))
    case('sd_pam_other_identity_exempt_comparison_differs', with_({1900000: user_manager(start=9000), **sdpam(pid=1900001, ppid=1900000, start=9001)},
         drop=(UM,)), True, hist(False))
    case('sd_pam_cmdline_different_stops', with_(sdpam(cmdline=['(sd-pam) x'])), False,
         lambda r: not companion(r) and pids(r, 'unreadable_same_account') == [1722555])
    case('sd_pam_cmdline_without_parentheses_stops', with_(sdpam(cmdline=['sd-pam'])), False,
         lambda r: not companion(r) and pids(r, 'unreadable_same_account') == [1722555])
    case('sd_pam_parent_not_this_account_stops', with_(sdpam(), edit=lambda t: t[UM].update(uids=[0, 0, 0, 0])), False,
         lambda r: failed_one(r, 'parent_same_account'))
    case('sd_pam_parent_unreadable_stops', with_(sdpam(), edit=lambda t: t[UM].update(fd=DENIED)), False,
         lambda r: failed_one(r, 'parent_fully_readable'))
    case('sd_pam_parent_exe_not_systemd_name_only_stops', with_(sdpam(), edit=lambda t: t[UM].update(exe='/usr/bin/python3.10')), False,
         lambda r: failed_one(r, 'parent_exe_is_system_systemd'))
    case('sd_pam_parent_exe_systemd_elsewhere_stops', with_(sdpam(), edit=lambda t: t[UM].update(exe='/tmp/systemd')), False,
         lambda r: failed_one(r, 'parent_exe_is_system_systemd'))
    case('sd_pam_parent_cmdline_without_user_stops', with_(sdpam(), edit=lambda t: t[UM].update(cmdline=['/lib/systemd/systemd', '--system'])), False,
         lambda r: failed_one(r, 'parent_cmdline_has_--user'))
    case('sd_pam_parent_not_child_of_pid1_stops', with_(sdpam(), edit=lambda t: t[UM].update(ppid=2002)), False,
         lambda r: failed_one(r, 'parent_ppid_is_1'))
    case('sd_pam_parent_cgroup_not_user_manager_service_stops', with_(sdpam(cgroup=SESSION_CG), edit=lambda t: t[UM].update(cgroup=SESSION_CG)), False,
         lambda r: failed_one(r, 'parent_cgroup_in_user_manager_service'))
    case('sd_pam_cgroup_of_other_uid_service_stops', with_(sdpam(cgroup='0::/user.slice/user-1.slice/user@1.service/init.scope\n'),
         edit=lambda t: t[UM].update(cgroup='0::/user.slice/user-1.slice/user@1.service/init.scope\n')), False,
         lambda r: failed_one(r, 'parent_cgroup_in_user_manager_service'))
    case('sd_pam_child_cgroup_differs_from_parent_stops', with_(sdpam(cgroup=SESSION_CG)), False,
         lambda r: failed_one(r, 'child_cgroup_equals_parent'))
    case('sd_pam_cgroup_unreadable_stops', with_(sdpam(cgroup=DENIED)), False,
         lambda r: failed_one(r, 'child_cgroup_equals_parent') and companion(r)[0]['cgroup_errors'] == {'child_cgroup_error': 'denied'})
    case('sd_pam_cgroup_v1_name_systemd_line_accepted', with_(sdpam(cgroup='12:pids:/x\n1:name=systemd:/user.slice/user-%d.slice/user@%d.service/init.scope\n' % (U, U)),
         edit=lambda t: t[UM].update(cgroup='12:pids:/y\n1:name=systemd:/user.slice/user-%d.slice/user@%d.service/init.scope\n' % (U, U))), True,
         lambda r: companion(r)[0]['exempt'] is True)
    case('sd_pam_parent_start_ticks_change_during_scan_stops', with_(sdpam()), False,
         lambda r: failed_one(r, 'parent_start_ticks_unchanged'), restart_after={UM: 3})
    case('sd_pam_child_start_ticks_change_at_end_check_stops', with_(sdpam()), False,
         lambda r: failed_one(r, 'child_start_ticks_unchanged'), restart_after={1722555: 2})
    case('sd_pam_parent_child_relation_changed_stops', with_(sdpam()), False,
         lambda r: failed_one(r, 'parent_child_relation_unchanged'), reparent_after={1722555: (2, 1)})
    case('sd_pam_parent_vanished_stops', with_(sdpam(ppid=1722999)), False, lambda r: failed_one(r, 'parent_alive'))
    case('second_sd_pam_like_process_stops_both', with_({**sdpam(), **sdpam(pid=1722556, start=702)}), False,
         lambda r: 'more_than_one_sd_pam' in r['stop_reasons'] and sorted(pids(r, 'unreadable_same_account')) == [1722555, 1722556]
         and not any(c['exempt'] for c in companion(r)))
    case('sd_pam_readable_target_reference_still_stops', with_(sdpam(cwd=DEV)), False,
         lambda r: companion(r)[0]['exempt'] is False and pids(r, 'references') == [1722555] and bool(companion(r)[0]['readable_target_hits']))
    case('sd_pam_exempt_but_other_ssh_session_still_stops', with_({**sdpam(), 2101: unreadable(proc('sshd', 500, 201, U, ['sshd: thsxw@pts/3']))}), False,
         lambda r: companion(r)[0]['exempt'] is True and pids(r, 'unreadable_same_account') == [2101])

    # ---------- new in v0.83.3: D-k (prompt §1(a) / §2; approval note 21:33 items 2 and 4) ----------
    dk_cases()
    out = {'cases': RESULTS, 'details': DETAILS, 'remote_sha256': hashlib.sha256((TOOLS / 'remote_c2_v4_1.py').read_bytes()).hexdigest(),
           'status': 'PASS (夹具测试通过)' if all(v == 'PASS' for v in RESULTS.values()) else 'FAIL'}
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    return 0 if out['status'].startswith('PASS') else 1


if __name__ == '__main__':
    raise SystemExit(main())
