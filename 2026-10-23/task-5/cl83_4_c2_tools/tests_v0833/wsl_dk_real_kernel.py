"""CL v0.83.3 D-k on a real kernel (WSL Ubuntu-22.04, uid 1000, no sudo; tree /var/tmp/cl833_dk, removed afterwards).
Prompt §2 third item and reviewer note (c): the new ProcFS.exe_stat / user_manager_companion of remote_c2_v4_1.py v0.83.3
on the real /proc.
  A  an own copy of /usr/bin/sleep is run and then unlinked: readlink of /proc/<pid>/exe must end with ` (deleted)`;
     exe_stat (stat following the link) gives the running file -- st_uid 1000, st_nlink 0.  After the unlink the old
     path is made a symlink to the root-owned /usr/bin/true, so a wrong implementation would see a DIFFERENT answer:
     lstat of the link (S_IFLNK) or stat of the path with ` (deleted)` stripped (st_uid 0).  The new rule must refuse
     on both path and owner.
  B  the same with an own copy of /bin/bash run as a user manager by name (argv[0] /lib/systemd/systemd, `--user`)
     whose child is a non-dumpable process with cmdline exactly `(sd-pam)`; the copy is unlinked; the real scan
     (scan_processes on /proc) must not exempt it, failing at least parent_exe_is_system_systemd and
     parent_exe_target_root_owned (it also fails PPID / cgroup, as WSL has no systemd).
  C  this account running the root-owned /usr/bin/sleep: exe_stat st_uid 0 while lstat of the link gives uid 1000 --
     the stat follows the link.
  D  whether WSL has a `systemd --user` of this uid; if so the same two read-only checks on it.
夹具测试 / 快照演练 only: the PASS path (a real root-owned systemd --user, possibly deleted) cannot be built here."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
WSL = ['wsl.exe', '-d', 'Ubuntu-22.04', '--']
T = '/var/tmp/cl833_dk'
KILL = '[/]var/tmp/cl833_dk/'

CHILD = r'''
import ctypes, signal, time
libc = ctypes.CDLL(None)
libc.prctl(1, signal.SIGTERM, 0, 0, 0)   # PR_SET_PDEATHSIG
libc.prctl(15, b'(sd-pam)', 0, 0, 0)     # PR_SET_NAME
libc.prctl(4, 0, 0, 0, 0)                # PR_SET_DUMPABLE 0
time.sleep(600)
'''
UM = '''( exec -a '(sd-pam)' /usr/bin/python3 < %s/child.py ) &
echo $! > %s/b_child.pid
wait
''' % (T, T)
PROBE = r'''
import base64, json, os, stat, sys
ns = {'PAYLOAD_B64': base64.b64encode(b'{}').decode(), '__name__': 'remote_c2_v4_1'}
exec(compile(open(sys.argv[1]).read(), 'remote_c2_v4_1.py', 'exec'), ns)
fs = ns['ProcFS']()
T = sys.argv[2]
def look(pid):
    out = {'pid': pid}
    link = '/proc/%d/exe' % pid
    out['readlink'] = os.readlink(link)
    out['in_USER_MANAGER_EXES'] = out['readlink'] in ns['USER_MANAGER_EXES']
    try:
        out['exe_stat'] = fs.exe_stat(pid)
    except Exception as exc:
        out['exe_stat_error'] = ns['err_kind'](exc)
    l = os.lstat(link)
    out['lstat_of_link'] = {'st_uid': l.st_uid, 'is_symlink': stat.S_ISLNK(l.st_mode), 'st_mode': oct(l.st_mode)}
    if out['readlink'].endswith(' (deleted)'):
        stripped = out['readlink'][:-len(' (deleted)')]
        try:
            s = os.stat(stripped)
            out['stat_of_stripped_path'] = {'path': stripped, 'st_uid': s.st_uid, 'st_ino': s.st_ino, 'is_symlink_now': os.path.islink(stripped),
                                            'symlink_target': os.readlink(stripped) if os.path.islink(stripped) else None}
        except Exception as exc:
            out['stat_of_stripped_path'] = {'path': stripped, 'error': ns['err_kind'](exc)}
    return out
pids = {k: int(open('%s/%s.pid' % (T, k)).read()) for k in ('a', 'b_parent', 'b_child', 'c')}
res = {'A_own_copy_unlinked': look(pids['a']), 'B_parent': look(pids['b_parent']), 'C_root_owned_running': look(pids['c'])}
scan = ns['scan_processes'](fs, os.getpid(), os.getuid(), T + '/P', [T + '/P/data'], None, [])
comp = [c for c in scan['user_manager_companion'] if c['pid'] == pids['b_child']]
res['B_scan'] = {'candidates': len(scan['user_manager_companion']), 'stop_reasons': scan['stop_reasons'],
                 'companion': comp and {k: comp[0][k] for k in ('pid', 'exempt', 'failed', 'checks', 'parent', 'unreadable', 'child_cgroup', 'cgroup_errors')},
                 'in_unreadable_same_account': pids['b_child'] in [p['pid'] for p in scan['unreadable_same_account']]}
um = []
for pid in fs.pids():
    try:
        st = fs.uids(pid)
        cmd = fs.cmdline(pid)
    except Exception:
        continue
    if st and st[1] == os.getuid() and cmd and cmd[0].endswith('systemd') and '--user' in cmd and pid != pids['b_parent']:
        um.append(look(pid))
try:
    pid1 = os.readlink('/proc/1/exe')
except Exception as exc:
    pid1 = ns['err_kind'](exc)
res['D_wsl_systemd_user'] = {'found': um, 'pid1_cmdline': fs.cmdline(1), 'pid1_exe_readlink': pid1}
print(json.dumps(res, default=str))
'''


def wsl(cmd, stdin=None, timeout=300):
    return subprocess.run(WSL + ['bash', '-c', cmd], input=stdin, capture_output=True, timeout=timeout)


def sha(b): return hashlib.sha256(b).hexdigest()


def main():
    wsl('pkill -u $(id -u) -f "%s"' % KILL)
    assert wsl('rm -rf %s && mkdir -p %s/P/data' % (T, T)).returncode == 0
    for name, text in (('child.py', CHILD), ('um.sh', UM), ('probe.py', PROBE)):
        assert wsl('cat > %s/%s' % (T, name), stdin=text.encode()).returncode == 0
    assert wsl('cat > %s/remote_c2_v4_1.py' % T, stdin=(TOOLS / 'remote_c2_v4_1.py').read_bytes()).returncode == 0
    sh = ('#!/bin/bash\nT=%s\ncp /usr/bin/sleep $T/sleeper\ncp /bin/bash $T/systemd\n'
          '$T/sleeper 600 &\necho $! > $T/a.pid\n'
          "bash -c 'exec -a /lib/systemd/systemd %s/systemd %s/um.sh --user' &\necho $! > $T/b_parent.pid\n"
          '/usr/bin/sleep 600 &\necho $! > $T/c.pid\n'
          'sleep 1.5\nls -l $T/sleeper $T/systemd > $T/before_unlink.txt\n'
          'rm $T/sleeper $T/systemd\nln -s /usr/bin/true $T/sleeper\nln -s /usr/bin/true $T/systemd\n'
          'python3 -B $T/probe.py $T/remote_c2_v4_1.py $T > $T/probe.json 2> $T/probe.err\nrc=$?\n'
          'kill $(cat $T/a.pid) $(cat $T/b_parent.pid) $(cat $T/b_child.pid) $(cat $T/c.pid) 2>/dev/null\nexit $rc\n' % (T, T, T))
    assert wsl('cat > %s/case.sh' % T, stdin=sh.encode()).returncode == 0
    cp = wsl('bash %s/case.sh' % T)
    raw = wsl('cat %s/probe.json' % T).stdout
    err = wsl('cat %s/probe.err; cat %s/before_unlink.txt' % (T, T)).stdout.decode('utf-8', 'replace')
    wsl('pkill -u $(id -u) -f "%s"' % KILL)
    wsl('rm -rf %s' % T)
    removed = wsl('test -e %s && echo present || echo absent' % T).stdout.decode().strip()
    res = json.loads(raw.decode())
    a, b, c = res['A_own_copy_unlinked'], res['B_parent'], res['C_root_owned_running']
    comp = res['B_scan']['companion'] or {}
    checks = {
        'A_readlink_ends_with_deleted': a['readlink'] == T + '/sleeper (deleted)',
        'A_exe_stat_is_running_file_uid_1000_nlink_0': a['exe_stat']['st_uid'] == 1000 and a['exe_stat']['st_nlink'] == 0,
        'A_lstat_would_differ_(link_itself)': a['lstat_of_link']['is_symlink'] is True,
        'A_stripped_path_would_differ_(root-owned_now)': a['stat_of_stripped_path'].get('st_uid') == 0 and a['stat_of_stripped_path'].get('st_ino') != a['exe_stat']['st_ino'],
        'A_new_rule_refuses_on_path_and_owner': a['in_USER_MANAGER_EXES'] is False and a['exe_stat']['st_uid'] != 0,
        'B_readlink_ends_with_deleted': b['readlink'] == T + '/systemd (deleted)',
        'B_exe_stat_uid_1000_nlink_0': b['exe_stat']['st_uid'] == 1000 and b['exe_stat']['st_nlink'] == 0,
        'B_companion_found_not_exempt': comp.get('exempt') is False and res['B_scan']['in_unreadable_same_account'],
        'B_failed_on_path_and_owner': {'parent_exe_is_system_systemd', 'parent_exe_target_root_owned'} <= set(comp.get('failed') or []),
        'B_name_and_user_flag_present': (comp.get('parent') or {}).get('cmdline', [''])[:1] == ['/lib/systemd/systemd']
        and 'parent_cmdline_has_--user' not in (comp.get('failed') or []),
        'B_recorded_raw_exe_and_stat': (comp.get('parent') or {}).get('exe') == T + '/systemd (deleted)'
        and (comp.get('parent') or {}).get('exe_stat', {}).get('st_uid') == 1000 and (comp.get('parent') or {}).get('exe_form') is None,
        'C_exe_stat_follows_link_uid_0': c['readlink'] == '/usr/bin/sleep' and c['exe_stat']['st_uid'] == 0,
        'C_lstat_of_link_uid_1000': c['lstat_of_link']['st_uid'] == 1000 and c['lstat_of_link']['is_symlink'] is True,
        'tree_removed': removed == 'absent',
    }
    out = {'checks': checks, 'results': res, 'case_returncode': cp.returncode, 'stderr_and_listing_before_unlink': err,
           'remote_sha256': sha((TOOLS / 'remote_c2_v4_1.py').read_bytes()),
           'wsl_has_systemd_user_of_this_uid': bool(res['D_wsl_systemd_user']['found']),
           'status': 'PASS (快照演练通过)' if all(checks.values()) and cp.returncode == 0 else 'FAIL'}
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    return 0 if out['status'].startswith('PASS') else 1


if __name__ == '__main__':
    raise SystemExit(main())
