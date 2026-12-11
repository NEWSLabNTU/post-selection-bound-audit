"""CL v0.87 bounded fixture tests of remote_forensics_0003.py (prompt v2 section 3.1, "本地测试").
Run on Linux (WSL), stdlib only:  python3 -B -I tests/test_remote_forensics_0003.py <out-dir>
The remote script is loaded in-process; its path constants are pointed at a temporary fixture tree, whitelisted
commands resolve to fake programs placed first on PATH (each logs its argv OUTSIDE the fixture tree), and the ledger
is a fake UNIX socket.  /proc is the real one of this machine.  Three scenarios:
  A  failure boot = current boot, journalctl -g supported, dmesg filtered; success / missing / permission / over-cap;
  B  failure boot undetermined (sections 10 and 11 skipped); BATCH_RECEIPT and driver log above 2 MiB;
  C  failure boot = an earlier listed boot, journalctl without -g support (script-side filter), dmesg skipped.
Every scenario also checks: every line is JSON, sections in the registered order, last row "done", and the fixture
tree is byte-for-byte unchanged (names, types, sizes, mtimes, modes) by the run."""
import base64
import hashlib
import importlib.util
import io
import json
import os
import shutil
import socket
import stat
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
REMOTE = HERE / 'remote_forensics_0003.py'
ORDER = ['nvidia_smi', 'identity_time', 'boot_binding', 'batch_control_dir', 'driver_logs', 'product_0003',
         'own_processes_and_references', 'unit_and_manager', 'cgroup_memory', 'journal_user', 'journal_system',
         'ledger_status', 'done']
SENT = 'SENTINEL_MUST_NOT_APPEAR'
CHECKS = []


def check(name, ok, detail=None):
    CHECKS.append({'check': name, 'ok': bool(ok), 'detail': detail})


def load_remote():
    spec = importlib.util.spec_from_file_location('remote_forensics_0003_under_test', str(REMOTE))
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
    for name in ('nvidia-smi', 'date', 'timedatectl', 'uname', 'unshare', 'systemd-run', 'systemctl', 'journalctl',
                 'oomctl', 'dmesg', 'free'):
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
            s = os.lstat(full)
            rows.append((os.path.relpath(full, root), stat.S_IFMT(s.st_mode), s.st_size, s.st_mtime_ns, s.st_mode))
    return sorted(rows)


def fmt_local(epoch):
    return time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(epoch))


def build(root, scenario, uid, boot_hex):
    P = root / 'P'
    C = P / 'runtime/task_CL75_h5_serial'
    H5 = P / 'data/h5'
    rdir = C / 'train-s02-batch-0003/run-1793324090858532204'
    rdir.mkdir(parents=True)
    (C / 'train-s02-batch-0002').mkdir()
    (C / 'train-s02-batch-0002/run-x').mkdir()
    (C / 'acceptance').mkdir()
    big = scenario == 'B'
    receipt = json.dumps({'steps': [{'step': 'shell_WRITE', 'returncode': -9}], 'pad': 'r' * (2300 * 1024 if big else 2000)}).encode()
    (rdir / 'BATCH_RECEIPT.json').write_bytes(receipt)
    (rdir / 'plan_write.json').write_bytes(b'{"plan": 1}\n')
    (rdir / 'shell_write.stderr').write_bytes(b'E' * (100 * 1024) + b'\nLAST STDERR LINE\n')
    (rdir / 'secret_perm.txt').write_bytes(b'unreadable fixture\n')
    log_lines = [json.dumps({'event': 'line', 'n': i, 'pad': 'd' * 200}) for i in range(12000 if big else 40)]
    (C / 'driver-run-train-s02-batch-0002-1793324090620804401.stdout.log').write_bytes(('\n'.join(log_lines) + '\n').encode())
    # the .stderr.log is deliberately missing (missing case)
    (C / 'progress.jsonl').write_bytes(''.join(json.dumps({'line': i + 1}) + '\n' for i in range(15)).encode())
    sock = str(root / 'P/runtime/ledger.sock')
    (C / 'serial_config_c2_v4_1.json').write_bytes(json.dumps({'endpoint': {'kind': 'unix', 'path': sock}}).encode())
    pdir = H5 / 'train-s02-batch-0003-autobot-full'
    pdir.mkdir(parents=True)
    (pdir / '0.h5').write_bytes(b'\x89HDF' + b'\0' * 4096)
    (pdir / 'native.log').write_bytes(''.join('native line %06d %s\n' % (i, 'n' * 100) for i in range(2000)).encode())
    (pdir / 'writer_identity.json').write_bytes(b'{"pid": 4242, "writer_sha256": "74afc0e0"}')
    (pdir / 'provenance.jsonl').write_bytes(''.join(json.dumps({'group': i, 'pad': 'p' * 300}) + '\n' for i in range(100)).encode())
    (pdir / 'file_list.pkl').write_bytes(b'\x80\x04pickle')
    other = H5 / 'train-s02-batch-0002-autobot-full'
    other.mkdir()
    (other / '0.h5').write_bytes(b'0' * 100)
    # H5/dev-v1-autobot-full deliberately missing (missing case)
    cg = root / 'cg'
    for rel in ('user.slice/user-%d.slice' % uid, 'user.slice/user-%d.slice/user@%d.service' % (uid, uid),
                'user.slice/user-%d.slice/user@%d.service/app.slice' % (uid, uid)):
        d = cg / rel
        d.mkdir(parents=True, exist_ok=True)
        for f in ('memory.events', 'memory.events.local', 'memory.max', 'memory.high', 'memory.swap.max',
                  'memory.swap.events', 'memory.current', 'memory.pressure', 'memory.stat', 'pids.max', 'pids.events'):
            (d / f).write_bytes(('%s of %s\n' % (f, rel)).encode())
        (d / 'cgroup.procs').write_bytes(b'111\n222\n333\n')
    app = cg / ('user.slice/user-%d.slice/user@%d.service/app.slice' % (uid, uid))
    (app / 'memory.stat').chmod(0)  # permission case inside a cgroup level
    (rdir / 'secret_perm.txt').chmod(0)  # permission case in the batch control dir
    now = time.time()
    boot_start = now - float(open('/proc/uptime').read().split()[0])
    if scenario == 'A':
        fail = (fmt_local(boot_start + 60), fmt_local(boot_start + 120))
        rows = ' 0 %s %s CST—%s CST\n' % (boot_hex, fmt_local(boot_start + 1), fmt_local(now))
        lb_user = lb_sys = {'stdout': rows}
    elif scenario == 'B':
        fail = (fmt_local(boot_start - 7200), fmt_local(boot_start - 3600))
        rows = ' 0 %s %s CST—%s CST\n' % (boot_hex, fmt_local(boot_start + 1), fmt_local(now))
        lb_user, lb_sys = {'stdout': rows}, {'stderr': 'Failed to determine boots: Permission denied\n', 'rc': 1}
    else:
        fail = (fmt_local(boot_start - 7200), fmt_local(boot_start - 3600))
        rows = ('-1 %s %s CST—%s CST\n 0 %s %s CST—%s CST\n' % ('ab' * 16, fmt_local(boot_start - 90000),
                fmt_local(boot_start - 100), boot_hex, fmt_local(boot_start + 1), fmt_local(now)))
        lb_user = lb_sys = {'stdout': rows}
    g_ok = scenario != 'C'
    jl_window = ('2026-10-30T10:55:00.000001+08:00 host systemd[1]: h5-train-s02-batch-0003-22dd2d1e.scope: Out of memory\n'
                 '2026-10-30T10:56:00.000002+08:00 host kernel: unrelated %s line\n' % SENT)
    spec = {
        'nvidia-smi': [{'match': ['--query-compute-apps'], 'stdout': 'pid, process_name, used_memory [MiB]\n'},
                       {'stdout': '| NVIDIA-SMI 570 | fixture |\n'}],
        'date': [{'stdout': '2026-10-30T15:00:00+0800 CST\n'}],
        'timedatectl': [{'stdout': 'Timezone=Asia/Taipei\nNTPSynchronized=no\n'}],
        'uname': [{'stdout': '6.8.0-fixture\n'}],
        'unshare': [{'stdout': 'unshare from util-linux 2.39.3\n'}],
        'systemd-run': [{'stdout': 'systemd 255 (255.4-1ubuntu8)\n'}],
        'systemctl': [
            {'match': ['--version'], 'stdout': 'systemd 255 (255.4-1ubuntu8)\n'},
            {'match': ['h5-train-s02-batch-0003-22dd2d1e.scope'], 'stdout': 'LoadState=not-found\nActiveState=inactive\n'},
            {'match': ['list-units'], 'stdout': '0 loaded units listed.\n'},
            {'match': ['app.slice'], 'stdout': 'LoadState=loaded\nControlGroup=/user.slice/user-%d.slice/user@%d.service/app.slice\n' % (uid, uid)},
            {'match': ['user@%d.service' % uid], 'stdout': 'LoadState=loaded\nControlGroup=/user.slice/user-%d.slice/user@%d.service\n' % (uid, uid)},
            {'match': ['user-%d.slice' % uid], 'stdout': 'LoadState=loaded\nControlGroup=/user.slice/user-%d.slice/../evil;x\n' % uid},
            {'match': ['systemd-oomd.service'], 'stdout': 'LoadState=not-found\n'},
            {'match': ['--user', 'show', '-p'], 'stdout': 'Version=255\nDefaultOOMPolicy=stop\n'},
            {'match': ['show', '-p'], 'stdout': 'Version=255\nDefaultOOMPolicy=stop\nDefaultOOMScoreAdjust=0\n'}],
        'journalctl': [
            {'match': ['--list-boots', '--user'], **lb_user},
            {'match': ['--list-boots'], **lb_sys},
            {'match': ['-g'], 'exclude': [] if g_ok else ['--boot='], 'stdout': jl_window.splitlines(True)[0]},
            {'match': ['-g'], 'stderr': 'Compiled without pattern matching support\n', 'rc': 1},
            {'match': ['-o\x1fjson'], 'stdout': json.dumps({'MESSAGE': 'Started h5 scope', 'UNIT_RESULT': 'oom-kill'}) + '\n'},
            {'match': ['-u\x1fsystemd-oomd'], 'stdout': '2026-10-30T10:01:00.000000+08:00 host systemd-oomd[9]: fixture oomd line\n'},
            {'match': ['_SYSTEMD_UNIT='], 'stdout': '2026-10-30T10:02:00.000000+08:00 host systemd[7]: fixture user manager line\n'},
            {'match': ['--user'], 'stdout': jl_window},  # reached only without -g (script-side filter path)
            {'stdout': jl_window}],
        'oomctl': [{'stdout': 'Dry Run: no\nSwap Monitored CGroups:\n\tPath: /\n\t\tSwap Usage: %s\n'
                              'Memory Pressure Monitored CGroups:\n\tPath: /user.slice/user-%d.slice/user@%d.service\n'
                              '\t\tMemory Pressure Limit: 50.00%%\n\tPath: /user.slice/user-99999.slice/user@99999.service\n'
                              '\t\tMemory Pressure Limit: %s\n' % (SENT, uid, uid, SENT)}],
        'dmesg': [{'stdout': '[Fri Oct 30 08:00:00 2026] Linux version fixture\n'
                             '[Fri Oct 30 09:00:00 2026] Out of memory: early %s\n'
                             '[Fri Oct 30 10:15:00 2026] Out of memory: Killed process 4242 (python)\n'
                             '[Fri Oct 30 10:20:00 2026] usb disconnect %s\n'
                             '[Fri Oct 30 11:16:55 2026] oom_reaper: reaped process 4242\n' % (SENT, SENT)}],
        'free': [{'stdout': '              total        used\nMem:    1000 500\n'}],
    }
    response = {'ok': True, 'result': {'inflight_unwritten_bytes': 1073741824,
                                       'stages': {'autobot_h5': {'committed_bytes': 490551922688}},
                                       'reservations': [
                                           {'token': '611e9a08aea748da82d08b5ffd6a941d', 'state': 'CLOSED_RESIDUAL', 'actual_written_bytes': 25492054016},
                                           {'token': '973eb53b534e4845af2ae608751484f2', 'state': 'HELD'},
                                           {'token': '5e3dbde305b14ebca3652c817aadcb1c', 'state': 'COMMITTED'},
                                           {'token': 'e' * 32, 'state': 'ACTIVE', 'component': SENT},
                                           {'token': 'f' * 32, 'state': 'COMMITTED', 'component': SENT}]}}
    return {'P': str(P), 'C': str(C), 'H5': str(H5), 'CG_ROOT': str(cg), 'sock': sock, 'fail': fail, 'spec': spec,
            'response': response, 'product': str(pdir)}


def run_scenario(name, out_dir):
    work = Path(tempfile.mkdtemp(prefix='cl87_fixture_%s_' % name))
    side = Path(tempfile.mkdtemp(prefix='cl87_side_%s_' % name))  # fake-command spec and call log live outside the fixture
    uid = os.getuid()
    boot_hex = open('/proc/sys/kernel/random/boot_id').read().strip().replace('-', '')
    fx = build(work, name, uid, boot_hex)
    (side / 'bin').mkdir()
    spec_path, calls_path = side / 'spec.json', side / 'calls.jsonl'
    spec_path.write_text(json.dumps(fx['spec']), encoding='utf-8')
    make_fakes(side / 'bin', spec_path, calls_path)
    got, thread = ledger_server(fx['sock'], fx['response'])
    holder = subprocess.Popen([sys.executable, '-I', '-c', 'import sys,time; f=open(sys.argv[1],"rb"); time.sleep(120)',
                               fx['product'] + '/0.h5'])
    time.sleep(0.5)
    before = tree_state(work)
    mod = load_remote()
    mod.P, mod.C, mod.H5, mod.CG_ROOT = fx['P'], fx['C'], fx['H5'], fx['CG_ROOT']
    mod.ENDPOINT = {'kind': 'unix', 'path': fx['sock']}
    mod.FAIL_WINDOW = fx['fail']
    old_path, old_out = os.environ.get('PATH', ''), sys.stdout
    os.environ['PATH'] = str(side / 'bin') + ':' + old_path
    buf = io.StringIO()
    try:
        sys.stdout = buf
        mod.main()
    finally:
        sys.stdout = old_out
        os.environ['PATH'] = old_path
        holder.kill()
        holder.wait()
    thread.join(5)
    after = tree_state(work)
    text = buf.getvalue()
    calls = [json.loads(l) for l in calls_path.read_text(encoding='utf-8').splitlines()]
    (Path(out_dir) / ('remote_fixture_%s.stdout.jsonl' % name)).write_bytes(text.encode('utf-8') if name != 'B' else
                                                                           ''.join(l + '\n' for l in text.splitlines() if '"b64"' not in l).encode('utf-8'))
    (Path(out_dir) / ('remote_fixture_%s.calls.jsonl' % name)).write_bytes(calls_path.read_bytes())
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
    check(p + 'fixture tree unchanged (no new/changed/removed entry)', before == after,
          {'before': len(before), 'after': len(after), 'diff': sorted(set(before) ^ set(after))[:10]})
    check(p + 'ledger request bytes', got.get('request') == b'{"op": "status"}\n', repr(got.get('request')))
    check(p + 'no sentinel content in the output', SENT not in text, None)
    check(p + 'every command whitelisted', all(mod.allowed([c[0]] + c[1:]) for c in calls), [c[:3] for c in calls][:5])
    by = lambda sec, it=None: [r for r in rows if r['section'] == sec and (it is None or r.get('item') == it)]
    if name == 'A':
        wi = by('product_0003', 'writer_identity.json')[0]
        check(p + 'success: writer_identity.json complete, no cap', wi['complete'] and not wi['cap_hit'] and '4242' in wi['text'], wi.get('retrieved_bytes'))
        miss = by('driver_logs', 'driver-run-train-s02-batch-0002-1793324090620804401.stderr.log')[0]
        check(p + 'missing: driver stderr.log -> error recorded, run continued', miss.get('errno') == 2 and 'FileNotFoundError' in miss['error'], miss.get('error'))
        dev = [r for r in by('product_0003', 'compare_listing') if r.get('product') == 'dev-v1-autobot-full'][0]
        check(p + 'missing: dev-v1 listing -> error recorded', dev.get('errno') == 2, dev.get('error'))
        perm = [r for r in by('batch_control_dir', 'run_dir_file') if r.get('name') == 'secret_perm.txt'][0]
        check(p + 'permission: PermissionError recorded verbatim', perm.get('errno') == 13 and perm['error'].startswith('PermissionError(13'), perm.get('error'))
        appcg = by('cgroup_memory', 'app_slice')[0]
        st = appcg['files']['memory.stat']
        check(p + 'permission: cgroup memory.stat PermissionError recorded', st.get('errno') == 13, st)
        sw = [r for r in by('batch_control_dir', 'run_dir_file') if r.get('name') == 'shell_write.stderr'][0]
        check(p + 'over-cap: shell_write.stderr tail 64 KiB, complete false, cap_hit true',
              sw['cap_hit'] and not sw['complete'] and sw['head_or_tail'] == 'tail' and sw['retrieved_bytes'] == 65536
              and sw['size'] == 100 * 1024 + 18 and sw['text'].endswith('LAST STDERR LINE\n'), {k: sw.get(k) for k in ('size', 'retrieved_bytes', 'cap_hit')})
        nh, nt = by('product_0003', 'native.log head')[0], by('product_0003', 'native.log tail')[0]
        check(p + 'native.log head 20 / tail 120 lines', nh['lines_returned'] == 20 and nh['complete'] and nt['lines_returned'] == 120
              and nt['complete'] and nt['lines'][-1].startswith('native line 001999') and nt['bytes_cap_hit'], [nh['lines_returned'], nt['lines_returned']])
        rx = by('batch_control_dir', 'BATCH_RECEIPT.json')
        hdr = [r for r in rx if r.get('kind') == 'chunked_header'][0]
        check(p + 'BATCH_RECEIPT small: complete, 1 part', hdr['complete'] and hdr['parts'] == 1, hdr['retrieved_bytes'])
        bb = by('boot_binding', 'determination')[0]
        check(p + 'boot: current boot bound', bb['failure_boot'] == boot_hex and bb['failure_boot_is_current'], bb.get('reason'))
        ju = by('journal_user', 'window_unit_or_keywords')[0]
        check(p + 'journal: -g used, --boot bound', '-g' in ju['argv'] and '--boot=' + boot_hex in ju['argv'] and not ju.get('g_fallback'), ju['argv'])
        dm = by('journal_system', 'dmesg')[0]
        check(p + 'dmesg: only in-window keyword lines kept, earliest stamp recorded',
              dm['lines'] == ['[Fri Oct 30 10:15:00 2026] Out of memory: Killed process 4242 (python)',
                              '[Fri Oct 30 11:16:55 2026] oom_reaper: reaped process 4242']
              and dm['earliest_buffer_timestamp'] == 'Fri Oct 30 08:00:00 2026' and dm['stdout_lines_total'] == 5, dm.get('lines'))
        ow = [r for r in by('own_processes_and_references', 'process') if r.get('references')]
        check(p + 'process scan: holder process found with fd reference and cmdline',
              any(r['pid'] == holder.pid and r.get('cmdline') for r in ow) and
              all('cmdline' not in r for r in by('own_processes_and_references', 'process') if not r.get('references') and not r.get('cgroup_contains_unit')),
              [(r['pid'], len(r['references'])) for r in ow])
        summ = by('own_processes_and_references', 'summary')[0]
        check(p + 'process scan: other users out of scope', summ['other_users'] == 'out_of_scope', summ.get('other_user_process_count'))
        us = by('cgroup_memory', 'user_slice')[0]
        check(p + 'ControlGroup failing the item 4 check -> level skipped with raw value', us.get('skipped') and '..' in us['raw_value'], us.get('raw_value'))
        oom = by('unit_and_manager', 'oomctl_dump')[0]
        check(p + 'oomctl: own branch kept, other branch only counted', any('user-%d.slice' % uid in l for l in oom['kept_lines'])
              and sum(oom['other_branch_counts'].values()) == 2, oom['other_branch_counts'])
        led = by('ledger_status')[0]
        check(p + 'ledger: three token rows, non-terminal counts only', sorted(led['token_rows']) == sorted(mod.TOKENS)
              and led['non_terminal_counts_by_state'] == {'ACTIVE': 1, 'HELD': 1}, led['non_terminal_counts_by_state'])
        refused = []
        for argv in (['systemctl', '--user', 'kill', 'x'], ['systemctl', 'stop', 'x'], ['rm', '-rf', '/tmp/x'],
                     ['journalctl', '--vacuum-size=1'], ['dmesg', '-C'], ['sh', '-c', 'true'], ['oomctl']):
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
        fixture = open(fx['C'] + '/train-s02-batch-0003/run-1793324090858532204/BATCH_RECEIPT.json', 'rb').read()
        check(p + 'over-cap: BATCH_RECEIPT 2 MiB head in 32 parts, complete false, cap_hit true',
              hdr['cap_hit'] and not hdr['complete'] and hdr['head_or_tail'] == 'head' and hdr['parts'] == 32
              and len(parts) == 32 and data == fixture[:2 * 1024 * 1024] and hdr['size'] == len(fixture)
              and all(hashlib.sha256(base64.b64decode(r['b64'])).hexdigest() == r['sha256'] for r in parts),
              {k: hdr.get(k) for k in ('size', 'retrieved_bytes', 'parts')})
        sc = [r for r in rx if r.get('kind') == 'sha_check'][0]
        check(p + 'over-cap: no whole-file SHA claimed', sc['sha256_whole_file'] is None and not sc['complete'], sc)
        dl = by('driver_logs', 'driver-run-train-s02-batch-0002-1793324090620804401.stdout.log')
        dh = [r for r in dl if r.get('kind') == 'chunked_header'][0]
        check(p + 'over-cap: driver log tail 2 MiB', dh['cap_hit'] and dh['head_or_tail'] == 'tail' and dh['retrieved_bytes'] == 2 * 1024 * 1024, dh.get('size'))
        bb = by('boot_binding', 'determination')[0]
        check(p + 'boot undetermined', bb['failure_boot'] == 'undetermined', bb.get('reason'))
        for sec in ('journal_user', 'journal_system'):
            r = by(sec)
            check(p + '%s skipped: failure_boot undetermined' % sec, len(r) == 1 and r[0].get('skipped') and r[0]['reason'] == 'failure_boot undetermined', r)
        check(p + 'no journalctl query beyond list-boots', all(c[0] != 'journalctl' or '--list-boots' in c for c in calls),
              [c for c in calls if c[0] == 'journalctl'])
        check(p + 'no dmesg call', all(c[0] != 'dmesg' for c in calls), None)
    if name == 'C':
        bb = by('boot_binding', 'determination')[0]
        check(p + 'boot: earlier covering boot bound, not current', bb['failure_boot'] == 'ab' * 16 and not bb['failure_boot_is_current'], bb.get('reason'))
        ju = by('journal_user', 'window_unit_or_keywords')[0]
        check(p + '-g unavailable -> script filter, unmatched lines counted not kept',
              ju.get('g_fallback') and ju['script_filter'] and ju['lines_kept'] == 1 and ju['stdout_lines_total'] == 2
              and '-g' not in ju['argv'], {k: ju.get(k) for k in ('lines_kept', 'stdout_lines_total')})
        kw = by('journal_user', 'keywords')[0]
        check(p + 'keywords reuse the filtered first query', kw.get('reused_from') == 'window_unit_or_keywords', kw.get('note'))
        dm = by('journal_system', 'dmesg')[0]
        check(p + 'dmesg skipped (failure boot is not the current boot)', dm.get('skipped') and 'approval note item 2' in dm['reason'], dm.get('reason'))
        check(p + 'no dmesg call', all(c[0] != 'dmesg' for c in calls), None)
    for d in (work, side):
        for base, dirs, files in os.walk(d):
            for n in dirs + files:
                try:
                    os.chmod(os.path.join(base, n), 0o755, follow_symlinks=False)
                except (OSError, NotImplementedError):
                    pass
        shutil.rmtree(d)


def main(argv):
    out_dir = Path(argv[1])
    out_dir.mkdir(parents=True, exist_ok=True)
    for name in ('A', 'B', 'C'):
        try:
            run_scenario(name, out_dir)
        except Exception as exc:
            check(name + ': scenario ran', False, repr(exc))
    summary = {'remote_script_sha256': hashlib.sha256(REMOTE.read_bytes()).hexdigest(), 'python': sys.version,
               'passed': sum(c['ok'] for c in CHECKS), 'total': len(CHECKS), 'checks': CHECKS}
    (out_dir / 'remote_fixture_tests.summary.json').write_text(json.dumps(summary, indent=1, ensure_ascii=False), encoding='utf-8')
    for c in CHECKS:
        print(('PASS ' if c['ok'] else 'FAIL ') + c['check'] + ('' if c['ok'] else '  ' + json.dumps(c['detail'], default=str)[:600]))
    print('RESULT %s %d/%d' % ('PASS' if all(c['ok'] for c in CHECKS) else 'FAIL', summary['passed'], summary['total']))


if __name__ == '__main__':
    main(sys.argv)
