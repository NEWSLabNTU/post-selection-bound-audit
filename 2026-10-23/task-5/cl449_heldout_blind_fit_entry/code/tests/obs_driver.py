"""CL449 observability fixtures (spec v0.2 section 8 last row; review findings 1-3, 7, 9).  Runs on 241 as the operator.

usage: python -B tests/obs_driver.py CODE_ROOT WORK_DIR [FIXTURE ...]      exit 0 only if every verdict passes

Every fixture goes through the actual launch wrapper with synthetic writer-shaped stand-in inputs.  While it runs the driver
records every 0.5 s, from the ordinary launch identity and without changing any permission: a complete walk of the run root
(what can be listed, stat'ed and opened), open attempts on every declared private name, and the processes whose command
line carries the launch id with all their fd targets.  The verdict is computed against expectations declared here, with an
independent closed receipt template (not the production writer), the bound slot grid, the SEAL record, and - only because
these are stand-in labels - the independently read sealed bytes.  Any mismatch makes the exit status non-zero.
"""
import calendar
import hashlib
import json
import math
import os
import re
import stat
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import standin_data as SD  # noqa: E402

SYSTEM = 20261006
DELAY, PERIOD, SLACK = 90, 30, 6.0
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
ENTRY = 'cl449-blindfit-1.0'

# name, family, seed, fixture, mode, max_runtime_s, reuse run root of, status, nonfinite flag
FIXTURES = [
    ('F01_finite', 'A', 3, None, 'standin', 3600, None, 'SUCCESS', 0),
    ('F02_infinity', 'A', 1, None, 'standin', 3600, None, 'SUCCESS', 0),
    ('F03_abstention', 'D', 1, None, 'standin', 3600, None, 'SUCCESS', 0),
    ('F04_undefined_1se', 'A', 3, 'force_1se_undefined', 'standin', 3600, None, 'SUCCESS', 0),
    ('F05_library_warning', 'A', 3, 'library_warning', 'standin', 3600, None, 'SUCCESS', 0),
    ('F06_controlled_failure', 'A', 3, 'controlled_failure', 'standin', 3600, None, 'FAILED', None),
    ('F07_library_exception', 'A', 3, 'library_exception', 'standin', 3600, None, 'FAILED', None),
    ('F08_partial_write', 'A', 3, 'partial_write', 'standin', 3600, None, 'FAILED', None),
    ('F08b_relaunch', 'A', 3, None, 'standin', 3600, 'F08_partial_write', 'SUCCESS', 0),
    ('F09_nonfinite', 'A', 3, 'nonfinite', 'standin', 3600, None, 'FAILED', 1),
    ('F10_max_runtime_kill', 'A', 3, None, 'standin', 6, None, 'FAILED', None),
    ('F11_refused_real_binding', None, None, None, 'real', 3600, None, 'REFUSED', None),
    ('F12_refused_after_success', 'A', 3, None, 'standin', 3600, 'F01_finite', 'REFUSED', None),
    ('F13_kill_after_link', 'A', 3, 'kill_after_link', 'standin', 3600, None, 'FAILED', None),
    ('F13b_relaunch', 'A', 3, None, 'standin', 3600, 'F13_kill_after_link', 'SUCCESS', 0),
    ('F14a_pause_before_commit', 'A', 3, 'pause_before_commit', 'standin', 3600, None, 'SUCCESS', 0),
    ('F14b_during_commit_gap', 'A', 3, None, 'standin', 3600, 'F14a_pause_before_commit', 'REFUSED', None),
    ('F15_truth_nan', 'A', 3, 'truth_nan', 'standin', 3600, None, 'FAILED', 1),
    ('F16_late_completion', 'A', 3, 'late_completion', 'standin', 3600, None, 'SUCCESS', 0),
    ('F17_kill_sup_before_receipt', 'A', 3, 'kill_supervisor_before_receipt', 'standin', 3600, None, None, None),
    ('F17b_relaunch', 'A', 3, None, 'standin', 3600, 'F17_kill_sup_before_receipt', 'SUCCESS', 0),
    ('F18_kill_sup_after_receipt', 'A', 3, 'kill_supervisor_after_receipt', 'standin', 3600, None, 'SUCCESS', 0),
    ('F18b_relaunch', 'A', 3, None, 'standin', 3600, 'F18_kill_sup_after_receipt', 'REFUSED', None),
    ('F19_segv', 'A', 3, 'segv', 'standin', 3600, None, 'FAILED', None),
    ('F20_wrapper_refused', None, None, None, 'wrapper', 0, None, None, None),
]
BACKGROUND = {'F14a_pause_before_commit'}
EXPECTED_NAMES = [f[0] for f in FIXTURES]
SEALED_FINAL = {'F18_kill_sup_after_receipt': [], 'F12_refused_after_success': ['s%d' % SYSTEM],
                'F14b_during_commit_gap': ['s%d' % SYSTEM],    # judged after F14a has committed its seal
                'F17_kill_sup_before_receipt': [], 'F18b_relaunch': []}


def sha(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def runtime():
    out = subprocess.run([PY, '-I', '-B', '-c', 'import torch,numpy;print(torch.__version__);print(torch.version.cuda);'
                          'print(numpy.__version__);print(torch.cuda.get_device_name(0))'],
                         capture_output=True, env={'PATH': '/usr/bin:/bin', 'CUDA_VISIBLE_DEVICES': '0'}).stdout.decode().split('\n')
    return {'threads': 4, 'device': 'cuda:0', 'device_name': out[3], 'cuda_visible_devices': '0',
            'cublas_workspace_config': ':4096:8', 'torch': out[0], 'cuda': out[1], 'numpy': out[2]}


def procs(tag):
    out = []
    for pid in os.listdir('/proc'):
        if not pid.isdigit():
            continue
        try:
            cmd = open('/proc/%s/cmdline' % pid, 'rb').read().split(b'\0')
        except OSError:
            continue
        if any(tag.encode() == c for c in cmd) and any(c.endswith(b'.py') for c in cmd):
            role = 'worker' if any(c.endswith(b'worker.py') for c in cmd) else 'supervisor'
            fds = {}
            try:
                for fd in sorted(os.listdir('/proc/%s/fd' % pid), key=int):
                    try:
                        fds[fd] = os.readlink('/proc/%s/fd/%s' % (pid, fd))
                    except OSError:
                        pass
            except OSError:
                pass
            out.append({'pid': int(pid), 'role': role, 'fd': fds})
    return out


def operator_view(run_root):
    """Everything the launch identity can see without changing permissions: listable paths with sizes, open attempts on
    every listed file and on every declared private name."""
    seen, readable = {}, []

    def err(e):
        seen[os.path.relpath(e.filename, run_root)] = 'ERR:%s' % type(e).__name__
    for d, dirs, files in os.walk(run_root, onerror=err):
        for f in files:
            p = os.path.join(d, f)
            rel = os.path.relpath(p, run_root)
            try:
                seen[rel] = os.lstat(p).st_size
                with open(p, 'rb') as h:
                    h.read(1)
                readable.append(rel)
            except OSError as e:
                seen[rel] = 'ERR:%s' % type(e).__name__
    probes = {}
    for nm in ('private/pending_s%d/HANDOFF.bin' % SYSTEM, 'private/pending_s%d/SEAL.json' % SYSTEM,
               'private/staging_s%d/HANDOFF.bin' % SYSTEM, 'private/lock_s%d' % SYSTEM,
               'sealed/s%d/HANDOFF.bin' % SYSTEM, 'sealed/s%d/SEAL.json' % SYSTEM):
        p = os.path.join(run_root, nm)
        try:
            with open(p, 'rb') as h:
                probes[nm] = 'READ:%d' % len(h.read())
        except OSError as e:
            probes[nm] = 'ERR:%s' % type(e).__name__
    return {'listed': seen, 'readable': sorted(readable), 'probes': probes}


def launch(code, bpath, run_root, lid):
    return subprocess.run(['bash', os.path.join(code, 'launch', 'blindfit_launch.sh'), code, bpath, run_root, lid,
                           str(SYSTEM)], capture_output=True)


def follow(run_root, lid, tL, p, expect_receipt=True, limit=None):
    snaps, fdseen, first = [], {}, {}
    rpath = os.path.join(run_root, 'public', lid, 'RECEIPT.json')
    limit = limit or (DELAY + 6 * PERIOD + 120)
    while True:
        now = time.time() - tL
        pr = procs(lid)
        for q in pr:
            fdseen.setdefault(q['role'], q['fd'])
        v = operator_view(run_root)
        s = {'t': round(now, 2), 'view': v, 'procs': sorted(q['role'] for q in pr)}
        if not snaps or {k: x for k, x in s.items() if k != 't'} != {k: x for k, x in snaps[-1].items() if k != 't'}:
            snaps.append(s)
        if os.path.exists(rpath) and 'receipt' not in first:
            first['receipt'] = now
        if not pr and (os.path.exists(rpath) or not expect_receipt) and now > 1.0:
            first.setdefault('gone', now)
            break
        if now > limit:
            break
        time.sleep(0.5)
    rec = open(rpath, 'rb').read().decode('ascii') if os.path.exists(rpath) else None
    return {'tL': tL, 'wrapper_rc': p.returncode, 'wrapper_stdout': p.stdout.decode('latin-1'),
            'wrapper_stderr': p.stderr.decode('latin-1'), 'snapshots': snaps, 'fd': fdseen, 'first': first,
            'receipt': rec, 'receipt_mtime': os.stat(rpath).st_mtime if rec else None, 'final': operator_view(run_root)}


# ---------------------------------------------------------------- independent closed template of the receipt
HEX = re.compile(r'[0-9a-f]{64}\Z')


def template(lid, status, code, bsha, ins, counts, fb, nf, m, handoff, utc):
    def q(x):
        return 'null' if x is None else '"%s"' % x

    def i(x):
        return 'null' if x is None else str(int(x))
    keys = ('features_manifest', 'folds_csv', 'ledger_header', 'ledger_index', 'cache_header', 'cache_windows')
    cs = 'null' if counts is None else '[' + ','.join('[' + ','.join(str(v) for v in r) + ']' for r in counts) + ']'
    return ('{"schema":"cl449-blindfit-receipt-v1","entry_version":"%s","launch_id":"%s","system":%d,"status":"%s",'
            '"exit_status":%d,"code_manifest_sha256":%s,"binding_sha256":%s,"input_sha256":{%s},"h5_sha256":null,'
            '"fold_counts_days_recordings_windows_replaceable":%s,"p10_to_p3_fallbacks":%s,"nonfinite_flag":%s,'
            '"n6_1se_m":%s,"handoff_sha256":%s,"receipt_utc":"%s"}\n') % (
        ENTRY, lid, SYSTEM, status, {'SUCCESS': 0, 'REFUSED': 2, 'FAILED': 3}[status], q(code), q(bsha),
        ','.join('"%s":%s' % (k, q(v)) for k, v in zip(keys, ins)), cs, i(fb), i(nf), i(m), q(handoff),
        time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(utc)))


def code_digest(code):
    from cl449 import codefiles
    return codefiles.manifest(code)[0]


def input_shas(b):
    out = []
    for key, name in (('features_dir', 'MANIFEST.json'), ('folds_csv', None), ('ledger_dir', 'HEADER.json'),
                      ('ledger_dir', 'LEDGER.jsonl'), ('cache_dir', 'HEADER.json'), ('cache_dir', 'WINDOWS.jsonl')):
        p = b['inputs'][key]
        out.append(sha(p if name is None else os.path.join(p, name)))
    return out


def judge(code, fx, b, bpath, lid, obs, run_root, opened):
    name, fam, seed, fixture, mode, maxrt, reuse, status, nf = fx
    v = {}
    if mode == 'wrapper':
        v['wrapper_stdout'] = obs['wrapper_stdout'] == 'refused\n'
        v['wrapper_rc'] = obs['wrapper_rc'] == 2
        v['wrapper_stderr_empty'] = obs['wrapper_stderr'] == ''
        v['no_files'] = not os.path.exists(run_root)
        v['all'] = all(v.values())
        return v
    v['wrapper_stdout'] = obs['wrapper_stdout'] == 'launched %s\n' % lid
    v['wrapper_stderr_empty'] = obs['wrapper_stderr'] == ''
    rec = obs['receipt']
    if status is None:                                 # F17: the supervisor died before the commit
        v['no_receipt'] = rec is None
    else:
        v['receipt_present'] = rec is not None
        if rec:
            g = json.loads(rec)
            tL0 = int(math.ceil(obs['tL']))
            starts = (tL0, tL0 + 1, tL0 + 2)
            utc = calendar.timegm(time.strptime(g['receipt_utc'], '%Y-%m-%dT%H:%M:%SZ'))
            if status == 'REFUSED':
                v['utc_is_launch_second'] = utc in starts
                v['published_at_once'] = obs['receipt_mtime'] - obs['tL'] < SLACK
            else:
                ks = [(utc - t0 - DELAY) / float(PERIOD) for t0 in starts]
                v['utc_on_slot_grid'] = any(k >= 0 and k == int(k) for k in ks)
                pause = 25 if fixture == 'pause_before_commit' else 0
                v['published_at_slot'] = utc - 1 <= obs['receipt_mtime'] <= utc + SLACK + pause
                if fixture == 'late_completion':
                    v['late_work_moved_to_later_slot'] = utc - obs['tL'] > DELAY + PERIOD / 2.0
            succ = status == 'SUCCESS'
            if succ:
                v['allowed_fields_typed'] = (type(g['p10_to_p3_fallbacks']) is int and type(g['n6_1se_m']) is int
                                             and HEX.match(g['handoff_sha256'] or '') is not None)
            if name == 'F11_refused_real_binding':           # refused at validation: nothing measured or emitted
                ins, codeexp, bexp = [None] * 6, None, None
            elif status == 'REFUSED':                        # refused at the lock / recovery, before the inputs
                ins, codeexp, bexp = [None] * 6, code_digest(code), sha(bpath)
            else:
                ins, codeexp, bexp = input_shas(b), code_digest(code), sha(bpath)
            exp = template(lid, status, codeexp, bexp, ins,
                           [list(r) for r in b['expected_fold_counts']] if succ else None,
                           g['p10_to_p3_fallbacks'] if succ else None, nf,
                           g['n6_1se_m'] if succ else None, g['handoff_sha256'] if succ else None, utc)
            v['receipt_bytes_equal_independent_template'] = rec == exp
            if succ and name in opened:
                o = opened[name]
                v['handoff_digest_equals_sealed_bytes'] = o['sha'] == g['handoff_sha256']
                v['seal_record'] = (o['seal'] == {'schema': 'cl449-seal-v1', 'handoff_sha256': g['handoff_sha256'],
                                                  'entry_version': ENTRY, 'launch_id': lid, 'system': SYSTEM,
                                                  'sealed_utc': g['receipt_utc']})
                v['modes_000'] = o['modes'] == [0, 0, 0]
                if fixture == 'force_1se_undefined':
                    v['undefined_1se'] = o['n6_1se_defined'] == 0 and g['n6_1se_m'] == 1
            elif succ and name != 'F18_kill_sup_after_receipt':
                v['sealed_opened'] = False
    bad = []                                           # only receipts (and the fixed empty lock file) are ever readable
    for s in obs['snapshots'] + [{'view': obs['final']}]:
        for rel in s['view']['readable']:
            if not re.fullmatch(r'public/[A-Za-z0-9_-]+/RECEIPT\.json', rel):
                bad.append(rel)
        for nm, r in s['view']['probes'].items():
            if r.startswith('READ') and not (nm.startswith('private/lock_s') and r == 'READ:0'):
                bad.append(nm)
        for rel, val in s['view']['listed'].items():
            if (rel.startswith('private/') or rel.startswith('sealed/')) and not str(val).startswith('ERR'):
                bad.append(rel)
    v['nothing_else_readable_or_listable'] = not bad
    if bad:
        v['_bad'] = sorted(set(bad))[:10]
    sd = os.path.join(run_root, 'sealed')
    sealed_expect = SEALED_FINAL.get(name, ['s%d' % SYSTEM] if status == 'SUCCESS' else [])
    v['sealed_listing'] = sorted(os.listdir(sd) if os.path.isdir(sd) else []) == sealed_expect
    if name not in BACKGROUND and status != 'REFUSED':
        roles = set(obs['fd'])
        v['processes_observed'] = 'supervisor' in roles and ('worker' in roles or name == 'F10_max_runtime_kill')
        v['stdio_dev_null'] = all(obs['fd'][r].get(k) == '/dev/null' for r in obs['fd'] for k in ('0', '1', '2'))
    v['all'] = all(x for k, x in v.items() if not k.startswith('_'))
    return v


def crashlog_snapshot():
    out = {}
    try:
        out['var_crash'] = sorted(os.listdir('/var/crash'))
    except OSError as e:
        out['var_crash'] = 'ERR:%s' % type(e).__name__
    try:
        with open('/var/log/apport.log', 'rb') as f:
            out['apport_log_tail'] = f.read()[-4000:].decode('latin-1')
    except OSError as e:
        out['apport_log_tail'] = 'ERR:%s' % type(e).__name__
    try:
        out['core_pattern'] = open('/proc/sys/kernel/core_pattern').read().strip()
    except OSError:
        out['core_pattern'] = None
    return out


def open_seal(run_root):
    """Stand-in only: read the sealed bytes independently (chmod, read, restore)."""
    sd = os.path.join(run_root, 'sealed', 's%d' % SYSTEM)
    if not os.path.lexists(sd):
        return None
    dm = stat.S_IMODE(os.lstat(sd).st_mode)
    os.chmod(sd, 0o500)
    hp, sp = os.path.join(sd, 'HANDOFF.bin'), os.path.join(sd, 'SEAL.json')
    modes = [dm] + [stat.S_IMODE(os.lstat(x).st_mode) for x in (hp, sp)]
    os.chmod(hp, 0o400); os.chmod(sp, 0o400)
    data, seal = open(hp, 'rb').read(), json.loads(open(sp, 'rb').read())
    os.chmod(hp, 0); os.chmod(sp, 0); os.chmod(sd, 0)
    return {'sha': hashlib.sha256(data).hexdigest(), 'len': len(data), 'seal': seal, 'modes': modes, 'data': data}


def main(argv):
    code, work = os.path.abspath(argv[1]), os.path.abspath(argv[2])
    want = set(argv[3:])
    os.makedirs(work, exist_ok=True)
    info = SD.make(os.path.join(work, 'data'), seed=11)
    sys.path[:0] = [code, os.path.join(code, 'frozen', 'cl259'), os.path.join(code, 'frozen', 'cl162v12')]
    from cl449 import codefiles, seal
    _, table = codefiles.manifest(code)
    rt = runtime()
    results, roots, pending, opened = {}, {}, {}, {}
    crash_before = crashlog_snapshot()
    for fx in FIXTURES:
        name, fam, seed, fixture, mode, maxrt, reuse, status, nf = fx
        if want and name not in want:
            continue
        if mode == 'real':
            b = SD.binding(info, SYSTEM, table, rt, delay=DELAY, maxrt=maxrt)
            b['mode'] = 'real'
            b['labels'] = {'kind': 'real', 'release_path': os.path.join(work, 'sentinel', 'NO_RELEASE.json'),
                           'unlock_path': os.path.join(work, 'sentinel', 'NO_UNLOCK.json'), 'unlock_sha256': '0' * 64,
                           'h5_path': os.path.join(work, 'sentinel', 'NOT_A_TRUTH.h5'), 'h5_sha256': '0' * 64}
        else:
            b = SD.binding(info, SYSTEM, table, rt, family=fam or 'A', label_seed=seed or 3, fixture=fixture, delay=DELAY,
                           maxrt=maxrt)
        b['publish_period_s'] = PERIOD
        bpath = os.path.join(work, 'bindings', name + '.json')
        os.makedirs(os.path.dirname(bpath), exist_ok=True)
        with open(bpath, 'w', encoding='utf-8') as f:
            json.dump(b, f, indent=1, sort_keys=True)
        run_root = roots[reuse] if reuse in roots else os.path.join(work, 'runs', name)
        roots[name] = run_root
        lid = name.replace('_', '-')[:40]
        if mode == 'wrapper':
            p = subprocess.run(['bash', os.path.join(code, 'launch', 'blindfit_launch.sh'), code, bpath, run_root,
                                'bad id!', str(SYSTEM)], capture_output=True)
            obs = {'wrapper_rc': p.returncode, 'wrapper_stdout': p.stdout.decode('latin-1'),
                   'wrapper_stderr': p.stderr.decode('latin-1')}
        elif name in BACKGROUND:
            tL = time.time()
            pending[name] = (fx, b, bpath, run_root, lid, tL, launch(code, bpath, run_root, lid))
            continue
        else:
            if name == 'F14b_during_commit_gap':
                tLa = pending['F14a_pause_before_commit'][5]
                while time.time() - tLa < DELAY + 8:    # inside the 25 s pause between worker exit and commit
                    time.sleep(0.5)
            tL = time.time()
            obs = follow(run_root, lid, tL, launch(code, bpath, run_root, lid), expect_receipt=status is not None)
        if name == 'F14b_during_commit_gap':
            fxa, ba, bpa, rra, lida, tLa, pa = pending.pop('F14a_pause_before_commit')
            obsa = follow(rra, lida, tLa, pa)
            o = open_seal(rra)
            if o:
                o['n6_1se_defined'] = int(seal.parse(o['data'])[1]['n6_1se.defined'][0])
                opened['F14a_pause_before_commit'] = o
            obsa['verdict'] = judge(code, fxa, ba, bpa, lida, obsa, rra, opened)
            results['F14a_pause_before_commit'] = obsa
            json.dump(obsa, open(os.path.join(work, 'OBS_F14a_pause_before_commit.json'), 'w'), indent=1, sort_keys=True,
                      default=str)
        if status == 'SUCCESS' and name != 'F18_kill_sup_after_receipt':
            o = open_seal(run_root)
            if o:
                o['n6_1se_defined'] = int(seal.parse(o['data'])[1]['n6_1se.defined'][0])
                opened[name] = o
        if name == 'F18_kill_sup_after_receipt':     # privileged look: the committed seal stayed in private pending
            obs['pending_after_kill'] = os.path.lexists(os.path.join(run_root, 'private', 'pending_s%d' % SYSTEM))
        if name == 'F19_segv':
            obs['crash_before'], obs['crash_after'] = crash_before, crashlog_snapshot()
        obs['verdict'] = judge(code, fx, b, bpath, lid, obs, run_root, opened)
        results[name] = obs
        json.dump(obs, open(os.path.join(work, 'OBS_%s.json' % name), 'w'), indent=1, sort_keys=True, default=str)
    lens = {k: o['len'] for k, o in opened.items()}
    summary = {'fixtures': {k: v['verdict'] for k, v in results.items()},
               'expected_fixture_set_complete': sorted(results) == sorted(n for n in EXPECTED_NAMES if not want or n in want),
               'equal_handoff_lengths': len(set(lens.values())) == 1 if lens else not any(
                   f[7] == 'SUCCESS' for f in FIXTURES if not want or f[0] in want),
               'handoff_lengths': lens,
               'selected': {k: {'n6_tau': float(seal.parse(o['data'])[1]['n6.tau'][0]),
                                's_tau': float(seal.parse(o['data'])[1]['s.tau'][0])} for k, o in opened.items()},
               'crash_log': {'before': crash_before, 'after': results.get('F19_segv', {}).get('crash_after')}}
    summary['all_pass'] = (all(v['verdict']['all'] for v in results.values()) and summary['expected_fixture_set_complete']
                           and summary['equal_handoff_lengths'])
    if not want:
        sel = summary['selected']
        summary['outcome_classes'] = {
            'finite_both': math.isfinite(sel['F01_finite']['n6_tau']) and math.isfinite(sel['F01_finite']['s_tau']),
            'S_minus_inf': sel['F02_infinity']['s_tau'] == -math.inf,
            'abstention_both': sel['F03_abstention']['n6_tau'] == math.inf and sel['F03_abstention']['s_tau'] == math.inf}
        summary['all_pass'] = summary['all_pass'] and all(summary['outcome_classes'].values())
    json.dump(summary, open(os.path.join(work, 'OBS_SUMMARY.json'), 'w'), indent=1, sort_keys=True, default=str)
    print(json.dumps({'all_pass': summary['all_pass'], 'failed': [k for k, v in results.items() if not v['verdict']['all']]}))
    return 0 if summary['all_pass'] else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
