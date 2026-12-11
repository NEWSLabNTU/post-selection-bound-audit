"""CL v0.90 P1 second fix: bounded fixture tests of remote_c2r_0001_readonly_fix2.py (every case of
test_remote_c2r_0001_readonly_fix1.py, rerun, plus the cases the fix2 note names).  Run on Linux (WSL), stdlib only, inside
the private tmpfs:  tests/wsl_private_tmpfs_fix1.sh python3 -B -I tests/test_remote_c2r_0001_readonly_fix2.py <out-dir>
The remote script is loaded in-process; its path constants are pointed at a temporary fixture tree, whitelisted
commands resolve to fake programs placed first on PATH (each logs its argv OUTSIDE the fixture tree), and the ledger
is a fake UNIX socket.  A sys.addaudithook log records every open / listdir / scandir / subprocess of the run.
  A  failure boot = current boot, journalctl -g supported, dmesg filtered across midnight; success / missing /
     permission / over-cap; symlinks and a FIFO under listed names; a receipt quoting other batches' paths;
  B  failure boot undetermined (journals skipped); BATCH_RECEIPT and driver log above 2 MiB; SHA above its cap;
     memory_localevents present in the mount options; empty lifecycle fields stay empty;
  C  failure boot = an earlier listed boot, journalctl without -g support (script-side filter), dmesg skipped;
  M  misdirected: the identity constants of old batch 0003 -> every batch section refused, nothing of C or H5 touched;
     every path of another batch handed to guard() refused;
  S1-S6  fix note item 1: symlink at the product root, the run root, the exact logs and config (one holding the right
     bytes), a middle component, the ledger socket, the control dir itself;
  L, W, K   fix note item 2: more than 5,000 entries in one directory; over 5,000 only in total; a small hash budget;
  T1-T3  fix note item 3: unreadable, confirmed absent, listable but not searchable;
  H0-H5  fix2 note: all complete; over the remaining budget; read failure; growth on the same inode; truncation and
     same-size rewrite; the same events on the fixed reads.  A hooked open injects the event and counts the bytes really read.
Every scenario also checks: every line is JSON, sections in the registered order, last row "done", the fixture tree
unchanged, no sentinel in the output, every command whitelisted, and the audit log inside the allow-list."""
import base64
import builtins
import hashlib
import importlib.util
import io
import json
import os
import shutil
import socket  # noqa: E401
import stat
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
REMOTE = HERE / 'remote_c2r_0001_readonly_fix2.py'
OLD_SUMMARY = HERE / 'evidence' / 'local_tests_fix1' / 'remote_fixture_tests.summary.json'
LEDGER_OK = ('A', 'B', 'C', 'L', 'W', 'K', 'T1', 'T2', 'T3', 'S1', 'S2', 'S4', 'H0', 'H1', 'H2', 'H3', 'H4', 'H5')
MIB = 1024 * 1024
NO_CONNECTION = ('S3', 'S5', 'S6')
STATES = ('present', 'confirmed_absent', 'read_failed', 'not_checked')
ORDER =['nvidia_smi', 'binding', 'identity_time', 'comparability', 'boot_binding', 'cgroup_counts', 'batch_control_dir',
         'driver_logs', 'unit_state', 'product_0001', 'journal_user', 'journal_system', 'ledger_status', 'done']
SENT = 'SENTINEL_MUST_NOT_APPEAR'
UNIT_FULL = 'h5-train-s02-batch-0001-202935bb.scope'
RUN = 'run-1793357096154027779'
OLD_RUN = 'run-1793324090858532204'
DRIVER = 'driver-run-train-s02-batch-0003-1793357095920211722'
CHECKS = []
AUDIT = {'on': False, 'events': []}


def audit_hook(event, args):
    if AUDIT['on'] and event in ('open', 'os.listdir', 'os.scandir', 'subprocess.Popen'):
        AUDIT['events'].append((event, str(args[0]), str(args[1]) if event == 'open' else None))


sys.addaudithook(audit_hook)


def check(name, ok, detail=None):
    CHECKS.append({'check': name, 'ok': bool(ok), 'detail': detail})


def load_remote():
    spec = importlib.util.spec_from_file_location('remote_c2r_0001_under_test', str(REMOTE))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


FAKE = r'''#!/usr/bin/python3 -I
import json, sys
spec = json.load(open(SPEC, encoding='utf-8'))
name = NAME
argv = sys.argv[1:]
with open(CALLS, 'a', encoding='utf-8') as fh:
    fh.write(json.dumps([name] + argv) + '\n')
joined = '\x1f'.join(argv)
for rule in spec.get(name, []):
    if all(m in joined for m in rule.get('match', [])) and not any(m in joined for m in rule.get('exclude', [])):
        sys.stdout.write(rule.get('stdout', ''))
        sys.stderr.write(rule.get('stderr', ''))
        sys.exit(rule.get('rc', 0))
sys.stderr.write('fake %s: no rule for %r\n' % (name, argv))
sys.exit(97)
'''


def make_fakes(bindir, spec_path, calls_path):
    for name in ('nvidia-smi', 'date', 'uname', 'systemctl', 'journalctl', 'dmesg'):
        p = bindir / name
        p.write_text(FAKE.replace('SPEC', repr(str(spec_path))).replace('NAME', repr(name))
                     .replace('CALLS', repr(str(calls_path))), encoding='utf-8')
        p.chmod(0o755)


def ledger_server(path, response):
    srv = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    srv.bind(path)
    srv.listen(1)
    got = {}

    def serve():
        conn, _ = srv.accept()
        got['request'] = conn.makefile('rb').readline()
        conn.sendall(json.dumps(response).encode() + b'\n')
        conn.close()
        srv.close()
    t = threading.Thread(target=serve, daemon=True)
    t.start()
    return got, t


def tree_state(root):
    rows = []
    for base, dirs, files in os.walk(root):
        for n in sorted(dirs) + sorted(files):
            full = os.path.join(base, n)
            try:
                s = os.lstat(full)
            except PermissionError:  # listable, not searchable (scenario T3)
                rows.append((os.path.relpath(full, root), 0, 0, 0, 0))
                continue
            rows.append((os.path.relpath(full, root), stat.S_IFMT(s.st_mode), s.st_size, s.st_mtime_ns, s.st_mode))
    return sorted(rows)


def fmt_local(epoch):
    return time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(epoch))


class HookFile:
    """Stands in for one opened file: injects the event of its action and counts the bytes really returned by read."""

    def __init__(self, real, path, action):
        self.real, self.path, self.action, self.reads = real, path, action, 0

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.real.close()
        return False

    def fileno(self):
        return self.real.fileno()

    def seek(self, *args):
        return self.real.seek(*args)

    def read(self, n=-1):
        self.reads += 1
        act = self.action
        if act.get('eio_at') == self.reads:
            raise OSError(5, 'Input/output error')
        data = self.real.read(n)
        act['bytes_really_read'] = act.get('bytes_really_read', 0) + len(data)
        if self.reads == 1:
            if 'resize_to' in act:  # same inode: the file grows or shrinks under the reader
                os.truncate(self.path, act['resize_to'])
            if act.get('touch'):  # same size, same inode: rewritten in place
                s = os.stat(self.path)
                os.utime(self.path, ns=(s.st_atime_ns, s.st_mtime_ns + 1000000000))
        return data


def make_open(hooks):
    def hooked(path, mode='r', **kw):
        real = builtins.open(path, mode, **kw)
        act = hooks.get(path)
        if act is not None and act.get('raw', True) == (kw.get('buffering') == 0):
            return HookFile(real, path, act)
        return real
    return hooked


def sized(path, size):
    with builtins.open(path, 'wb') as fh:
        fh.write(b'x' * size)


def plant_other_batches(P, C, H5):
    """Old 0003, 0003-r2 of the same run tag, 0004, and names sharing a prefix with this batch: each holds a sentinel."""
    planted = []
    for rel in ('train-s02-batch-0003/' + OLD_RUN, 'train-s02-batch-0003/' + RUN, 'train-s02-batch-0004/' + RUN,
                'train-s02-batch-0001/run-1793170699599229445'):
        d = C / rel
        d.mkdir(parents=True)
        for name in ('BATCH_RECEIPT.json', 'shell_write.stderr', 'plan_write.json'):
            (d / name).write_text(SENT, encoding='utf-8')
            planted.append(str(d / name))
    for rel in ('train-s02-batch-0003-autobot-full', 'train-s02-batch-0003-autobot-full-r2', 'train-s02-batch-0004-autobot-full',
                'train-s02-batch-0001-autobot-full-r2', 'train-s02-batch-0001-autobot-sample-gate'):
        d = H5 / rel
        d.mkdir(parents=True)
        for name in ('checker_plan.json', 'gate_report.json', 'supervisor_receipt.json', 'native.log'):
            (d / name).write_text(SENT, encoding='utf-8')
            planted.append(str(d / name))
    (C / 'progress.jsonl').write_text(SENT, encoding='utf-8')
    (C / 'serial_config_v4.json').write_text(SENT, encoding='utf-8')
    (C / 'driver-run-train-s02-batch-0002-1793324090620804401.stdout.log').write_text(SENT, encoding='utf-8')
    return planted


def build(root, scenario, uid, boot_hex):
    P = root / 'P'
    C = P / 'runtime/task_CL75_h5_serial'
    H5 = P / 'data/h5'
    rdir = C / 'train-s02-batch-0001' / RUN
    rdir.mkdir(parents=True)
    pdir = H5 / 'train-s02-batch-0001-autobot-full'
    pdir.mkdir(parents=True)
    plant_other_batches(P, C, H5)
    big = scenario == 'B'
    old_ref = str(C / 'train-s02-batch-0003' / OLD_RUN / 'BATCH_RECEIPT.json')
    doc = {'steps': [{'step': 'shell_WRITE', 'returncode': -9}],
           'serial': {'runs': {'WRITE': {'command': ['/usr/bin/python', str(rdir / 'plan_write.json')],
                                         'receipt_path': str(pdir / 'supervisor_receipt.json')}}},
           'quoted': {'old': old_ref, 'r2': str(H5 / 'train-s02-batch-0003-autobot-full-r2/gate_report.json'),
                      'prefix': str(H5 / 'train-s02-batch-0001-autobot-sample-gate/checker_plan.json'),
                      'scene': '/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/train-s02-batch-0001/x.pkl',
                      'h5': str(pdir / '0.h5'), 'native': str(pdir / 'native.log'), 'root': str(pdir)},
           'pad': 'r' * (2300 * 1024 if big else 2000)}
    (rdir / 'BATCH_RECEIPT.json').write_bytes(json.dumps(doc).encode())
    plan = b'{"plan": 1}\n'
    (rdir / 'plan_write.json').write_bytes(plan)
    (rdir / 'shell_write.stderr').write_bytes(b'E' * (100 * 1024) + b'\nLAST STDERR LINE\n')
    (rdir / 'not_listed.txt').write_text(SENT, encoding='utf-8')
    if scenario == 'A':  # the recursive listing descends into a real directory, never into a link
        (rdir / 'subdir').mkdir()
        (rdir / 'subdir' / 'inner.txt').write_text(SENT, encoding='utf-8')
        os.symlink(str(C / 'train-s02-batch-0003' / OLD_RUN), str(rdir / 'linkdir'))
    if scenario == 'B':
        (C / (DRIVER + '.stderr.log')).write_bytes(b'stderr of the run\n')
    mine =[json.dumps({'batch_id': 'train-s02-batch-0001', 'event': 'shell_start', 'unit': UNIT_FULL[:-6]}),
            json.dumps({'batch_id': 'train-s02-batch-0001', 'event': 'shell_end', 'returncode': -9})]
    others = [json.dumps({'batch_id': 'train-s02-batch-0005', 'event': 'line', 'n': i, 'pad': SENT + 'd' * 200})
              for i in range(12000 if big else 40)]
    (C / (DRIVER + '.stdout.log')).write_bytes(('\n'.join(others + mine) + '\n').encode())
    # the .stderr.log is deliberately missing (missing case)
    sock = str(root / 'P/runtime/ledger.sock')
    config = json.dumps({'endpoint': {'kind': 'unix', 'path': sock}}).encode()
    (C / 'serial_config_c2r_v4_1.json').write_bytes(config)
    (pdir / '0.h5').write_bytes(SENT.encode() + b'\0' * 4096)
    (pdir / 'native.log').write_text(SENT + '\n', encoding='utf-8')
    (pdir / 'writer_identity.json').write_text(SENT, encoding='utf-8')
    (pdir / 'provenance.jsonl').write_text(SENT + '\n', encoding='utf-8')
    (pdir / 'file_list.pkl').write_text(SENT, encoding='utf-8')
    (pdir / 'checker_plan.json').write_bytes(b'{"mode": "READ_ONLY_PRODUCTION", "batches": []}')
    if scenario == 'A':  # listed names that must still be refused
        os.symlink(str(H5 / 'train-s02-batch-0003-autobot-full/gate_report.json'), str(pdir / 'gate_report.json'))
        os.symlink(str(pdir / '0.h5'), str(pdir / 'checker.stdout.json'))
        os.mkfifo(str(pdir / 'checker.stderr'))
        (pdir / 'supervisor_receipt_verify.json').write_bytes(b'{"status": 1}')
        (pdir / 'supervisor_receipt_verify.json').chmod(0)  # permission case for a named file
    if scenario == 'B':
        (pdir / 'supervisor_receipt.json').write_bytes(b'{"status": "FAILED"}')
        with open(pdir / 'checker.stdout.json', 'wb') as fh:
            fh.truncate(65 * 1024 * 1024)  # above the SHA cap; sparse
    cg = root / 'cg'
    for rel in ('user.slice/user-%d.slice' % uid, 'user.slice/user-%d.slice/user@%d.service' % (uid, uid),
                'user.slice/user-%d.slice/user@%d.service/app.slice' % (uid, uid)):
        d = cg / rel
        d.mkdir(parents=True, exist_ok=True)
        (d / 'memory.events').write_bytes(b'low 0\nhigh 0\nmax 714714\noom 152\noom_kill 12\noom_group_kill 0\n')
        (d / 'memory.events.local').write_bytes(b'low 0\nhigh 0\nmax 0\noom 0\noom_kill 0\noom_group_kill 0\n')
        (d / 'memory.swap.events').write_bytes(b'high 0\nmax 0\nfail 13\n')
        (d / 'memory.stat').write_text(SENT, encoding='utf-8')  # not on the list of this task
    app = cg / ('user.slice/user-%d.slice/user@%d.service/app.slice' % (uid, uid))
    (app / 'memory.swap.events').chmod(0)  # permission case inside a cgroup level
    (rdir / 'plan_write.json').chmod(0 if scenario == 'A' else 0o644)  # permission case in the run dir
    mount = root / 'side_mountinfo'
    extra = ',memory_localevents' if scenario == 'B' else ''
    mount.write_text('25 30 0:23 / /sys rw,nosuid shared:7 - sysfs sysfs rw\n'
                     '36 25 0:30 / /sys/fs/cgroup rw,nosuid,nodev,noexec,relatime shared:9 - cgroup2 cgroup2 '
                     'rw,nsdelegate,memory_recursiveprot%s\n' % extra, encoding='utf-8')
    now = time.time()
    boot_start = now - float(open('/proc/uptime').read().split()[0])
    if scenario == 'A':
        fail = (fmt_local(boot_start + 60), fmt_local(boot_start + 120))
        rows = ' 0 %s %s CST—%s CST\n' % (boot_hex, fmt_local(boot_start + 1), fmt_local(now))
        lb_user = lb_sys = {'stdout': rows}
    elif scenario != 'C':
        fail = (fmt_local(boot_start - 7200), fmt_local(boot_start - 3600))
        rows = ' 0 %s %s CST—%s CST\n' % (boot_hex, fmt_local(boot_start + 1), fmt_local(now))
        lb_user, lb_sys = {'stdout': rows}, {'stderr': 'Failed to determine boots: Permission denied\n', 'rc': 1}
    else:
        fail = (fmt_local(boot_start - 7200), fmt_local(boot_start - 3600))
        rows = ('-1 %s %s CST—%s CST\n 0 %s %s CST—%s CST\n' % ('ab' * 16, fmt_local(boot_start - 90000),
                fmt_local(boot_start - 100), boot_hex, fmt_local(boot_start + 1), fmt_local(now)))
        lb_user = lb_sys = {'stdout': rows}
    g_ok = scenario != 'C'
    jl_window = ('2026-10-30T23:55:00.000001+08:00 host systemd[1]: %s: Out of memory\n'
                 '2026-10-30T23:56:00.000002+08:00 host kernel: unrelated %s line\n' % (UNIT_FULL, SENT))
    life_blank = 'ControlGroup=/user.slice/user-%d.slice\nInvocationID=\nActiveEnterTimestamp=\nActiveEnterTimestampMonotonic=0\nActiveState=active\n' % uid
    life = ('ControlGroup=%s\nInvocationID=0123456789abcdef0123456789abcdef\nActiveEnterTimestamp=Wed 2026-08-12 16:20:00 CST\n'
            'ActiveEnterTimestampMonotonic=97000000\nActiveState=active\n')
    spec = {
        'nvidia-smi': [{'match': ['--query-compute-apps'], 'stdout': 'pid, process_name, used_memory [MiB]\n'},
                       {'stdout': '| NVIDIA-SMI 570 | fixture |\n'}],
        'date': [{'stdout': '2026-10-31T02:00:00+0800 CST\n'}],
        'uname': [{'stdout': '6.8.0-fixture\n'}],
        'systemctl': [
            {'match': [UNIT_FULL], 'stdout': 'LoadState=not-found\nActiveState=inactive\nInvocationID=\n'},
            {'match': ['app.slice'], 'stdout': life % ('/user.slice/user-%d.slice/user@%d.service/app.slice' % (uid, uid))},
            {'match': ['user@%d.service' % uid], 'stdout': life % ('/user.slice/user-%d.slice/user@%d.service' % (uid, uid))},
            {'match': ['user-%d.slice' % uid], 'stdout': life_blank if scenario == 'B' else
             ('ControlGroup=/user.slice/user-%d.slice/../evil;x\nInvocationID=x\nActiveState=active\n' % uid
              if scenario == 'C' else life % ('/user.slice/user-%d.slice' % uid))}],
        'journalctl': [
            {'match': ['--list-boots', '--user'], **lb_user},
            {'match': ['--list-boots'], **lb_sys},
            {'match': ['-g'], 'exclude': [] if g_ok else ['--boot='], 'stdout': jl_window.splitlines(True)[0]},
            {'match': ['-g'], 'stderr': 'Compiled without pattern matching support\n', 'rc': 1},
            {'match': ['-o\x1fjson'], 'stdout': json.dumps({'MESSAGE': 'Started h5 scope', 'UNIT_RESULT': 'oom-kill'}) + '\n'},
            {'stdout': jl_window}],
        'dmesg': [{'stdout': '[Fri Oct 30 08:00:00 2026] Linux version fixture\n'
                             '[Fri Oct 30 23:44:59 2026] Out of memory: before the window %s\n'
                             '[Fri Oct 30 23:50:00 2026] Out of memory: Killed process 4242 (python)\n'
                             '[Fri Oct 30 23:55:00 2026] usb disconnect %s\n'
                             '[Sat Oct 31 00:01:29 2026] oom_reaper: reaped process 4242\n'
                             '[Sat Oct 31 00:10:01 2026] Out of memory: after the window %s\n' % (SENT, SENT, SENT)}],
    }
    response = {'ok': True, 'result': {'inflight_unwritten_bytes': 1073741824,
                                       'stages': {'autobot_h5': {'committed_bytes': 573636825088}},
                                       'reservations': [
                                           {'token': '675f6a5dba724b13a7c382cb01884083', 'state': 'CLOSED_RESIDUAL', 'actual_written_bytes': 10810093568},
                                           {'token': '611e9a08aea748da82d08b5ffd6a941d', 'state': 'CLOSED_RESIDUAL', 'component': SENT},
                                           {'token': '973eb53b534e4845af2ae608751484f2', 'state': 'HELD', 'component': SENT},
                                           {'token': 'e' * 32, 'state': 'ACTIVE', 'component': SENT}]}}
    return {'P': str(P), 'C': str(C), 'H5': str(H5), 'CG_ROOT': str(cg), 'sock': sock, 'fail': fail, 'spec': spec,
            'response': response, 'product': str(pdir), 'run_dir': str(rdir), 'mount': str(mount),
            'config_sha': hashlib.sha256(config).hexdigest(), 'config_bytes': config, 'root': str(root), 'links': [],
            'bind': sock, 'timezone': None, 'hooks': {}, 'sha_total_cap': None}


def replace_with_link(path, target, links):
    """path becomes a symlink to target; the old content, if any, is moved aside out of the way of the allow-list."""
    if os.path.lexists(path):
        os.rename(path, path + '.moved_aside')
    os.symlink(target, path)
    links.append(path)


def apply_variant(name, fx, uid):
    """The state each new scenario needs, on top of the plain fixture."""
    root, C, H5, r, p = fx['root'], fx['C'], fx['H5'], fx['run_dir'], fx['product']
    old_run, old_prod = C + '/train-s02-batch-0003/' + OLD_RUN, H5 + '/train-s02-batch-0003-autobot-full'
    old_log = C + '/driver-run-train-s02-batch-0002-1793324090620804401.stdout.log'
    cg_user = fx['CG_ROOT'] + '/user.slice/user-%d.slice' % uid
    cg_service = cg_user + '/user@%d.service' % uid
    links = fx['links']
    if name == 'S1':  # the product root is a link to old 0003
        replace_with_link(p, old_prod, links)
    elif name == 'S2':  # the run root is a link to old 0003
        replace_with_link(r, old_run, links)
    elif name == 'S3':  # the exact files and the files of the run dir are links; the config link holds the right bytes
        outside = root + '/outside'
        os.mkdir(outside)
        with open(outside + '/config.json', 'wb') as fh:
            fh.write(fx['config_bytes'])
        replace_with_link(C + '/' + DRIVER + '.stdout.log', old_log, links)
        replace_with_link(C + '/' + DRIVER + '.stderr.log', old_log, links)
        replace_with_link(C + '/serial_config_c2r_v4_1.json', outside + '/config.json', links)
        for name_ in ('BATCH_RECEIPT.json', 'plan_write.json', 'shell_write.stderr'):
            replace_with_link(r + '/' + name_, old_run + '/' + name_, links)
        replace_with_link(p + '/checker_plan.json', old_prod + '/checker_plan.json', links)
    elif name == 'S4':  # middle components: the batch dir and data/h5 are links; the names below them are right
        outside = root + '/outside'
        os.mkdir(outside)
        batch = C + '/train-s02-batch-0001'
        os.rename(batch, outside + '/batch')
        os.rename(H5, outside + '/h5')
        os.symlink(outside + '/batch', batch)
        os.symlink(outside + '/h5', H5)
        links.extend((batch, H5))
    elif name == 'S5':  # the ledger socket is a link
        fx['bind'] = fx['sock'] + '.real'
        os.symlink(fx['bind'], fx['sock'])
    elif name == 'S6':  # the control dir itself is a link
        outside = root + '/outside'
        os.mkdir(outside)
        os.rename(C, outside + '/control')
        os.symlink(outside + '/control', C)
        links.append(C)
    elif name == 'L':  # more entries than the listing limit, in both directories
        for i in range(5010):
            with open('%s/checker.%05d' % (p, i), 'wb') as fh:
                fh.write(b'0123456789')
            with open('%s/extra.%05d' % (r, i), 'wb') as fh:
                fh.write(b'0')
    elif name == 'W':  # each directory under the limit, together over it
        os.mkdir(r + '/subdir')
        for i in range(3000):
            with open('%s/extra.%05d' % (r, i), 'wb') as fh:
                fh.write(b'0')
            with open('%s/subdir/extra.%05d' % (r, i), 'wb') as fh:
                fh.write(b'0')
    elif name == 'H0':  # everything to check is obtained
        sized(p + '/checker.a', 100)
        sized(p + '/gate_report.json', 50)
    elif name == 'H1':  # the second file is over what is left of the budget, the third fits again
        fx['sha_total_cap'] = 100
        sized(p + '/checker.a', 60)
        sized(p + '/gate_report.json', 60)
        sized(p + '/expected_set.json', 10)
    elif name == 'H2':  # read failures: in the middle of the read, and at the open
        sized(p + '/checker.big', 3 * MIB)
        sized(p + '/checker.perm', 10)
        os.chmod(p + '/checker.perm', 0)
        sized(p + '/gate_report.json', 2)
        fx['hooks'][p + '/checker.big'] = {'eio_at': 2}
    elif name == 'H3':  # growth on the same inode, past the group budget; what it read leaves too little for the next
        fx['sha_total_cap'] = 3 * MIB
        sized(p + '/checker.grow', 2 * MIB)
        sized(p + '/gate_report.json', 2 * MIB)
        fx['hooks'][p + '/checker.grow'] = {'resize_to': 7 * MIB}
    elif name == 'H4':  # truncation; a rewrite of the same size
        sized(p + '/checker.trunc', 3 * MIB)
        sized(p + '/checker.touched', 2 * MIB)
        fx['hooks'][p + '/checker.trunc'] = {'resize_to': MIB}
        fx['hooks'][p + '/checker.touched'] = {'touch': True}
    elif name == 'H5':  # the same events on the fixed reads outside the group
        sized(r + '/plan_write.json', 3 * MIB)
        fx['hooks'][r + '/plan_write.json'] = {'resize_to': 4 * MIB}
        fx['hooks'][r + '/shell_write.stderr'] = {'eio_at': 1}
        fx['hooks'][r + '/BATCH_RECEIPT.json'] = {'resize_to': 8 * MIB, 'raw': False}
        fx['hooks'][p + '/checker_plan.json'] = {'resize_to': 4, 'raw': False}
    elif name == 'K':  # a small hash budget
        for i in range(40):
            with open('%s/checker.%05d' % (p, i), 'wb') as fh:
                fh.write(b'0123456789')
    elif name == 'T1':  # unreadable: product dir, batch dir, one cgroup level, the directory of the timezone file
        os.mkdir(root + '/noperm')
        os.chmod(root + '/noperm', 0)
        fx['timezone'] = root + '/noperm/timezone'
        os.unlink(cg_service + '/memory.swap.events')  # a real absence next to the failures
        os.chmod(cg_service + '/app.slice', 0)
        os.chmod(p, 0)
        os.chmod(C + '/train-s02-batch-0001', 0)
    elif name == 'T2':  # confirmed absent
        fx['timezone'] = root + '/timezone_absent'
        os.unlink(cg_user + '/memory.events.local')
        shutil.rmtree(p)
        shutil.rmtree(r)
    elif name == 'T3':  # listable, not searchable
        with open(p + '/gate_report.json', 'wb') as fh:
            fh.write(b'{}')
        os.chmod(p, 0o444)


def allowed_events(fx, uid):
    """The whole allow-list of the batch files: anything else touched under the fixture tree is a failure."""
    r, p, c = fx['run_dir'], fx['product'], fx['C']
    opens = {r + '/BATCH_RECEIPT.json', r + '/shell_write.stderr', r + '/plan_write.json', p + '/checker_plan.json',
             p + '/supervisor_receipt.json', p + '/supervisor_receipt_verify.json', p + '/checker.stdout.json',
             p + '/gate_report.json', p + '/expected_set.json', p + '/verification.json',
             c + '/' + DRIVER + '.stdout.log', c + '/' + DRIVER + '.stderr.log', c + '/serial_config_c2r_v4_1.json', fx['mount']}
    for rel in ('user.slice/user-%d.slice' % uid, 'user.slice/user-%d.slice/user@%d.service' % (uid, uid),
                'user.slice/user-%d.slice/user@%d.service/app.slice' % (uid, uid)):
        for name in ('memory.events', 'memory.events.local', 'memory.swap.events'):
            opens.add(fx['CG_ROOT'] + '/' + rel + '/' + name)
    return opens, {r, p, r + '/subdir'}


def audit_problems(fx, uid, root):
    opens, dirs = allowed_events(fx, uid)
    bad = []
    links = tuple(fx['links'])
    for event, path, mode in AUDIT['events']:
        if event == 'subprocess.Popen':
            continue
        if any(path == l or path.startswith(l + '/') for l in links):
            bad.append(('through a link', event, path))
        if event == 'open':
            if mode not in ('rb', 'r', 'None') and not path.endswith('.py'):
                bad.append(('mode', path, mode))
            named = os.path.dirname(path) == fx['product'] and os.path.basename(path).startswith('checker.')
            if path.startswith(str(root)) and path not in opens and not named:
                bad.append(('open', path))
        elif event in ('os.listdir', 'os.scandir') and path.startswith(str(root)) and path not in dirs:
            bad.append((event, path))
    return bad


def run_main(mod, fx, side):
    old_path, old_out = os.environ.get('PATH', ''), sys.stdout
    os.environ['PATH'] = str(side / 'bin') + ':' + old_path
    buf = io.StringIO()
    AUDIT['events'] = []
    AUDIT['on'] = True
    try:
        sys.stdout = buf
        mod.main()
    finally:
        AUDIT['on'] = False
        sys.stdout = old_out
        os.environ['PATH'] = old_path
    return buf.getvalue()


def patch(mod, fx):
    mod.P, mod.C, mod.H5, mod.CG_ROOT = fx['P'], fx['C'], fx['H5'], fx['CG_ROOT']
    mod.MOUNTINFO = fx['mount']
    mod.ENDPOINT = {'kind': 'unix', 'path': fx['sock']}
    mod.FAIL_WINDOW = fx['fail']
    mod.CONFIG_SHA256 = fx['config_sha']
    if fx.get('timezone'):
        mod.TIMEZONE_FILE = fx['timezone']


def run_scenario(name, out_dir):
    work = Path(tempfile.mkdtemp(prefix='cl90_fixture_%s_' % name))
    side = Path(tempfile.mkdtemp(prefix='cl90_side_%s_' % name))  # fake-command spec and call log live outside the fixture
    uid = os.getuid()
    boot_hex = open('/proc/sys/kernel/random/boot_id').read().strip().replace('-', '')
    fx = build(work, name, uid, boot_hex)
    apply_variant(name, fx, uid)
    (side / 'bin').mkdir()
    spec_path, calls_path = side / 'spec.json', side / 'calls.jsonl'
    spec_path.write_text(json.dumps(fx['spec']), encoding='utf-8')
    make_fakes(side / 'bin', spec_path, calls_path)
    got, thread = {}, None
    if name != 'M':
        got, thread = ledger_server(fx['bind'], fx['response'])
    before = tree_state(work)
    mod = load_remote()
    patch(mod, fx)
    if name == 'K':
        mod.SHA_TOTAL_CAP = 100
    if fx['sha_total_cap']:
        mod.SHA_TOTAL_CAP = fx['sha_total_cap']
    if fx['hooks']:
        mod.open = make_open(fx['hooks'])
    if name == 'M':  # the constants of the old batch, consistent among themselves, as a careless derivation would leave them
        mod.BATCH, mod.RUN = 'train-s02-batch-0003', OLD_RUN
        mod.UNIT = 'h5-train-s02-batch-0003-22dd2d1e'
        mod.UNIT_FULL = mod.UNIT + '.scope'
        mod.PRODUCT = 'train-s02-batch-0003-autobot-full'
        mod.TOKEN = '611e9a08aea748da82d08b5ffd6a941d'
        mod.RECEIPT_SHA256 = '9af605d4580b977043d7dc200d2f4f20b50b3c68da20d610a1b36abc128c957f'
    text = run_main(mod, fx, side)
    if thread is not None:
        thread.join(1 if name in NO_CONNECTION else 5)
    audit = audit_problems(fx, uid, work)
    after = tree_state(work)
    calls = [json.loads(l) for l in calls_path.read_text(encoding='utf-8').splitlines()]
    (Path(out_dir) / ('remote_fixture_%s.stdout.jsonl' % name)).write_bytes(text.encode('utf-8') if name not in ('B', 'L') else
                                                                           ''.join(l + '\n' for l in text.splitlines() if '"b64"' not in l and len(l) < 200000).encode('utf-8'))
    (Path(out_dir) / ('remote_fixture_%s.calls.jsonl' % name)).write_bytes(calls_path.read_bytes())
    (Path(out_dir) / ('remote_fixture_%s.audit.json' % name)).write_text(json.dumps(AUDIT['events'], indent=0), encoding='utf-8')
    rows, bad = [], 0
    for line in text.splitlines():
        try:
            rows.append(json.loads(line))
        except ValueError:
            bad += 1
    p = name + ': '
    check(p + 'every line is JSON', bad == 0 and rows, {'rows': len(rows), 'bad': bad})
    seen = []
    for r in rows:
        if r['section'] not in seen:
            seen.append(r['section'])
    check(p + 'sections in registered order', seen == ORDER, seen)
    check(p + 'last row is done', rows and rows[-1]['section'] == 'done', rows[-1] if rows else None)
    hooked_rel = {os.path.relpath(h, work) for h in fx['hooks']}  # resized or touched on purpose by the hook, not by the script
    tree_diff = sorted(x for x in set(before) ^ set(after) if x[0] not in hooked_rel)
    check(p + 'fixture tree unchanged (no new/changed/removed entry)', not tree_diff and len(before) == len(after),
          {'before': len(before), 'after': len(after), 'diff': tree_diff[:10]})
    check(p + 'no sentinel content in the output', SENT not in text, None)
    check(p + 'every command whitelisted', all(mod.allowed([c[0]] + c[1:]) for c in calls), [c[:3] for c in calls][:5])
    check(p + 'audit: opens and listings inside the allow-list, read modes only', not audit, audit[:10])
    by = lambda sec, it=None: [r for r in rows if r['section'] == sec and (it is None or r.get('item') == it)]
    opened = {e[1] for e in AUDIT['events'] if e[0] == 'open'}
    check(p + 'audit: 0.h5, file_list.pkl, provenance.jsonl, native.log never opened',
          not any(n in opened for n in (fx['product'] + '/0.h5', fx['product'] + '/file_list.pkl',
                                        fx['product'] + '/provenance.jsonl', fx['product'] + '/native.log')), None)
    # fix2 note, in every scenario that reaches the hash group
    sumrows, sharows = by('product_0001', 'named_hash_summary'), by('product_0001', 'named_sha')
    if name != 'M':
        summ = sumrows[0]
        unfinished = [r for r in sharows if r['sha_state'] != 'complete']
        check(p + 'hash group: bytes read are the sum of the rows, within the group budget', summ['bytes_read'] == sum(r['bytes_read'] for r in sharows)
              and summ['bytes_read'] <= mod.SHA_TOTAL_CAP and summ['bytes_cap_scope'].startswith('this named-file hash group only'), summ['bytes_read'])
        check(p + 'hash group: a SHA only with a complete row; every other row has its reason', all((r['sha256'] is not None) == (r['sha_state'] == 'complete') == (r['complete'] is True) for r in sharows)
              and all(r['incomplete_reason'] for r in unfinished), [(r['name'], r['sha_state'], r['incomplete_reason']) for r in unfinished][:5])
        check(p + 'hash group: complete true only if nothing is unfinished, unhashed or unlisted',
              summ['complete'] == (not unfinished and summ['matched_not_hashed'] == 0 and summ['listing_problem'] is None), {k: summ[k] for k in ('complete', 'matched_not_hashed', 'listing_problem', 'incomplete_reason_counts')})
    sha_of = lambda n: [r for r in sharows if r.get('name') == n][0]
    if name == 'H0':
        check(p + 'all obtained: both rows complete with the right SHA and bytes', sha_of('checker.a')['sha256'] == hashlib.sha256(b'x' * 100).hexdigest() and sha_of('checker.a')['bytes_read'] == 100
              and sha_of('gate_report.json')['sha256'] == hashlib.sha256(b'x' * 50).hexdigest() and sha_of('gate_report.json')['bytes_read'] == 50, None)
        check(p + 'all obtained: summary complete, no reasons, 150 bytes', summ['complete'] is True and summ['bytes_read'] == 150 and summ['bytes_hashed'] == 150 and summ['incomplete'] == [] and summ['incomplete_reason_counts'] == {}, summ)
    if name == 'H1':
        g = sha_of('gate_report.json')
        check(p + 'over the remaining budget: stat only, no SHA, reason, nothing read', g['state'] == 'present' and g['sha_state'] == 'not_checked' and g['sha256'] is None and not g['complete']
              and g['incomplete_reason'] == 'over_remaining_budget' and g['bytes_read'] == 0 and g['size'] == 60, g)
        check(p + 'over the remaining budget: the file was not opened', fx['product'] + '/gate_report.json' not in opened, None)
        check(p + 'over the remaining budget: a later file that fits is still hashed', sha_of('expected_set.json')['sha_state'] == 'complete' and sha_of('checker.a')['sha_state'] == 'complete', None)
        check(p + 'over the remaining budget: summary not complete, names the file and the reason, 70 bytes', summ['complete'] is False and summ['incomplete'] == [{'name': 'gate_report.json', 'reason': 'over_remaining_budget'}]
              and summ['incomplete_reason_counts'] == {'over_remaining_budget': 1} and summ['bytes_read'] == 70 and summ['bytes_hashed'] == 70, summ)
    if name == 'H2':
        b = sha_of('checker.big')
        check(p + 'read failure mid-file: read_failed, errno 5, no SHA, bytes counted', b['state'] == 'read_failed' and b.get('errno') == 5 and b['sha_state'] == 'read_failed' and b['sha256'] is None and not b['complete']
              and b['incomplete_reason'] == 'read_failed' and b['bytes_read'] == MIB == fx['hooks'][fx['product'] + '/checker.big']['bytes_really_read'], b)
        o = sha_of('checker.perm')
        check(p + 'read failure at the open: read_failed, errno 13, no SHA, 0 bytes', o['state'] == 'read_failed' and o.get('errno') == 13 and o['sha256'] is None and o['incomplete_reason'] == 'read_failed' and o['bytes_read'] == 0, o)
        check(p + 'read failure: a later file is still hashed; summary not complete; the failed bytes count', sha_of('gate_report.json')['sha_state'] == 'complete' and summ['complete'] is False
              and summ['incomplete_reason_counts'] == {'read_failed': 2} and summ['bytes_read'] == MIB + 2 and summ['bytes_hashed'] == 2, summ)
    if name == 'H3':
        g = sha_of('checker.grow')
        act = fx['hooks'][fx['product'] + '/checker.grow']
        check(p + 'growth on the same inode: no SHA, reason changed_during_read, new size reported', g['state'] == 'read_failed' and g['sha_state'] == 'read_failed' and g['sha256'] is None and not g['complete']
              and g['incomplete_reason'] == 'changed_during_read' and g['size'] == 2 * MIB and g['size_after_read'] == 7 * MIB, g)
        check(p + 'growth on the same inode: the read stops at the earlier size; bytes really read equal bytes reported', g['bytes_read'] == 2 * MIB == act['bytes_really_read'], act)
        n = sha_of('gate_report.json')
        check(p + 'growth: the bytes of the read without a SHA count; the next file is over what is left', n['incomplete_reason'] == 'over_remaining_budget' and n['bytes_read'] == 0, n)
        check(p + 'growth: summary not complete; 2 MiB read, 0 in complete SHAs, within the 3 MiB budget', summ['complete'] is False and summ['bytes_read'] == 2 * MIB and summ['bytes_hashed'] == 0
              and summ['incomplete_reason_counts'] == {'changed_during_read': 1, 'over_remaining_budget': 1}, summ)
    if name == 'H4':
        t, u = sha_of('checker.trunc'), sha_of('checker.touched')
        check(p + 'truncation: no SHA, bytes really read reported', t['sha256'] is None and t['incomplete_reason'] == 'changed_during_read' and t['bytes_read'] == MIB == fx['hooks'][fx['product'] + '/checker.trunc']['bytes_really_read'] and t['size_after_read'] == MIB, t)
        check(p + 'same-size rewrite: no SHA', u['sha256'] is None and u['incomplete_reason'] == 'changed_during_read' and u['bytes_read'] == 2 * MIB, u)
        check(p + 'truncation and rewrite: summary not complete', summ['complete'] is False and summ['incomplete_reason_counts'] == {'changed_during_read': 2}, summ)
    if name == 'H5':
        pl = by('batch_control_dir', 'plan_write.json')[0]
        check(p + 'plan_write.json grown: no SHA, not equal to the registered value', pl['sha256'] is None and pl['equal_to_registered'] is False and pl['incomplete_reason'] == 'changed_during_read' and pl['bytes_read'] == 3 * MIB, pl.get('incomplete_reason'))
        se = by('batch_control_dir', 'shell_write.stderr sha')[0]
        check(p + 'shell_write.stderr read failure: no SHA', se['sha256'] is None and se['state'] == 'read_failed' and se.get('errno') == 5, se.get('error'))
        rx = by('batch_control_dir', 'BATCH_RECEIPT.json')
        hdr = [r for r in rx if r.get('kind') == 'chunked_header'][0]
        sc = [r for r in rx if r.get('kind') == 'sha_check'][0]
        check(p + 'receipt grown: not complete, no whole-file SHA, reference table skipped', hdr['changed_during_read'] and not hdr['complete'] and sc['sha256_whole_file'] is None and sc['equal_to_registered'] is False
              and by('batch_control_dir', 'receipt_references')[0].get('skipped'), sc)
        cp = by('product_0001', 'checker_plan.json')[0]
        check(p + 'checker_plan.json truncated: not complete, no whole-file SHA', cp['changed_during_read'] and not cp['complete'] and cp['sha256_whole_file'] is None, cp.get('sha256_whole_file'))
    if name == 'T2':
        check(p + 'root confirmed absent: nothing left to check, summary complete', summ['complete'] is True and summ['listing_problem'] is None and summ['files_attempted'] == 0, summ)
    if name == 'T1':
        check(p + 'listing failed: summary not complete, listing_read_failed', summ['complete'] is False and summ['listing_problem'] == 'listing_read_failed', summ)
    if name == 'S1':
        check(p + 'listing refused: summary not complete, listing_not_checked', summ['complete'] is False and summ['listing_problem'] == 'listing_not_checked', summ)
    if name == 'L':
        check(p + 'listing truncated: summary not complete, listing_truncated; the reason counted for the unhashed', summ['complete'] is False and summ['listing_problem'] == 'listing_truncated'
              and summ['incomplete_reason_counts']['hash_group_limit_reached'] == summ['matched_not_hashed'] and len(summ['incomplete']) == 32, summ['incomplete_reason_counts'])
    if name == 'A':
        check(p + 'refused links, FIFO and a read failure: summary not complete with their reasons', summ['complete'] is False and summ['incomplete_reason_counts'] == {'read_failed': 1, 'refused': 3}, summ['incomplete_reason_counts'])
    if name == 'B':
        check(p + 'a file above the per-file cap: reason over_file_cap', sha_of('checker.stdout.json')['incomplete_reason'] == 'over_file_cap' and summ['complete'] is False, summ['incomplete_reason_counts'])
    # fix note items 3 and 4, in every scenario
    errors = [r for r in rows if 'error' in r]
    check(p + 'every error row carries a state; only ENOENT is confirmed_absent', all(r.get('state') in STATES for r in errors)
          and all((r['state'] == 'confirmed_absent') == (r.get('errno') == 2) for r in errors), [(r.get('item'), r.get('state'), r.get('errno')) for r in errors][:8])
    named_rows = by('product_0001', 'named_presence')
    check(p + 'named files: exists false only with confirmed_absent; exists null unless checked',
          all(r['state'] in STATES and (r['exists'] is False) == (r['state'] == 'confirmed_absent')
              and (r['exists'] is None) == (r['state'] in ('read_failed', 'not_checked')) for r in named_rows), [(r['pattern'], r['state'], r['exists']) for r in named_rows][:5])
    check(p + 'no timedatectl: not called, not a row, refused by the whitelist',
          not any(e[0] == 'subprocess.Popen' and 'timedatectl' in e[1] for e in AUDIT['events']) and not by('identity_time', 'timedatectl')
          and not mod.allowed(['timedatectl', 'show']), None)
    if name in LEDGER_OK:
        check(p + 'ledger request bytes', got.get('request') == b'{"op": "status"}\n', repr(got.get('request')))
        led = by('ledger_status')[0]
        check(p + 'ledger: only the row of this token and the autobot_h5 summary',
              [r['token'] for r in led['token_rows']] == ['675f6a5dba724b13a7c382cb01884083'] and led['token_row_state'] == 'present'
              and led['stages_autobot_h5'] == {'committed_bytes': 573636825088} and 'inflight_unwritten_bytes' not in led
              and 'non_terminal_counts_by_state' not in led, led.get('token_rows'))
    if name != 'M':
        us = by('unit_state', 'scope')[0]
        check(p + 'unit state queried by the full scope name', UNIT_FULL in us['argv'], us['argv'])
    if name not in ('M', 'S3', 'S6'):
        dl = by('driver_logs', DRIVER + '.stdout.log')[0]
        check(p + 'driver log: only lines of this batch kept', dl['lines_kept'] == 2 and all('train-s02-batch-0001' in l for l in dl['lines'])
              and dl['lines_other_batches_or_no_batch'] > 0, {k: dl.get(k) for k in ('lines_kept', 'lines_other_batches_or_no_batch')})
    if name in NO_CONNECTION:
        check(p + 'ledger socket not contacted', 'request' not in got, repr(got))
        led = by('ledger_status')[0]
        check(p + 'ledger section refused and recorded, not_checked', led.get('refused') and led['state'] == 'not_checked', led.get('error'))
    linkerr = lambda r: bool(r.get('refused')) and r['state'] == 'not_checked' and 'unauthorized symlink component' in r.get('error', '')
    if name == 'S1':
        check(p + 'product root link: listing refused', linkerr(by('product_0001', 'stat_table')[0]), by('product_0001', 'stat_table')[0].get('error'))
        check(p + 'product root link: checker_plan.json refused', linkerr(by('product_0001', 'checker_plan.json')[0]), None)
        check(p + 'product root link: every named file not_checked, none hashed', all(r['state'] == 'not_checked' and r['exists'] is None for r in named_rows)
              and len(named_rows) == 5 and not by('product_0001', 'named_sha') and by('product_0001', 'named_hash_summary')[0]['files_attempted'] == 0, [r['state'] for r in named_rows])
    if name == 'S2':
        check(p + 'run root link: listing refused', linkerr(by('batch_control_dir', 'listing')[0]), by('batch_control_dir', 'listing')[0].get('error'))
        for it in ('BATCH_RECEIPT.json', 'plan_write.json', 'shell_write.stderr', 'shell_write.stderr sha'):
            check(p + 'run root link: %s refused' % it, linkerr(by('batch_control_dir', it)[0]), by('batch_control_dir', it)[0].get('error'))
        check(p + 'run root link: reference table not_checked', by('batch_control_dir', 'receipt_references')[0]['state'] == 'not_checked', None)
    if name == 'S3':
        check(p + 'exact driver stdout log link: refused', linkerr(by('driver_logs', DRIVER + '.stdout.log')[0]), by('driver_logs', DRIVER + '.stdout.log')[0].get('error'))
        check(p + 'exact driver stderr log link: refused', linkerr(by('driver_logs', DRIVER + '.stderr.log')[0]), by('driver_logs', DRIVER + '.stderr.log')[0].get('error'))
        check(p + 'exact config link holding the right bytes: refused', 'unauthorized symlink component' in by('ledger_status')[0].get('error', ''), by('ledger_status')[0].get('error'))
        for it in ('BATCH_RECEIPT.json', 'plan_write.json', 'shell_write.stderr'):
            check(p + 'run dir file link %s: refused' % it, linkerr(by('batch_control_dir', it)[0]), by('batch_control_dir', it)[0].get('error'))
        check(p + 'checker_plan.json link: refused', linkerr(by('product_0001', 'checker_plan.json')[0]), None)
    if name == 'S4':
        check(p + 'middle component link above the run dir: refused', linkerr(by('batch_control_dir', 'listing')[0]) and linkerr(by('batch_control_dir', 'BATCH_RECEIPT.json')[0]), by('batch_control_dir', 'listing')[0].get('error'))
        check(p + 'data/h5 link above the product root: refused', linkerr(by('product_0001', 'stat_table')[0]) and linkerr(by('product_0001', 'checker_plan.json')[0]), by('product_0001', 'stat_table')[0].get('error'))
    if name == 'S5':
        check(p + 'ledger socket link: the error names the link', 'unauthorized symlink component' in by('ledger_status')[0].get('error', ''), by('ledger_status')[0].get('error'))
    if name == 'S6':
        check(p + 'control dir link: driver log, run dir, ledger all refused', linkerr(by('driver_logs', DRIVER + '.stdout.log')[0]) and linkerr(by('batch_control_dir', 'listing')[0])
              and 'unauthorized symlink component' in by('ledger_status')[0].get('error', ''), None)
    if name == 'L':
        tb, ls = by('product_0001', 'stat_table')[0], by('batch_control_dir', 'listing')[0]
        check(p + 'stat table stops at 5,000; the rest is unknown; no whole-directory sum', tb['entry_count'] == 5000 and tb['cap_hit'] and not tb['complete']
              and tb['entries_unexamined'] == 'unknown' and tb['logical_bytes_sum_files'] is None and tb['logical_bytes_sum_examined'] > 0, {k: tb.get(k) for k in ('entry_count', 'cap_hit')})
        check(p + 'run dir listing stops at 5,000; the rest is unknown', len(ls['entries']) == 5000 and ls['cap_hit'] and not ls['complete'] and ls['entries_unexamined'] == 'unknown', len(ls['entries']))
        hits = [r for r in named_rows if r['pattern'] == 'checker.*'][0]
        check(p + 'matches bounded: at most 32 names output, not complete', len(hits['matches']) == 32 and hits['matches_in_examined_entries'] > 32 and not hits['complete'] and hits['entries_unexamined'] == 'unknown', hits['matches_in_examined_entries'])
        sha_rows = by('product_0001', 'named_sha')
        summ = by('product_0001', 'named_hash_summary')[0]
        check(p + 'hashing bounded: 32 files, the others counted as not_checked', len(sha_rows) == 32 and summ['files_attempted'] == 32
              and summ['matched_not_hashed'] == hits['matches_in_examined_entries'] - 32 and summ['state_of_not_hashed'] == 'not_checked' and not summ['complete'], summ)
        none = [r for r in named_rows if r['pattern'] != 'checker.*']
        check(p + 'a name not among the examined entries is not_checked, not absent', all(not r['matches'] and r['state'] == 'not_checked' and r['exists'] is None for r in none), [r['state'] for r in none])
        check(p + 'opens under the product bounded', sum(1 for e in AUDIT['events'] if e[0] == 'open' and os.path.dirname(e[1]) == fx['product']) <= 33, None)
        check(p + 'total output bounded (< 3 MiB)', len(text) < 3 * 1024 * 1024, len(text))
    if name == 'W':
        ls = by('batch_control_dir', 'listing')[0]
        check(p + 'recursive listing stops at 5,000 in total, across directories; the rest is unknown', len(ls['entries']) == 5000 and ls['cap_hit'] and not ls['complete']
              and ls['entries_unexamined'] == 'unknown', len(ls['entries']))
    if name == 'K':
        summ = by('product_0001', 'named_hash_summary')[0]
        check(p + 'hash byte budget stops the hashing; the rest counted', summ['bytes_hashed'] == 100 and summ['files_attempted'] == 10 and summ['matched_not_hashed'] == 30 and not summ['complete'], summ)
        hits = [r for r in named_rows if r['pattern'] == 'checker.*'][0]
        check(p + 'complete listing, but rows over the cap: names not complete', hits['state'] == 'present' and len(hits['matches']) == 32 and not hits['complete'], None)
        none = [r for r in named_rows if r['pattern'] != 'checker.*']
        check(p + 'complete listing: a missing name is confirmed_absent', all(r['state'] == 'confirmed_absent' for r in none), None)
    if name == 'T1':
        tb = by('product_0001', 'stat_table')[0]
        check(p + 'product dir unreadable: listing read_failed, errno 13', tb['state'] == 'read_failed' and tb.get('errno') == 13, tb.get('error'))
        check(p + 'product dir unreadable: every named file read_failed, none exists:false', len(named_rows) == 5 and all(r['state'] == 'read_failed' and r['exists'] is None and r['reason'] for r in named_rows), [r['state'] for r in named_rows])
        check(p + 'product dir unreadable: checker_plan.json read_failed', by('product_0001', 'checker_plan.json')[0]['state'] == 'read_failed', None)
        for it in ('listing', 'BATCH_RECEIPT.json', 'plan_write.json', 'shell_write.stderr'):
            check(p + 'batch dir unreadable: %s read_failed' % it, by('batch_control_dir', it)[0]['state'] == 'read_failed', by('batch_control_dir', it)[0].get('error'))
        app, svc = by('cgroup_counts', 'app_slice')[0]['files'], by('cgroup_counts', 'user_service')[0]['files']
        check(p + 'cgroup level unreadable: all three files read_failed, exists null, errno 13', all(app[f]['state'] == 'read_failed' and app[f]['exists'] is None and app[f]['errno'] == 13 for f in app) and len(app) == 3, app)
        check(p + 'a really missing cgroup file next to them: confirmed_absent', svc['memory.swap.events']['state'] == 'confirmed_absent' and svc['memory.swap.events']['exists'] is False, svc['memory.swap.events'])
        tz = by('identity_time', '/etc/timezone')[0]
        check(p + 'timezone behind an unreadable dir: read_failed, not absent', tz['state'] == 'read_failed' and tz['exists'] is None, tz)
    if name == 'T2':
        tb = by('product_0001', 'stat_table')[0]
        check(p + 'product root absent: listing confirmed_absent', tb['state'] == 'confirmed_absent' and tb.get('errno') == 2, tb.get('error'))
        check(p + 'product root absent: every named file confirmed_absent', len(named_rows) == 5 and all(r['state'] == 'confirmed_absent' and r['exists'] is False for r in named_rows), None)
        check(p + 'run dir absent: listing confirmed_absent', by('batch_control_dir', 'listing')[0]['state'] == 'confirmed_absent', None)
        tz = by('identity_time', '/etc/timezone')[0]
        check(p + 'timezone file absent: confirmed_absent', tz['state'] == 'confirmed_absent' and tz['exists'] is False, tz)
        loc = by('cgroup_counts', 'user_slice')[0]['files']['memory.events.local']
        check(p + 'cgroup file absent: confirmed_absent', loc['state'] == 'confirmed_absent' and loc['exists'] is False, loc)
    if name == 'T3':
        tb = by('product_0001', 'stat_table')[0]
        check(p + 'listable, not searchable: names kept, each row read_failed, no sum', tb['state'] == 'present' and tb['entry_count'] > 0 and all(r.get('state') == 'read_failed' for r in tb['entries'])
              and tb['logical_bytes_sum_files'] is None, tb['entry_count'])
        gate = [r for r in named_rows if r['pattern'] == 'gate_report.json'][0]
        check(p + 'listable, not searchable: a listed name is present, its hash read_failed', gate['state'] == 'present' and by('product_0001', 'named_sha')[0]['state'] == 'read_failed', None)
    if name == 'A':
        ds = by('driver_logs', DRIVER + '.stdout.log')[0]
        check(p + 'driver stdout row states its scope', 'whole driver run' in ds['scope'] and 'train-s02-batch-0001' in ds['scope'], ds.get('scope'))
        cp = by('product_0001', 'checker_plan.json')[0]
        check(p + 'success: checker_plan.json complete, whole-file SHA, no cap', cp['complete'] and not cp['cap_hit'] and 'READ_ONLY' in cp['text']
              and cp['sha256_whole_file'] == hashlib.sha256(b'{"mode": "READ_ONLY_PRODUCTION", "batches": []}').hexdigest(), cp.get('retrieved_bytes'))
        miss = by('driver_logs', DRIVER + '.stderr.log')[0]
        check(p + 'missing: driver stderr.log -> error recorded, run continued', miss.get('errno') == 2 and 'FileNotFoundError' in miss['error'], miss.get('error'))
        ev = [r for r in by('product_0001', 'named_presence') if r['pattern'] == 'expected_set.json'][0]
        check(p + 'missing: expected_set.json recorded as absent', ev['exists'] is False and ev['matches'] == [], ev)
        perm = by('batch_control_dir', 'plan_write.json')[0]
        check(p + 'permission: plan_write.json PermissionError recorded verbatim', perm.get('errno') == 13 and perm['error'].startswith('PermissionError(13'), perm.get('error'))
        nperm = [r for r in by('product_0001', 'named_sha') if r.get('name') == 'supervisor_receipt_verify.json'][0]
        check(p + 'permission: named product file recorded, not fatal', nperm.get('errno') == 13, nperm.get('error'))
        appcg = by('cgroup_counts', 'app_slice')[0]
        check(p + 'permission: cgroup memory.swap.events PermissionError recorded', appcg['files']['memory.swap.events'].get('errno') == 13, appcg['files']['memory.swap.events'])
        sw = by('batch_control_dir', 'shell_write.stderr')[0]
        check(p + 'over-cap: shell_write.stderr tail 64 KiB, complete false, cap_hit true, no whole SHA from the tail',
              sw['cap_hit'] and not sw['complete'] and sw['head_or_tail'] == 'tail' and sw['retrieved_bytes'] == 65536
              and sw['size'] == 100 * 1024 + 18 and sw['text'].endswith('LAST STDERR LINE\n') and sw['sha256_whole_file'] is None,
              {k: sw.get(k) for k in ('size', 'retrieved_bytes', 'cap_hit')})
        swsha = by('batch_control_dir', 'shell_write.stderr sha')[0]
        check(p + 'shell_write.stderr: whole-file SHA from its own bounded read', swsha['complete'] and len(swsha['sha256']) == 64, swsha.get('size'))
        rx = by('batch_control_dir', 'BATCH_RECEIPT.json')
        hdr = [r for r in rx if r.get('kind') == 'chunked_header'][0]
        check(p + 'BATCH_RECEIPT small: complete, 1 part', hdr['complete'] and hdr['parts'] == 1, hdr['retrieved_bytes'])
        refs = by('batch_control_dir', 'receipt_references')[0]
        classes = {r['value']: r['class'] for r in refs['references']}
        check(p + 'receipt quoting old 0003 / 0003-r2 / sample-gate / a scene: out of bounds, not followed',
              all(classes.get(v) == 'out_of_bounds_not_followed' for k, v in json.loads(open(fx['run_dir'] + '/BATCH_RECEIPT.json').read())['quoted'].items()
                  if k in ('old', 'r2', 'prefix', 'scene')) and refs['class_counts'].get('out_of_bounds_not_followed', 0) >= 4,
              refs['class_counts'])
        check(p + 'receipt quoting 0.h5 -> never_read; native.log -> in scope, not on the list; plan -> on the list',
              classes.get(fx['product'] + '/0.h5') == 'never_read' and classes.get(fx['product'] + '/native.log') == 'in_scope_not_on_read_list'
              and classes.get(fx['run_dir'] + '/plan_write.json') == 'on_read_list' and classes.get(fx['product']) == 'scope_root', None)
        gr = [r for r in by('product_0001', 'named_sha') if r.get('name') == 'gate_report.json'][0]
        check(p + 'symlink gate_report.json -> old 0003: refused and recorded', gr.get('refused') and 'unauthorized symlink component' in gr['error'], gr.get('error'))
        cs = [r for r in by('product_0001', 'named_sha') if r.get('name') == 'checker.stdout.json'][0]
        check(p + 'symlink checker.stdout.json -> 0.h5: refused, never read', cs.get('refused') and 'unauthorized symlink component' in cs['error'], cs.get('error'))
        ff = [r for r in by('product_0001', 'named_sha') if r.get('name') == 'checker.stderr'][0]
        check(p + 'FIFO checker.stderr: refused without blocking', ff.get('refused') and 'not a regular file' in ff['error'], ff.get('error'))
        table = by('product_0001', 'stat_table')[0]
        names = {r['name']: r for r in table['entries']}
        check(p + 'stat table lists every entry without reading it, symlinks marked', '0.h5' in names and names['gate_report.json']['symlink'] and 'mtime_ns' in names['0.h5'], sorted(names))
        listing = by('batch_control_dir', 'listing')[0]
        check(p + 'run dir listing: names, sizes, mtimes; a file not on the list only listed',
              {e['rel'] for e in listing['entries']} >= {'BATCH_RECEIPT.json', 'not_listed.txt'} and all('size' in e and 'mtime_ns' in e for e in listing['entries']), None)
        rels = {e['rel']: e for e in listing['entries']}
        check(p + 'run dir listing: into a real directory, a link is listed and not followed', 'subdir/inner.txt' in rels and rels['linkdir']['type'] == 'symlink'
              and not any(k.startswith('linkdir/') for k in rels), sorted(rels))
        bb = by('boot_binding', 'determination')[0]
        check(p + 'boot: current boot bound', bb['failure_boot'] == boot_hex and bb['failure_boot_is_current'], bb.get('reason'))
        ju = by('journal_user', 'window_unit_or_keywords')[0]
        check(p + 'journal: cross-day window, -g, --boot bound', '-g' in ju['argv'] and '--boot=' + boot_hex in ju['argv'] and not ju.get('g_fallback')
              and ju['argv'][ju['argv'].index('--since') + 1] == '2026-10-30 23:45:00' and ju['argv'][ju['argv'].index('--until') + 1] == '2026-10-31 00:10:00', ju['argv'])
        uj = by('journal_user', 'unit_json')[0]
        check(p + 'journal: unit query uses the full scope name', '--user-unit=' + UNIT_FULL in uj['argv'], uj['argv'])
        jc = [c for c in calls if c[0] == 'journalctl' and '--list-boots' not in c]
        check(p + 'all journal queries carry the same cross-day window; every log query but the unit one has -g',
              all('2026-10-30 23:45:00' in c and '2026-10-31 00:10:00' in c for c in jc) and len(jc) == 6
              and all('-g' in c for c in jc if not any(a.startswith('--user-unit=') for a in c)), [c[1:4] for c in jc])
        dm = by('journal_system', 'dmesg')[0]
        check(p + 'dmesg: only in-window keyword lines kept across midnight, earliest stamp recorded',
              dm['lines'] == ['[Fri Oct 30 23:50:00 2026] Out of memory: Killed process 4242 (python)',
                              '[Sat Oct 31 00:01:29 2026] oom_reaper: reaped process 4242']
              and dm['earliest_buffer_timestamp'] == 'Fri Oct 30 08:00:00 2026' and dm['stdout_lines_total'] == 6, dm.get('lines'))
        mi = by('comparability', 'mountinfo_cgroup2')[0]
        check(p + 'mountinfo: cgroup2 line whole, other lines not kept, no memory_localevents, marked as current observation',
              len(mi['cgroup2_lines']) == 1 and 'nsdelegate' in mi['cgroup2_lines'][0]['super_options'] and mi['memory_localevents_present'] is False
              and mi['mountinfo_lines_total'] == 2 and 'current observation only' in mi['note'], mi.get('cgroup2_lines'))
        lf = by('comparability', 'lifecycle_user_service')[0]
        check(p + 'lifecycle: each field recorded with its source command', lf['fields'].get('InvocationID') and lf['argv'][:2] == ['systemctl', 'show'] and lf['blank_fields'] == [], lf.get('fields'))
        la = by('comparability', 'lifecycle_app_slice')[0]
        check(p + 'lifecycle: app.slice through the user manager', la['argv'][:3] == ['systemctl', '--user', 'show'], la.get('argv'))
        cnt = by('cgroup_counts', 'user_service')[0]
        check(p + 'counts: all fields kept and parsed, source ControlGroup',
              cnt['files']['memory.events']['parsed'] == {'low': '0', 'high': '0', 'max': '714714', 'oom': '152', 'oom_kill': '12', 'oom_group_kill': '0'}
              and set(cnt['files']) == {'memory.events', 'memory.events.local', 'memory.swap.events'} and cnt['path_source'] == 'ControlGroup', cnt['files'].get('memory.events'))
        refused = []
        for argv in (['systemctl', '--user', 'kill', 'x'], ['systemctl', 'stop', 'x'], ['rm', '-rf', '/tmp/x'], ['journalctl', '--vacuum-size=1'],
                     ['dmesg', '-C'], ['sh', '-c', 'true'], ['oomctl', 'dump'], ['free', '-b'], ['unshare', '--version'], ['systemctl', '--user', 'list-units'],
                     ['timedatectl', 'show']):
            try:
                mod.run_cmd(argv)
                refused.append((argv, False))
            except ValueError:
                refused.append((argv, True))
        check(p + 'whitelist refuses non-listed commands', all(ok for _, ok in refused), refused)
    if name == 'B':
        rx = by('batch_control_dir', 'BATCH_RECEIPT.json')
        hdr = [r for r in rx if r.get('kind') == 'chunked_header'][0]
        parts = [r for r in rx if 'part' in r]
        data = b''.join(base64.b64decode(r['b64']) for r in parts)
        fixture = open(fx['run_dir'] + '/BATCH_RECEIPT.json', 'rb').read()
        check(p + 'over-cap: BATCH_RECEIPT 2 MiB head in 32 parts, complete false, cap_hit true',
              hdr['cap_hit'] and not hdr['complete'] and hdr['head_or_tail'] == 'head' and hdr['parts'] == 32
              and len(parts) == 32 and data == fixture[:2 * 1024 * 1024] and hdr['size'] == len(fixture)
              and all(hashlib.sha256(base64.b64decode(r['b64'])).hexdigest() == r['sha256'] for r in parts),
              {k: hdr.get(k) for k in ('size', 'retrieved_bytes', 'parts')})
        sc = [r for r in rx if r.get('kind') == 'sha_check'][0]
        check(p + 'over-cap: no whole-file SHA claimed; reference table skipped', sc['sha256_whole_file'] is None and not sc['complete']
              and by('batch_control_dir', 'receipt_references')[0].get('skipped'), sc)
        dl = by('driver_logs', DRIVER + '.stdout.log')[0]
        check(p + 'over-cap: driver log tail 2 MiB, batch lines still found', dl['cap_hit'] and dl['head_or_tail'] == 'tail' and dl['retrieved_bytes'] == 2 * 1024 * 1024, dl.get('size'))
        cs = [r for r in by('product_0001', 'named_sha') if r.get('name') == 'checker.stdout.json'][0]
        check(p + 'over-cap: SHA above its cap not computed, complete false', cs['sha256'] is None and cs['cap_hit'] and not cs['complete'], cs.get('size'))
        de = by('driver_logs', DRIVER + '.stderr.log')[0]
        check(p + 'driver stderr row: shared log of the whole run, not a log of this batch alone', 'shared by the whole driver run' in de['scope'] and 'not a log of batch train-s02-batch-0001 alone' in de['scope']
              and de['head_or_tail'] == 'tail', de.get('scope'))
        sr = [r for r in by('product_0001', 'named_sha') if r.get('name') == 'supervisor_receipt.json'][0]
        check(p + 'named file present: SHA only, content not output', sr['complete'] and 'text' not in sr, sr.get('sha256'))
        bb = by('boot_binding', 'determination')[0]
        check(p + 'boot undetermined', bb['failure_boot'] == 'undetermined', bb.get('reason'))
        for sec in ('journal_user', 'journal_system'):
            r = by(sec)
            check(p + '%s skipped: failure_boot undetermined' % sec, len(r) == 1 and r[0].get('skipped') and r[0]['reason'] == 'failure_boot undetermined', r)
        check(p + 'no journalctl query beyond list-boots', all(c[0] != 'journalctl' or '--list-boots' in c for c in calls),
              [c for c in calls if c[0] == 'journalctl'])
        check(p + 'no dmesg call', all(c[0] != 'dmesg' for c in calls), None)
        mi = by('comparability', 'mountinfo_cgroup2')[0]
        check(p + 'mountinfo: memory_localevents present is reported', mi['memory_localevents_present'] is True, mi.get('cgroup2_lines'))
        lf = by('comparability', 'lifecycle_user_slice')[0]
        check(p + 'lifecycle: empty fields stay empty and are listed; nothing filled in', lf['fields']['InvocationID'] == '' and lf['fields']['ActiveEnterTimestamp'] == ''
              and lf['blank_fields'] == ['ActiveEnterTimestamp', 'InvocationID'] and 'not inferred' in lf['note'], lf.get('fields'))
    if name == 'C':
        bb = by('boot_binding', 'determination')[0]
        check(p + 'boot: earlier covering boot bound, not current', bb['failure_boot'] == 'ab' * 16 and not bb['failure_boot_is_current'], bb.get('reason'))
        ju = by('journal_user', 'window_unit_or_keywords')[0]
        check(p + '-g unavailable -> script filter, unmatched lines counted not kept',
              ju.get('g_fallback') and ju['script_filter'] and ju['lines_kept'] == 1 and ju['stdout_lines_total'] == 2
              and '-g' not in ju['argv'], {k: ju.get(k) for k in ('lines_kept', 'stdout_lines_total')})
        dm = by('journal_system', 'dmesg')[0]
        check(p + 'dmesg skipped (failure boot is not the current boot)', dm.get('skipped') and 'inherited rule 2' in dm['reason'], dm.get('reason'))
        check(p + 'no dmesg call', all(c[0] != 'dmesg' for c in calls), None)
        us = by('cgroup_counts', 'user_slice')[0]
        check(p + 'ControlGroup failing the inherited check -> level skipped with raw value', us.get('skipped') and '..' in us['raw_value'], us.get('raw_value'))
    if name == 'M':
        bd = by('binding')[0]
        check(p + 'binding row reports the identity problem', bd['identity_ok'] is False and bd['problems'], bd.get('problems'))
        for sec in ('batch_control_dir', 'driver_logs', 'unit_state', 'product_0001', 'journal_user', 'journal_system', 'ledger_status'):
            r = by(sec)
            check(p + '%s refused with the old 0003 identity' % sec, len(r) == 1 and r[0].get('refused'), r[:1])
        touched = [e for e in AUDIT['events'] if e[0] != 'subprocess.Popen' and e[1].startswith(fx['P'])]
        check(p + 'nothing under P opened or listed', not touched, touched[:5])
        check(p + 'no journalctl query beyond list-boots; unit of old 0003 never queried',
              all(c[0] != 'journalctl' or '--list-boots' in c for c in calls) and not any('22dd2d1e' in a for c in calls for a in c), None)
        guard_cases(fx, boot_hex, out_dir)
    for d in (work, side):
        for base, dirs, files in os.walk(d):
            for n in dirs + files:
                try:
                    os.chmod(os.path.join(base, n), 0o755, follow_symlinks=False)
                except (OSError, NotImplementedError):
                    pass
        shutil.rmtree(d)


def guard_cases(fx, boot_hex, out_dir):
    """Correct identity; every misdirected path handed straight to the read functions."""
    mod = load_remote()
    patch(mod, fx)
    C, H5, r, p = fx['C'], fx['H5'], fx['run_dir'], fx['product']
    cases = {
        'old 0003 receipt': C + '/train-s02-batch-0003/' + OLD_RUN + '/BATCH_RECEIPT.json',
        '0003-r2 receipt, same run tag': C + '/train-s02-batch-0003/' + RUN + '/BATCH_RECEIPT.json',
        '0004 receipt, same run tag': C + '/train-s02-batch-0004/' + RUN + '/BATCH_RECEIPT.json',
        'this batch, another run': C + '/train-s02-batch-0001/run-1793170699599229445/BATCH_RECEIPT.json',
        'old 0003 product': H5 + '/train-s02-batch-0003-autobot-full/checker_plan.json',
        '0003-r2 product': H5 + '/train-s02-batch-0003-autobot-full-r2/gate_report.json',
        '0004 product': H5 + '/train-s02-batch-0004-autobot-full/supervisor_receipt.json',
        'shared prefix -r2': H5 + '/train-s02-batch-0001-autobot-full-r2/checker_plan.json',
        'old sample-gate root of this batch': H5 + '/train-s02-batch-0001-autobot-sample-gate/checker_plan.json',
        'traversal': p + '/../train-s02-batch-0003-autobot-full/checker_plan.json',
        'old driver log': C + '/driver-run-train-s02-batch-0002-1793324090620804401.stdout.log',
        'progress.jsonl': C + '/progress.jsonl', 'old config': C + '/serial_config_v4.json',
        '0.h5': p + '/0.h5', 'file_list.pkl': p + '/file_list.pkl', 'provenance.jsonl': p + '/provenance.jsonl',
        'native.log': p + '/native.log', 'writer_identity.json': p + '/writer_identity.json',
        'not on the list in the run dir': r + '/not_listed.txt', 'relative path': 'BATCH_RECEIPT.json'}
    rows, leaks = [], []
    for label, path in cases.items():
        AUDIT['events'] = []
        AUDIT['on'] = True
        outcome = {}
        for fn_name, fn in (('safe_text', mod.safe_text), ('safe_sha', mod.safe_sha), ('safe_capped', mod.safe_capped)):
            try:
                res = fn(path)
                outcome[fn_name] = 'READ'
                leaks.append((label, fn_name, str(res)[:80]))
            except mod.Refused as exc:
                outcome[fn_name] = 'refused'
            except Exception as exc:
                outcome[fn_name] = repr(exc)
        AUDIT['on'] = False
        rows.append({'case': label, 'path': path, 'outcome': outcome, 'opens': [e[1] for e in AUDIT['events'] if e[0] == 'open']})
    (Path(out_dir) / 'misdirect_guard_cases.json').write_text(json.dumps(rows, indent=1, ensure_ascii=False), encoding='utf-8')
    check('M: guard refuses all %d misdirected paths through every read function' % len(rows),
          all(set(x['outcome'].values()) == {'refused'} for x in rows) and not leaks, [x for x in rows if set(x['outcome'].values()) != {'refused'}][:5])
    check('M: no refused path was opened', all(not x['opens'] for x in rows), [x for x in rows if x['opens']][:5])
    for name_ in mod.NEVER_READ:
        try:
            mod.guard(p + '/' + name_)
            check('M: %s refused by its never-read name' % name_, False)
        except mod.Refused as exc:
            check('M: %s refused by its never-read name' % name_, 'never read' in str(exc), str(exc))
    for label, path in (('old 0003 control dir', C + '/train-s02-batch-0003/' + OLD_RUN), ('old 0003 product', H5 + '/train-s02-batch-0003-autobot-full'), ('C top level', C)):
        try:
            mod.walk_listing(path)
            check('M: listing refused: ' + label, False, path)
        except mod.Refused:
            check('M: listing refused: ' + label, True)
    check('M: the correct paths pass the same guard', mod.guard(r + '/BATCH_RECEIPT.json') and mod.guard(p + '/checker_plan.json'), None)
    # each identity constant changed alone is caught too
    for attr, value in (('UNIT', 'h5-train-s02-batch-0001-22dd2d1e'), ('RUN', OLD_RUN), ('TOKEN', '611e9a08aea748da82d08b5ffd6a941d'),
                        ('RECEIPT_SHA256', '9af605d4580b977043d7dc200d2f4f20b50b3c68da20d610a1b36abc128c957f'),
                        ('PRODUCT', 'train-s02-batch-0003-autobot-full'), ('DRIVER_LOG', 'driver-run-train-s02-batch-0002-1793324090620804401')):
        m = load_remote()
        patch(m, fx)
        setattr(m, attr, value)
        try:
            m.guard(fx['run_dir'] + '/BATCH_RECEIPT.json')
            check('M: changed %s alone -> refused' % attr, False)
        except m.Refused as exc:
            check('M: changed %s alone -> refused' % attr, 'identity' in str(exc), str(exc)[:120])


def main(argv):
    out_dir = Path(argv[1])
    out_dir.mkdir(parents=True, exist_ok=True)
    for name in ('A', 'B', 'C', 'M', 'S1', 'S2', 'S3', 'S4', 'S5', 'S6', 'L', 'W', 'K', 'T1', 'T2', 'T3', 'H0', 'H1', 'H2', 'H3', 'H4', 'H5'):
        try:
            run_scenario(name, out_dir)
        except Exception as exc:
            check(name + ': scenario ran', False, repr(exc))
    if OLD_SUMMARY.is_file():  # absent in the temporary copies of the mutation check
        old = [c['check'] for c in json.loads(OLD_SUMMARY.read_text(encoding='utf-8'))['checks']
               if not c['check'].startswith('every case of the old suite')]
        missing = sorted(set(old) - {c['check'] for c in CHECKS})
        check('every case of the old suite was rerun here (%d cases)' % len(old), not missing, missing)
    summary ={'remote_script_sha256': hashlib.sha256(REMOTE.read_bytes()).hexdigest(), 'python': sys.version,
               'passed': sum(c['ok'] for c in CHECKS), 'total': len(CHECKS), 'checks': CHECKS}
    (out_dir / 'remote_fixture_tests.summary.json').write_text(json.dumps(summary, indent=1, ensure_ascii=False, default=str), encoding='utf-8')
    for c in CHECKS:
        print(('PASS ' if c['ok'] else 'FAIL ') + c['check'] + ('' if c['ok'] else '  ' + json.dumps(c['detail'], default=str)[:600]))
    print('RESULT %s %d/%d' % ('PASS' if all(c['ok'] for c in CHECKS) else 'FAIL', summary['passed'], summary['total']))


if __name__ == '__main__':
    main(sys.argv)
