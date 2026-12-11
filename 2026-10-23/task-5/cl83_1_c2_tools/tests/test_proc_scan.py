"""CL v0.83.1: unit tests of scan_processes (remote_c2_v4_1.py) against a fake /proc -- the rules of supplementary
note 1.  The baseline table mirrors the server shapes known locally: the ledger daemon argv seen by CL82
(6b01999c), the `sh -c <python> -B -` parent seen by CL82, a non-dumpable `sshd: thsxw@notty` session process
between it and the root `sshd: thsxw [priv]`, root and other users' processes.  Each variant changes one thing."""
import base64
import copy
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


def proc(comm, ppid, start, uid, cmdline, exe=None, cwd='/', root='/', fd=None, state='S', real=None):
    return {'comm': comm, 'ppid': ppid, 'start': start, 'uids': [uid if real is None else real, uid, uid, uid], 'state': state,
            'cmdline': cmdline, 'exe': exe if exe is not None else ('/usr/bin/' + comm), 'cwd': cwd, 'root': root,
            'fd': fd if fd is not None else {'0': '/dev/null', '1': 'pipe:[1]', '2': 'pipe:[2]'}}


def unreadable(p, items=('exe', 'cwd', 'root', 'fd')):
    for k in items:
        p[k] = DENIED
    return p


def baseline():
    return {
        1: unreadable(proc('systemd', 0, 1, 0, ['/sbin/init'])),
        2: unreadable(proc('kthreadd', 0, 1, 0, []), ('exe',)),
        500: unreadable(proc('sshd', 1, 50, 0, ['sshd: /usr/sbin/sshd -D [listener] 0 of 10-100 startups'])),
        893054: proc('python3', 1, 600, U, DAEMON, exe='/usr/bin/python3.10', cwd='/home/thsxw',
                     fd={'0': '/dev/null', '3': P + '/runtime/cross_stage_scheduler_v1/ledger.sqlite3',
                         '4': P + '/runtime/cross_stage_scheduler_v1/ledger.sqlite3-wal', '5': 'socket:[77]'}),
        1722553: proc('systemd', 1, 700, U, ['/lib/systemd/systemd', '--user'], cwd='/'),
        2000: unreadable(proc('sshd', 500, 100, 0, ['sshd: thsxw [priv]'])),
        2001: unreadable(proc('sshd', 2000, 101, U, ['sshd: thsxw@notty'])),          # non-dumpable session process
        2002: proc('sh', 2001, 102, U, ['sh', '-c', PY + ' -B -I -'], exe='/usr/bin/dash', cwd='/home/thsxw'),
        SELF: proc('python', 2002, 103, U, [PY, '-B', '-I', '-'], exe=PY, cwd='/home/thsxw'),
        3000: unreadable(proc('bash', 1, 400, 1001, ['-bash'])),                       # another user
        3001: unreadable(proc('kworker/3:1', 2, 5, 0, []), ('exe',)),
    }


class FakeFS:
    def __init__(self, table, vanish=(), restart=()):
        self.t, self.vanish, self.restart, self.reads = table, set(vanish), set(restart), {}

    def pids(self):
        return sorted(self.t)

    def stat(self, pid):
        if pid not in self.t:
            return None
        self.reads[pid] = self.reads.get(pid, 0) + 1
        if pid in self.vanish and self.reads[pid] > 1:
            return None
        p = self.t[pid]
        ticks = p['start'] + (1000 if pid in self.restart and self.reads[pid] > 1 else 0)
        return {'comm': p['comm'], 'state': p['state'], 'ppid': p['ppid'], 'pgid': pid, 'sid': pid, 'start_ticks': ticks}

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


def run(table, **kw):
    return scan_processes(FakeFS(table, **kw), SELF, U, P, TARGETS, DAEMON, WATCH)


RESULTS, DETAILS = {}, {}


def case(name, table, want_ok, check=None, **kw):
    try:
        r = run(table, **kw)
        assert r['ok'] is want_ok, (r['ok'], r['stop_reasons'])
        if check:
            assert check(r) is not False, {k: r[k] for k in ('stop_reasons', 'project_processes', 'references', 'unreadable_same_account',
                                                             'exited_during_scan', 'real_uid_own_but_privileged', 'own_session_confirmation')}
        RESULTS[name] = 'PASS'
        DETAILS[name] = {'ok': r['ok'], 'stop_reasons': r['stop_reasons'], 'confirmation': r['own_session_confirmation'],
                         'own_session': [p['pid'] for p in r['own_session']],
                         'flagged': {k: [p['pid'] for p in r[k]] for k in ('project_processes', 'references', 'unreadable_same_account',
                                                                            'exited_during_scan', 'blind_spots_other_users',
                                                                            'real_uid_own_but_privileged', 'ledger_daemons')}}
    except Exception as exc:
        RESULTS[name] = 'FAIL: %r %s' % (exc, traceback.format_exc()[-700:])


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


def main():
    def base_check(r):
        assert pids(r, 'own_session') == [2001, 2002, SELF], pids(r, 'own_session')
        assert r['own_session_confirmation'].startswith('CONFIRMED')
        assert next(p for p in r['own_session'] if p['pid'] == 2001)['unreadable'] == {'cwd': 'denied', 'exe': 'denied', 'fd': 'denied', 'root': 'denied'}
        assert pids(r, 'ledger_daemons') == [893054] and not r['references']
        assert sorted(p['pid'] for p in r['blind_spots_other_users']) == [1, 2, 500, 2000, 3000, 3001]
        assert pids(r, 'unrelated_same_account') == [1722553]
    case('baseline_clean_own_session_exempt_blind_spots_recorded', baseline(), True, base_check)

    # rule 1: another driver / writer job of this project; references to target dirs or products
    case('another_v4_1_driver_running_no_reservation_yet', with_({4000: proc('python', 1, 900, U,
         [PY, '-B', '-I', P + '/code/task_CL83_h5_serial_v4_1/serial_driver.py', 'run', 'x', 'y', 'train-s02-batch-0002'], exe=PY)}), False,
         lambda r: pids(r, 'project_processes') == [4000] or (_ for _ in ()).throw(AssertionError(r)))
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
    # rule 2: only parent chain + start ticks exempt; never a name
    case('other_ssh_session_of_this_account_unreadable', with_({2100: unreadable(proc('sshd', 500, 200, 0, ['sshd: thsxw [priv]'])),
         2101: unreadable(proc('sshd', 2100, 201, U, ['sshd: thsxw@pts/3']))}), False,
         lambda r: pids(r, 'unreadable_same_account') == [2101])
    case('chain_start_ticks_inconsistent_session_process_not_exempt', with_(edit=lambda t: t[2001].update(start=105)), False,
         lambda r: r['own_session_confirmation'].startswith('UNCONFIRMED') and pids(r, 'unreadable_same_account') == [2001])
    case('own_script_absent_from_listing', with_(edit=lambda t: t.pop(SELF)), False,
         lambda r: 'own_script_not_identified' in r['stop_reasons'])
    case('own_child_process_readable_is_ordinary', with_({SELF + 1: proc('nvidia-smi', SELF, 104, U, ['nvidia-smi'])}), True,
         lambda r: SELF + 1 in pids(r, 'unrelated_same_account'))
    # rule 3: other users unreadable -> blind spot only
    case('setuid_helper_real_uid_ours_effective_root', with_({4006: unreadable(proc('fusermount3', 1, 900, 0, ['fusermount3', '-o', 'x'], real=U))}), True,
         lambda r: pids(r, 'real_uid_own_but_privileged') == [4006] and 4006 in [p['pid'] for p in r['blind_spots_other_users']])
    # rule 4: this account, alive, necessary information unreadable -> stop; exited during the scan -> recorded apart
    case('sd_pam_of_this_account_unreadable_stops', with_({1722555: unreadable(proc('(sd-pam)', 1722553, 701, U, ['(sd-pam)']), ('exe', 'cwd', 'fd'))}), False,
         lambda r: pids(r, 'unreadable_same_account') == [1722555])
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
    out = {'cases': RESULTS, 'details': DETAILS,
           'status': 'PASS (夹具测试通过)' if all(v == 'PASS' for v in RESULTS.values()) else 'FAIL'}
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    return 0 if out['status'].startswith('PASS') else 1


if __name__ == '__main__':
    raise SystemExit(main())
