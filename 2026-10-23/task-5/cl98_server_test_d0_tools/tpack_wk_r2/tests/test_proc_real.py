"""CL v0.98 WK r2: every function in tpack_wk(_r2) and cl99_formal that reads /proc, called at least once on the real /proc of WSL (procfs, where every file reports size 0).
Each function is taken from its file's text, with the module-level names it needs set by hand, or imported where its module is import-safe; nothing is rewritten here.  The targets are this process and a small tree it starts: a child in a session of its own, and a grandchild.
cl99_formal is only checked, not changed.  It also calls the first WK meminfo() on the real file, to show the stop of 11-04 07:06 again here.
Run (WSL): python3 -B -I tests/test_proc_real.py <out-json>"""
import ast
import base64
import hashlib
import json
import os
import re
import selectors
import socket
import stat
import subprocess
import sys
import time
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
TOOLS = HERE.parent
CHECKS = []
TEXT_CAP = 64 * 1024


def check(name, ok, detail=None):
    CHECKS.append({'check': name, 'ok': bool(ok), 'detail': repr(detail)[:1500]})


def namespace(path, names, **globs):
    """Named top-level functions and classes from a file's text, run in a namespace of the given names: the code as it is, nothing copied by hand."""
    tree = ast.parse(Path(path).read_bytes().decode('utf-8'))
    found = [n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name in names]
    missing = set(names) - {n.name for n in found}
    if missing:
        raise KeyError('%s has no %s' % (path, sorted(missing)))
    ns = {'os': os, 'json': json, 'stat': stat, 'time': time, 'sys': sys, 'socket': socket, 'selectors': selectors, 'subprocess': subprocess, 'hashlib': hashlib, 're': re, 'base64': base64, 'Fraction': Fraction,
          'TEXT_CAP': TEXT_CAP, 'EXTRA_READ': set(), 'START': time.monotonic(), 'QUERY_TIMEOUT_S': 60, 'ITEM_ERRORS': {}}
    ns.update(globs)
    exec(compile(ast.Module(found, []), str(path), 'exec'), ns)
    return ns


def tree_of_three():
    """A child in its own session that starts a grandchild; both sleep.  Returns (child pid, grandchild pid, the child Popen)."""
    code = 'import subprocess,sys,time;p=subprocess.Popen([sys.executable,"-c","import time;time.sleep(30)"]);print(p.pid,flush=True);time.sleep(30)'
    child = subprocess.Popen([sys.executable, '-c', code], stdout=subprocess.PIPE, start_new_session=True)
    grand = int(child.stdout.readline())
    time.sleep(0.2)
    return child.pid, grand, child


def stat_ticks(pid):
    with open('/proc/%d/stat' % pid, 'rb') as fh:
        return int(fh.read().decode().rsplit(')', 1)[1].split()[19])


def main():
    out = Path(sys.argv[1])
    me = os.getpid()
    uid = os.getuid()
    child, grand, popen = tree_of_three()
    check('real procfs: /proc/meminfo reports size 0 to lstat', os.lstat('/proc/meminfo').st_size == 0 and len(open('/proc/meminfo', 'rb').read()) > 0, os.lstat('/proc/meminfo').st_size)
    real = {l.split()[0][:-1]: int(l.split()[1]) for l in open('/proc/meminfo', 'rb').read().decode().splitlines() if l.split()[0] in ('MemTotal:', 'MemAvailable:')}
    try:
        common = ('check_components', 'guard', 'bounded_read', 'sha', 'Refused')
        # ---- tpack_wk (the first B): its meminfo() on the real file
        old = namespace(TOOLS / 'tpack_wk' / 'job_wk.py', common + ('meminfo',), PAYLOAD={'meminfo_path': '/proc/meminfo'}, CAPS={'other': 2 << 20})
        try:
            old['meminfo']()
            check('tpack_wk job_wk.meminfo on /proc/meminfo: the first version raises (the 11-04 stop)', False, 'did not raise')
        except old['Refused'] as exc:
            check('tpack_wk job_wk.meminfo on /proc/meminfo: the first version raises (the 11-04 stop)', 'not read whole' in str(exc), exc)
        # ---- tpack_wk_r2 job_wk
        payload = {'meminfo_path': '/proc/meminfo', 'host_proc': '/proc', 'wait': {'sample': 5}, 'gpu_target': {'proc_root': '/proc'}}
        wk = namespace(HERE / 'job_wk.py', common + ('read_to_end', 'meminfo', 'proc_stat_ppid', 'proc_tree', 'proc_kib', 'proc_kib_state', 'tree_memory', 'gpu_owner', 'Sampler', 'emit', 'gpu_lines', 'run_cmd', 'QueryUnknown'), PAYLOAD=payload, CAPS={'other': 2 << 20}, WHITELIST=(('nvidia-smi',),), GPU_APPS=['nvidia-smi'])
        m = wk['meminfo']()
        check('r2 job_wk.meminfo on /proc/meminfo: read to the end, MemTotal as the file says', m['mem_total_kib'] == real['MemTotal'] and 0 < m['mem_available_kib'] <= m['mem_total_kib'] and m['m_twice_kib'] == min(m['mem_total_kib'], m['mem_available_kib']), m)
        data = wk['read_to_end']('/proc/meminfo', TEXT_CAP)
        check('r2 job_wk.read_to_end: the whole procfs text, no size taken from lstat', data is not None and b'MemTotal:' in data and data.endswith(b'\n'), len(data or b''))
        check('r2 job_wk.read_to_end: a text over the cap is no content', wk['read_to_end']('/proc/meminfo', 16) is None, None)
        check('r2 job_wk.proc_stat_ppid on /proc/<pid>/stat', wk['proc_stat_ppid'](grand) == child and wk['proc_stat_ppid'](child) == me, (wk['proc_stat_ppid'](grand), child))
        check('r2 job_wk.proc_tree: the child and the grandchild, from the real /proc', wk['proc_tree'](child) == sorted([child, grand]), wk['proc_tree'](child))
        pss, rss = wk['proc_kib'](child, 'smaps_rollup', 'Pss'), wk['proc_kib'](child, 'status', 'VmRSS')
        check('r2 job_wk.proc_kib on /proc/<pid>/smaps_rollup (Pss) and status (VmRSS)', isinstance(pss, int) and isinstance(rss, int) and 0 < pss <= rss, (pss, rss))
        check('r2 job_wk.proc_kib_state on /proc/<pid>/status', wk['proc_kib_state'](child) == 'S', wk['proc_kib_state'](child))
        t = wk['tree_memory'](child)
        check('r2 job_wk.tree_memory: whole, PSS and RSS summed over both', t['complete'] and len(t['processes']) == 2 and t['pss_sum_kib'] == sum(p['pss_kib'] for p in t['processes']) and t['rss_sum_kib'] >= t['pss_sum_kib'] > 0, t)
        check('r2 job_wk.gpu_owner on /proc/<pid>/status (Uid)', wk['gpu_owner'](child, payload['gpu_target']) == [uid], wk['gpu_owner'](child, payload['gpu_target']))
        s = wk['Sampler']('r', 'u')
        s.pid = child
        check('r2 job_wk.Sampler.read_vm_hwm on /proc/<pid>/status', isinstance(s.read_vm_hwm(), int) and s.read_vm_hwm() > 0, s.read_vm_hwm())
        # ---- tpack_wk_r2 job_rb (A; the same bytes as tpack_wk)
        rb = namespace(HERE / 'job_rb.py', ('proc_stat_ppid', 'proc_tree', 'proc_kib'), PAYLOAD={'host_proc': '/proc'})
        check('job_rb.proc_tree and proc_stat_ppid on the real /proc', rb['proc_tree'](child) == sorted([child, grand]), rb['proc_tree'](child))
        check('job_rb.proc_kib: Pss and VmRSS', 0 < rb['proc_kib'](grand, 'smaps_rollup', 'Pss') <= rb['proc_kib'](grand, 'status', 'VmRSS'), None)
        # ---- remote start scripts (B r2, A, and the T7 base they come from)
        rows = []
        for label, path in (('r2 remote_wk_start', HERE / 'remote_wk_start.py'), ('remote_rb_start', HERE / 'remote_rb_start.py')):
            r = namespace(path, ('emit', 'err', 'item', 'run_cmd', 'gpu_owner', 'process_facts', 's_identity') if 'wk' in path.name else ('emit', 'err', 'item', 'run_cmd', 'process_facts', 's_identity'),
                          WHITELIST=(('date',), ('ps',)), BOOT_ID_FILE='/proc/sys/kernel/random/boot_id', TOOL_VERSION='t', PAYLOAD={}, PAYLOAD_SHA='x')
            if 'gpu_owner' in r:
                check('%s.gpu_owner on /proc/<pid>/status (Uid)' % label, r['gpu_owner'](grand, {'proc_root': '/proc'}) == [uid], None)
            facts = r['process_facts'](child)
            check('%s.process_facts on /proc/<pid>/stat, cmdline, cgroup' % label, facts['start_ticks'] == stat_ticks(child) and facts['argv_seen'][:2] == [sys.executable, '-c'] and facts['cgroup'] and facts['lstart'], facts)
            buf = []
            r['emit'] = lambda section, row=None, **kw: buf.append(dict(row or {}, section=section, **kw))
            r['s_identity']({})
            boot = [x for x in buf if x.get('item') == 'boot_id']
            check('%s.s_identity reads /proc/sys/kernel/random/boot_id' % label, boot and re.match(r'^[0-9a-f-]{36}$', boot[0].get('text', '')), boot)
        rbs = namespace(HERE / 'remote_rb_start.py', ('emit', 'check_components', 'guard', 'bounded_read', 'sha', 'Refused', 'check_t8'), EXTRA_READ=set())
        rbs['emit'] = lambda section, row=None, **kw: rows.append(dict(row or {}, section=section, **kw))
        rbs['T8'] = {'terminal': {'path': '/proc/self/stat', 'sha256': '0'}, 'started': {'path': '/proc/self/stat', 'sha256': '0'}, 'pid': child, 'start_ticks': stat_ticks(child), 'proc_root': '/proc', 'files': []}
        problems = rbs['check_t8']()
        check('remote_rb_start.check_t8 on /proc/<pid>/stat: a live job with its ticks is seen running', any('still running' in p for p in problems), problems)
        rbs['T8'] = dict(rbs['T8'], start_ticks=stat_ticks(child) + 1)
        check('remote_rb_start.check_t8: the same PID with other ticks is not the job', not any('still running' in p for p in rbs['check_t8']()), None)
        # ---- rev9 (deployed by tpack_wk) and rev10 (cl99_formal): import-safe modules, imported as they are
        for label, src in (('rev9', TOOLS / 'tpack_t7r1' / 'rev9' / 'src'), ('rev10 (cl99_formal)', TOOLS / 'cl99_formal' / 'rev10' / 'src')):
            sys.path.insert(0, str(src))
            for name in ('entry_ledger', 'settle_held', 'landlock_shell_candidate', 'entry_verification', 'entry_budget', 'lineage_check'):
                sys.modules.pop(name, None)
            import entry_ledger
            import settle_held
            import landlock_shell_candidate as lsc
            sys.path.pop(0)
            ns = entry_ledger.read_namespace_identity('/proc')
            check('%s entry_ledger.read_namespace_identity on /proc boot_id and ns/pid' % label, re.match(r'^[0-9a-f-]{36}$', ns['boot_id']) and ns['pid_namespace'].startswith('pid:['), ns)
            w = entry_ledger.read_worker_identity('/proc')
            check('%s entry_ledger.read_worker_identity on /proc/<pid>/stat' % label, w['worker_pid'] == me and w['worker_start_ticks'] == stat_ticks(me), w)
            state, detail = settle_held.process_state(child, stat_ticks(child), '/proc')
            state2, _ = settle_held.process_state(child, stat_ticks(child) + 1, '/proc')
            check('%s settle_held.process_state on /proc/<pid>/stat: alive with its ticks, reused otherwise' % label, state == settle_held.ALIVE and state2 == settle_held.EXITED, (state, detail, state2))
            check('%s landlock_shell_candidate.thread_count, inherited_fds, child_processes on /proc/self' % label, lsc.thread_count() >= 1 and isinstance(lsc.inherited_fds(), list) and child in [int(x) for x in lsc.child_processes()['children']], lsc.child_processes())
        # ---- cl99_formal job and start (checked only)
        cf = TOOLS / 'cl99_formal'
        jf = namespace(cf / 'job_formal.py', ('gpu_owner', 'session_of', 'run_tree_pids', 'Sampler'))
        target = {'proc_root': '/proc'}
        check('cl99_formal job_formal.session_of on /proc/<pid>/stat: field 6 is the session', jf['session_of'](child, target) == child and jf['session_of'](grand, target) == child and jf['session_of'](me, target) == os.getsid(0), (jf['session_of'](child, target), jf['session_of'](grand, target)))
        check('cl99_formal job_formal.run_tree_pids: the run and its session, not this process', jf['run_tree_pids']([str(child), str(grand), str(me)], child, target) == {str(child), str(grand)}, jf['run_tree_pids']([str(child), str(grand), str(me)], child, target))
        check('cl99_formal job_formal.gpu_owner on /proc/<pid>/status (Uid)', jf['gpu_owner'](grand, target) == [uid], None)
        sf = jf['Sampler']('r', 'u')
        sf.pid = child
        check('cl99_formal job_formal.Sampler.read_vm_hwm on /proc/<pid>/status', isinstance(sf.read_vm_hwm(), int) and sf.read_vm_hwm() > 0, sf.read_vm_hwm())
        rf = namespace(cf / 'remote_formal_start.py', ('emit', 'err', 'item', 'run_cmd', 'gpu_owner', 'process_facts', 's_identity'), WHITELIST=(('date',), ('ps',)), BOOT_ID_FILE='/proc/sys/kernel/random/boot_id', TOOL_VERSION='t', PAYLOAD={}, PAYLOAD_SHA='x')
        check('cl99_formal remote_formal_start.gpu_owner on /proc/<pid>/status (Uid)', rf['gpu_owner'](child, target) == [uid], None)
        facts = rf['process_facts'](child)
        check('cl99_formal remote_formal_start.process_facts on /proc/<pid>/stat, cmdline, cgroup', facts['start_ticks'] == stat_ticks(child) and facts['argv_seen'][:2] == [sys.executable, '-c'] and facts['cgroup'], facts)
        buf = []
        rf['emit'] = lambda section, row=None, **kw: buf.append(dict(row or {}, section=section, **kw))
        rf['s_identity']({})
        boot = [x for x in buf if x.get('item') == 'boot_id']
        check('cl99_formal remote_formal_start.s_identity reads the boot_id', boot and re.match(r'^[0-9a-f-]{36}$', boot[0].get('text', '')), boot)
    except Exception:
        import traceback
        check('a call raised', False, traceback.format_exc()[-1500:])
    finally:
        popen.kill()  # this test's own sleepers
        os.kill(grand, 9)
        popen.wait()
    failed = [c for c in CHECKS if not c['ok']]
    out.write_text(json.dumps({'total': len(CHECKS), 'failed': len(failed), 'python': sys.version, 'kernel': os.uname().release, 'checks': CHECKS}, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps({'total': len(CHECKS), 'failed': len(failed)}))
    for c in failed:
        print('FAIL', c['check'], c['detail'][:600])
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
