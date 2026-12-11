# -*- coding: utf-8 -*-
"""CL v0.98 WK local tests on Windows: the four runners with a stub SSH, the bound values and plan, the config rule of job_wk.py against the real rev9 config checks for every run and every possible choice, the selection rule and the M line at their boundaries, the B2a comparison, and the read-back inputs.  No network.
Run: python -B tests/test_run_wk.py <out-json>"""
import ast
import base64
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

HERE = Path(os.environ.get('CL98_WK_UNDER_TEST') or Path(__file__).resolve().parent.parent)
REAL = Path(__file__).resolve().parent.parent
T5 = REAL.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(T5 / 'cl98_server_test_d0_tools'))
sys.path.insert(2, str(T5 / 'cl98_server_test_d0_tools' / 'tpack_t7r1' / 'rev9' / 'src'))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_wk as R  # noqa: E402
import run_wk_status as S  # noqa: E402
import run_rb as RB  # noqa: E402
import run_rb_status as RS  # noqa: E402
import make_rb_inputs  # noqa: E402
import entry_config as EC  # noqa: E402
import entry_ledger as EL  # noqa: E402
import entry_checkpoint as CK  # noqa: E402

C.T5 = T5
CHECKS = []
GOOD_SCAN = {'vpn': [{'Name': C.VPN_NAME, 'ConnectionStatus': 'Connected'}], 'find_route': [{'InterfaceAlias': C.VPN_NAME}], 'exact_name': [], 'pattern_match': [], 'tcp_to_server': []}
GATES = (R.GATE, S.GATE, RB.GATE, RS.GATE)
WANT = {g.name: C.prepare(g, T5)[3] for g in GATES}
UNDER_TEST = bool(os.environ.get('CL98_WK_UNDER_TEST'))
if UNDER_TEST:
    R.GATE.remote_script = HERE / 'remote_wk_start.py'
    RB.GATE.remote_script = HERE / 'remote_rb_start.py'


def check(name, ok, detail=None):
    CHECKS.append({'check': name, 'ok': bool(ok), 'detail': None if ok else repr(detail)[:1200]})


def tmp():
    return Path(tempfile.mkdtemp(prefix='wk'))


class Ssh:
    def __init__(self, rows=None, rc=0, raises=None):
        self.rows, self.rc, self.raises, self.calls = rows or [], rc, raises, []

    def __call__(self, argv, input=None, capture_output=None, timeout=None):
        self.calls.append((argv, input, timeout))
        if self.raises:
            raise self.raises
        return SimpleNamespace(returncode=self.rc, stdout=''.join(json.dumps(r) + '\n' for r in self.rows).encode(), stderr=b'')


def run(gate, ev, tail, ssh=None, scan=None, expected=None, group=None):
    return C.run_gate(gate, ['tool.py'] + tail, ev_root=str(ev), ssh=ssh or Ssh(), scanner=lambda: scan or GOOD_SCAN, which=lambda n: C.SSH_EXE, root=T5, expected_sha=expected or WANT[gate.name], attempt_group=group)


def t_runners():
    lines = {g.name: g.approval_line for g in GATES}
    check('four approval lines, all different', len(set(lines.values())) == 4 and lines == {'wk': '批准 CL v0.98：WK r2 等卡短测启动', 'wk_status': '批准 CL v0.98：WK r2 状态读取', 'rb': '批准 CL v0.98：T8 读回作业启动', 'rb_status': '批准 CL v0.98：T8 读回状态读取'}, lines)
    for gate in (R.GATE, RB.GATE):
        name = gate.name
        ev = tmp()
        try:
            s = Ssh()
            check('%s: another gate\'s line is refused' % name, all(C.run_gate(gate, ['t', line], ev_root=str(ev)) == 2 for n, line in lines.items() if n != name))
            check('%s: without --confirmed exit 5, no SSH, no attempt' % name, run(gate, ev, [gate.approval_line], s) == 5 and not s.calls and not (ev / name).exists())
            check('%s: another stdin SHA: exit 3, no SSH' % name, run(gate, ev, [gate.approval_line, '--confirmed', 'ok'], s, expected='0' * 64) == 3 and not s.calls)
            check('%s: VPN not connected: exit 5' % name, run(gate, ev, [gate.approval_line, '--confirmed', 'ok'], s, scan=dict(GOOD_SCAN, vpn=[])) == 5 and not s.calls)
            check('%s: another ssh client: exit 5' % name, run(gate, ev, [gate.approval_line, '--confirmed', 'ok'], s, scan=dict(GOOD_SCAN, exact_name=[{'ProcessId': 1, 'Name': 'ssh.exe'}])) == 5 and not s.calls)
            s = Ssh([{'section': 'done', 'reached': 'precheck', 'started': False, 'reason': 'x'}])
            code = run(gate, ev, [gate.approval_line, '--confirmed', 'ok'], s)
            check('%s: a precheck stop: exit 6, one SSH, the bound stdin, its limit' % name, code == 6 and len(s.calls) == 1 and C.sha(s.calls[0][1]) == WANT[name] and s.calls[0][2] == 900, code)
            s2 = Ssh()
            check('%s: an existing attempt: exit 4, no SSH' % name, run(gate, ev, [gate.approval_line, '--confirmed', 'ok'], s2) == 4 and not s2.calls)
        finally:
            shutil.rmtree(ev, ignore_errors=True)
        for label, rows, rc, want, raises in (('started', [{'section': 'done', 'reached': 'start', 'started': True}], 0, 0, None), ('not started', [{'section': 'done', 'reached': 'deploy', 'started': False}], 0, 6, None),
                                              ('no done row', [{'section': 'x'}], 0, 1, None), ('255', [], 255, 1, None), ('timeout', [], 0, 1, subprocess.TimeoutExpired('ssh', 1, output=b'', stderr=b''))):
            ev = tmp()
            try:
                s = Ssh(rows, rc, raises)
                check('%s exit table: %s: exit %d, one SSH' % (name, label, want), run(gate, ev, [gate.approval_line, '--confirmed', 'ok'], s) == want and len(s.calls) == 1)
            finally:
                shutil.rmtree(ev, ignore_errors=True)
    for gate, module in ((S.GATE, S), (RS.GATE, RS)):
        ev = tmp()
        try:
            rows = [{'section': 'ps', 'who': 'job', 'running': True}, {'section': 'done', 'all_read': True}]
            s = Ssh(rows)
            check('%s: without --confirmed exit 5' % gate.name, run(gate, ev, [gate.approval_line], s, group=module.next_group(ev)) == 5 and not s.calls)
            code = run(gate, ev, [gate.approval_line, '--confirmed', 'ok'], s, group=module.next_group(ev))
            check('%s: one SSH per read in read_01, then read_02' % gate.name, code == 0 and len(s.calls) == 1 and (ev / gate.name / 'read_01' / 'attempt_01').is_dir() and module.next_group(ev) == 'read_02', code)
            check('%s: the same group again is refused' % gate.name, run(gate, ev, [gate.approval_line, '--confirmed', 'ok'], Ssh(rows), group='read_01') == 4)
        finally:
            shutil.rmtree(ev, ignore_errors=True)
    if not UNDER_TEST:
        for gate, module in ((R.GATE, R), (S.GATE, S), (RB.GATE, RB), (RS.GATE, RS)):
            check('%s: the stdin SHA written in the runner is the delivered one' % gate.name, WANT[gate.name] == module.EXPECTED_STDIN_SHA, (WANT[gate.name], module.EXPECTED_STDIN_SHA))


def job_payload_of(payload):
    return json.loads(base64.b64decode(payload['static']['job_payload.json']['b64']))


def job_namespace(job, names, script='job_wk.py', **extra):
    """The job's own functions, from its text, with its module-level names set by hand: nothing written twice here."""
    tree = ast.parse((HERE / script).read_text(encoding='utf-8'))
    ns = {'PAYLOAD': job, 'DDIR': job['deploy_dir'], 'WD': job.get('write_domain'), 'ROOT': job.get('root'), 'hash_file': lambda p: 'd' * 64, 'json': json, 'math': math, 'Fraction': Fraction, 'emit': lambda *a, **k: EMITTED.append((a, k)), 'os': os, 'time': __import__('time'), 'TEXT_CAP': 64 * 1024}
    ns.update(extra)
    exec(compile(ast.Module([n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in names], []), script, 'exec'), ns)
    return ns


EMITTED = []


def t_values():
    problems, step2, data, s, payload = C.prepare(R.GATE, T5)
    check('real wk: bindings, scans and lists hold', not problems, problems[:4])
    for gate in (S.GATE, RB.GATE, RS.GATE):
        p = C.prepare(gate, T5)[0]
        check('real %s: bindings, scans and lists hold' % gate.name, not p, p[:4])
    job = job_payload_of(payload)
    check('values: limits: wait 86,400 every 1,800, run phase 14,400, sample 5, SSH 900', (job['wait']['limit'], job['wait']['interval'], job['wait']['run_phase'], job['wait']['sample'], R.SSH_TIMEOUT_S, S.SSH_TIMEOUT_S) == (86400, 1800, 14400, 5, 900, 900), job['wait'])
    check('values: tiers 0 2 4 8, ratio 90 %, batch 128', job['tiers'] == [0, 2, 4, 8] and job['selection_ratio'] == [90, 100] and job['batch'] == 128, None)
    check('values: window 8,192, 64 steps, 8 warm-up', job['window'] == {'samples': 8192, 'steps': 64, 'warmup': 8} and len(job['indices']['window']['values']) == 8192, job['window'])
    window = json.loads(base64.b64decode(payload['static']['wk_window_indices.json']['b64']))
    check('values: the window is the bound file, unsorted, PCG64(20261103) over 38,063', window == job['indices']['window']['values'] and window != sorted(window) and C.sha(base64.b64decode(payload['static']['wk_window_indices.json']['b64'])) == R.WINDOW_SHA and max(window) < 38063, window[:3])
    check('values: the 805 list is T7\'s', C.sha(base64.b64decode(payload['static']['segment_indices.json']['b64'])) == R.T7_INDICES_SHA and job['indices']['t7']['values'] == list(range(805)), None)
    check('values: the manifest is the one T7 built', job['manifest_sha256'] == R.MANIFEST_SHA, None)
    check('values: meminfo and /proc are the real ones', job['meminfo_path'] == '/proc/meminfo' and job['host_proc'] == '/proc', None)
    check('values: no card for the CPU steps', job['cpu_env']['CUDA_VISIBLE_DEVICES'] == '' and job['cpu_env']['PYTHONHASHSEED'] == '20261006', job['cpu_env'])
    runs = job['runs']
    check('plan: 13 runs, B1 order, then B2b and B3', [r['id'] for r in runs] == ['wk-b1-w0-f', 'wk-b1-w2-f', 'wk-b1-w4-f', 'wk-b1-w8-f', 'wk-b1-w8-r', 'wk-b1-w4-r', 'wk-b1-w2-r', 'wk-b1-w0-r', 'wk-b2b-w0', 'wk-b2b-sel', 'wk-rep', 'wk-part', 'wk-rest'], [r['id'] for r in runs])
    check('plan: workers per run', [r['workers'] for r in runs] == [0, 2, 4, 8, 8, 4, 2, 0, 0, 'selected', 'selected', 'selected', 'selected'], None)
    check('plan: epochs per run', [r['epochs'] for r in runs] == [1] * 8 + [2, 2, 2, 1, 2], None)
    check('plan: B1 on the window, the rest on T7\'s list', [r['indices'] for r in runs] == ['window'] * 8 + ['t7'] * 5, None)
    kinds = [x['kind'] for x in job['steps']]
    check('plan: steps in order', kinds == ['run'] * 8 + ['digest'] * 4 + ['select', 'run', 'run', 'compare', 'run', 'compare', 'run', 'run', 'compare'], kinds)
    check('plan: only the first segment reads meminfo, checks the table, carries the note', [x['id'] for x in job['steps'] if x.get('read_meminfo')] == ['wk-b1-w0-f'] and [x['id'] for x in job['steps'] if x.get('check_environment')] == ['wk-b1-w0-f'] and [x['id'] for x in job['steps'] if x.get('first_note')] == ['wk-b1-w0-f'] and job['steps'][0]['first_note'] == '首次测量，缓存状态未知', None)
    check('plan: tier 0 chosen skips B2b-sel and its compare', [x['id'] for x in job['steps'] if x.get('skip_if_selected') == 0] == ['wk-b2b-sel', 'cmp-b2b'], None)
    check('plan: the compares as T7, against the baseline', [(x['id'], x['mode'], x['left']) for x in job['steps'] if x['kind'] == 'compare'] == [('cmp-b2b', 'order', 'wk-b2b-w0'), ('cmp-rep', 'runs', 'baseline'), ('cmp-rest', 'resume', 'baseline')], None)
    steps = 8 * 64 + 2 * 14 + 14 + 7 + 7
    check('plan: 568 steps', R.plan_problems()[1]['steps'] == steps == 568, R.plan_problems()[1])
    total = sum(r['reservation'] for r in runs)
    check('budget: 13 x 768 MiB, under the cap with what is billed and held now (T8 read_05: 1,218,224,128 + 1 GiB)', total == 13 * 768 * R.MIB and 1218224128 + (1 << 30) + total <= R.STAGE_CAP, total)
    check('budget: each reservation holds the sub-reserves and a two-copy peak, with room over T7\'s largest root', 64 + 128 + 64 + 16 + 2 * 128 <= 768 and 768 * R.MIB - 528 * R.MIB > 4 * 50294916, None)
    for label, name, value in (('another ratio', 'SELECTION_RATIO', (80, 100)), ('another tier set', 'TIERS', (0, 2, 4, 16)), ('another run phase', 'RUN_PHASE_S', 3600), ('another job limit', 'WAIT_LIMIT_S', 1), ('another interval', 'WAIT_INTERVAL_S', 300), ('another sample', 'SAMPLE_S', 1), ('another window', 'WINDOW_SAMPLES', 4096), ('another warm-up', 'WARMUP_STEPS', 4), ('another batch', 'BATCH', 64),
                               ('another order', 'B1_ORDER', tuple((w, 'f') for w in (0, 2, 4, 8)) * 2), ('a reservation too small', 'RESERVATION', 512 * R.MIB)):
        with mock.patch.object(R, name, value):
            check('values: %s is a binding problem' % label, bool(R.plan_problems()[0]), None)
    with mock.patch.object(R, 'RUNS', R.RUNS[:-1]):
        check('values: a run left out is a binding problem', bool(R.plan_problems()[0]), None)
    data = (T5 / R.WINDOW_REL).read_bytes()
    values = json.loads(data)
    sorted_bytes = (json.dumps(sorted(values), ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8')
    check('window: a sorted window is a problem', [p for p in R.window_problems(sorted_bytes) if 'sorted' in p], None)
    other = (json.dumps(values[:-1] + [values[0]], ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8')
    check('window: a repeated position is a problem', [p for p in R.window_problems(other) if 'distinct' in p], None)
    swapped = (json.dumps([values[1], values[0]] + values[2:], ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8')
    check('window: another order is not the rule', [p for p in R.window_problems(swapped) if 'differs from the rule' in p], None)
    check('window: the bound file is the rule', R.window_problems(data) == [], R.window_problems(data))
    check('status wk: names the WK places, every run and every step log, no checkpoint or manifest', S.make_payload(R.PATHS, 'x')['run_ids'] == [r[0] for r in R.RUNS] and S.make_payload(R.PATHS, 'x')['log_ids'] == [x['id'] for x in R.STEPS if 'id' in x] and 'sample_manifest.jsonl' not in S.RECORD_NAMES, None)
    check('paths: new deploy dirs and write domain', R.PATHS['deploy_dir'].endswith('/code/task_CL98_wk_r2') and R.PATHS['write_domain'].endswith('/runtime/task_CL98_wk_r2') and RB.PATHS['deploy_dir'].endswith('/code/task_CL98_t8_readback'), None)
    check('deploy: the entry closure as T7, plus job_wk and wk_cpu', set(payload['deploy']['files']) == set(R.REV9_SHA) | {'job_wk.py', 'wk_cpu.py'} and all(payload['deploy']['files'][n]['sha256'] == R.REV9_SHA[n] for n in R.REV9_SHA), sorted(payload['deploy']['files']))
    bound = job['common']['entry_code_sha256']
    check('deploy: the code binding is the entry alone', set(bound) == set(R.REV9_SHA) - {'tpack_compare.py', 'compare_runs.py'} and all(bound[n] == R.REV9_SHA[n] for n in bound), sorted(bound))
    texts = {n: (HERE / n).read_text(encoding='utf-8') for n in ('remote_wk_start.py', 'job_wk.py', 'remote_rb_start.py', 'job_rb.py')}
    for tok in ('os.kill', '.terminate(', 'systemctl', '.unlink(', 'signal.', 'shutil', 'cgroup.procs', 'memory.max'):
        check('no %s in the start or job scripts' % tok, all(tok not in t for t in texts.values()), tok)
    return payload, job


def t_config_rule(payload, job):
    frozen = {k: 'c' * 64 for k in ('test_application.json', 'frozen_h_manifest.jsonl', 'frozen_roots.json', 'segment_indices.json', 'wk_window_indices.json')}
    app = json.loads(base64.b64decode(payload['static']['test_application.json']['b64']))
    ns = job_namespace(job, ('run_config', 'workers_of'))
    rule = ns['run_config']
    for selected in (0, 2, 4, 8):
        bindings, docs = {}, {}
        ctx = {'frozen_sha': frozen, 'selected': selected, 'done_runs': {'wk-part': {'output_dir': '/x/wk-part', 'lineage': __file__}}}
        for step in [x for x in job['steps'] if x['kind'] in ('run', 'digest')]:
            run_row = next((r for r in job['runs'] if r['id'] == step['id']), None) or dict(job['digest_run'], id=step['id'], workers=step['workers'])
            doc = rule(run_row, ctx, step)
            try:
                resolved = EC.resolve(doc, step.get('mode', 'segment'))
                EC.check_flow(resolved, step.get('mode', 'segment'), step.get('mode', 'segment'))
                if step['kind'] == 'run':
                    EL.check_application_row(app, resolved)
                problem = None
            except Exception as exc:
                problem = repr(exc)
            check('config rule, choice %d: %s passes the real rev9 checks%s' % (selected, step['id'], ' and fits its application row' if step['kind'] == 'run' else ''), problem is None, problem)
            if problem is None:
                bindings[step['id']] = CK.binding_config_sha256(resolved)
                docs[step['id']] = {k: v['value'] for k, v in doc['fields'].items()}
        if len(docs) != 17:
            continue
        sel = ['wk-b2b-sel', 'wk-rep', 'wk-part', 'wk-rest']
        check('config rule, choice %d: B2b-sel, rep, part and rest take the chosen workers' % selected, [docs[k]['load_num_workers'] for k in sel] == [selected] * 4, None)
        check('config rule, choice %d: rep, part, rest and the baseline share one binding' % selected, len({bindings[k] for k in sel}) == 1 and (selected != 0 or bindings['wk-b2b-w0'] == bindings['wk-rep']), {k: bindings[k][:8] for k in sel})
        tiers = {w: bindings['wk-b1-w%d-f' % w] for w in (0, 2, 4, 8)}
        check('config rule, choice %d: each tier its own binding, both directions alike' % selected, len(set(tiers.values())) == 4 and all(bindings['wk-b1-w%d-r' % w] == tiers[w] for w in tiers), None)
        check('config rule, choice %d: a B2a config binds as the run of its workers on the 805 list; the list file is in the binding, the epochs are not' % selected, bindings['wk-b2a-w0'] == bindings['wk-b2b-w0'] and bindings['wk-b2a-w%d' % selected] == bindings['wk-rep'] and all(bindings['wk-b2a-w%d' % w] != tiers[w] for w in (0, 2, 4, 8)) and len({bindings['wk-b2a-w%d' % w] for w in (0, 2, 4, 8)}) == 4, None)
        allowed = {'run_identity', 'output_dir', 'load_num_workers', 'segment', 'parent_roots', 'verification_roots', 'approved_verification_rule_version'}
        first = docs['wk-b1-w0-f']
        check('config rule, choice %d: only workers, segment, identity, root and parents differ' % selected, all(not ({k for k in set(first) | set(d) if first.get(k) != d.get(k)} - allowed) for d in docs.values()), {k: sorted(j for j in set(first) | set(d) if first.get(j) != d.get(j)) for k, d in docs.items()})
        check('config rule, choice %d: medium, 32-true, 0.00075 unscaled, accumulate 1, seed, no validation path, cl98-wk' % selected, all(d['float32_matmul_precision'] == 'medium' and d['precision'] == '32-true' and d['learning_rate'] == 0.00075 and d['lr_scale_with_batch'] is False and d['accumulate_grad_batches'] == 1 and d['seed'] == 20261006 and d['gpu_allocator_limit_mib'] is None and d['exp_name'] == 'cl98-wk' and d['train_batch_size'] == 128 and d['train_shuffle'] is False and d['drop_last'] is False for d in docs.values()), None)
        check('config rule, choice %d: the B1 lists and the 805 list' % selected, all(docs[r['id']]['segment']['sample_indices_file']['path'].endswith('/frozen/wk_window_indices.json') for r in job['runs'][:8]) and all(docs[k]['segment']['sample_indices_file']['path'].endswith('/frozen/segment_indices.json') for k in ['wk-b2b-w0'] + sel), None)
    t7 = json.loads((T5 / 'cl98_server_test_d0_tools/tpack_t7r1/rev9/RUN_CONFIG_TEMPLATE_v2.json').read_bytes())
    check('template: the one T7 used', C.sha((T5 / R.TEMPLATE_REL).read_bytes()) == R.TEMPLATE_SHA and t7 == job['template'], None)


def ctx_for(tiers, meminfo=(1000, 1000), digests=(0, 2, 4, 8)):
    """tiers: {workers: [(seconds, samples, qualified, peak_kib), ...]} for the two segments."""
    segments = {w: [{'run': 'r%d%s' % (w, d), 'direction': d, 'qualified': q, 'problems': [] if q else ['x'], 'timing': {'timing': 'usable', 'timed_s': s, 'timed_samples': n}, 'host_memory': {'peak_kib': k, 'peak_basis': 'pss'}, 'disturbed': False, 'first_note': None}
                    for (s, n, q, k), d in zip(rows, 'fr')] for w, rows in tiers.items()}
    return {'segments': segments, 'digests': {w: [] for w in digests}, 'meminfo': {'m_twice_kib': min(meminfo), 'm_kib': str(Fraction(min(meminfo), 2))}, 'selected': None, 'end': None, 'baseline': None}


def t_selection(job):
    ns = job_namespace(job, ('tier_rows', 'do_select'))
    sel = ns['do_select']

    def pick(tiers, **kw):
        ctx = ctx_for(tiers, **kw)
        sel({'kind': 'select'}, ctx)
        return ctx['selected'], ctx
    t = lambda s, q=True, k=100: [(s, 768, q, k), (s, 768, q, k)]  # noqa: E731
    check('select: the fewest workers at 90 % of the best', pick({0: t(10.0), 2: t(5.4), 4: t(5.1), 8: t(5.0)})[0] == 2, None)
    check('select: exactly 90 % is in (x 100 >= best x 90, exact)', pick({0: t(10.0), 2: t(5.0), 4: t(4.8), 8: t(4.5)})[0] == 2, None)
    check('select: just under 90 % is out', pick({0: t(10.0), 2: t(5.0000001), 4: t(4.8), 8: t(4.5)})[0] == 4, None)
    check('select: the comparison is exact where floats round the other way (15.6 against 14.04)', pick({0: t(30.0), 2: t(15.6), 4: t(15.0), 8: t(14.04)})[0] == 4 and 1536 / 31.2 * 100 >= 1536 / 28.08 * 90, None)
    check('select: 0 when it is close enough', pick({0: t(5.2), 2: t(5.1), 4: t(5.0), 8: t(5.0)})[0] == 0, None)
    check('select: a tier out does not set the best', pick({0: t(10.0), 2: t(5.4), 4: t(5.3), 8: t(1.0, q=False)})[0] == 2, None)
    check('select: both segments count: a fast and a slow one', pick({0: t(10.0), 2: [(4.0, 768, True, 1), (8.0, 768, True, 1)], 4: t(5.1), 8: t(5.0)})[0] == 4, None)
    check('select: over M is out, M = min(total, available) / 2', pick({0: t(10.0), 2: t(5.0, k=501)}, meminfo=(1000, 3000), digests=(0, 2))[0] == 0, None)
    check('select: exactly M is in', pick({0: t(10.0), 2: t(5.0, k=500)}, meminfo=(3000, 1000), digests=(0, 2))[0] == 2, None)
    chosen, ctx = pick({0: t(10.0, q=False), 2: t(5.0, q=False), 4: t(5.0, q=False), 8: t(5.0, q=False)})
    check('select: none left is no_candidate, nothing added', chosen is None and ctx['end']['state'] == 'no_candidate', ctx['end'])
    check('select: a tier without its B2a pass is out', pick({0: t(10.0), 2: t(5.0)}, digests=(0,))[0] == 0, None)
    check('select: a tier with one segment is out', pick({0: t(10.0), 2: [(5.0, 768, True, 1)]})[0] == 0, None)
    check('select: no peak is out', pick({0: t(10.0), 2: [(5.0, 768, True, None), (5.0, 768, True, None)]})[0] == 0, None)
    chosen, ctx = pick({0: t(10.0), 2: t(5.0)}, digests=(0, 2))
    check('select: the baseline follows the choice', ctx['baseline'] == 'wk-b2b-sel' and pick({0: t(5.0), 2: t(5.0)}, digests=(0, 2))[1]['baseline'] == 'wk-b2b-w0', ctx['baseline'])
    row = [a for a in EMITTED if a[0] and a[0][0] == 'selection'][-1][1]
    check('select: the selection row states the rule and that it reads no loss', 'reads no loss' in row['rule'] and 'no significance test' in row['note'], row)
    ns2 = job_namespace(job, ('digest_difference',))
    same = [{'batch_idx': 0, 'indices': [1, 2], 'leaves': [['$', 'dict', None, [1], 'a'], ['$.x', 'tensor', 'torch.float32', [2], 'b']]}]
    diff = json.loads(json.dumps(same))
    diff[0]['leaves'][1][2] = 'torch.float64'
    check('B2a: same passes are no difference', ns2['digest_difference'](same, json.loads(json.dumps(same))) is None, None)
    check('B2a: a dtype differs', 'leaf 1' in str(ns2['digest_difference'](same, diff)), ns2['digest_difference'](same, diff))
    check('B2a: a missing leaf differs', ns2['digest_difference'](same, [dict(same[0], leaves=same[0]['leaves'][:1])]) is not None, None)
    check('B2a: other positions differ', 'positions' in str(ns2['digest_difference'](same, [dict(same[0], indices=[2, 1])])), None)
    check('B2a: another batch count differs', ns2['digest_difference'](same, same + same) is not None, None)


def t_memory_readers(job):
    base = tmp()
    try:
        (base / '10').mkdir()
        (base / '10' / 'stat').write_text('10 (a b) S 1 10 10 0 -1\n')
        (base / '10' / 'status').write_text('Name:\ta\nState:\tS (sleeping)\nVmHWM:\t 900 kB\nVmRSS:\t   500 kB\n')
        (base / '10' / 'smaps_rollup').write_text('00400000-7fff [rollup]\nRss:                 500 kB\nPss:                 300 kB\nPss_Anon:            100 kB\n')
        (base / '11').mkdir()
        (base / '11' / 'stat').write_text('11 (worker) S 10 10 10 0 -1\n')
        (base / '11' / 'status').write_text('Name:\tw\nState:\tS (sleeping)\nVmRSS:\t   200 kB\n')
        (base / '11' / 'smaps_rollup').write_text('Pss:                 150 kB\n')
        (base / '12').mkdir()
        (base / '12' / 'stat').write_text('12 (other) S 1 12 12 0 -1\n')
        (base / 'meminfo').write_text('MemTotal:       100 kB\nMemAvailable:    70 kB\n')
        j = dict(job, host_proc=str(base).replace('\\', '/'), meminfo_path=str(base / 'meminfo'))
        ns = job_namespace(j, ('proc_tree', 'proc_stat_ppid', 'proc_kib', 'proc_kib_state', 'tree_memory'))
        check('tree: the process and its worker, not the stranger', ns['proc_tree'](10) == [10, 11], ns['proc_tree'](10))
        m = ns['tree_memory'](10)
        check('tree: PSS summed at one moment, RSS beside it, Pss_Anon not taken for Pss', (m['pss_sum_kib'], m['rss_sum_kib'], m['complete']) == (450, 700, True), m)
        (base / '11' / 'smaps_rollup').unlink()
        m = ns['tree_memory'](10)
        check('tree: a PSS that cannot be read leaves PSS unknown and RSS whole', (m['pss_sum_kib'], m['rss_sum_kib'], m['complete']) == (None, 700, True), m)
        (base / '11' / 'status').write_text('Name:\tw\nState:\tZ (zombie)\n')
        m = ns['tree_memory'](10)
        check('tree: a zombie holds nothing', m['complete'] and m['rss_sum_kib'] == 500 and m['pss_sum_kib'] == 300, m)
        (base / '11' / 'status').write_text('Name:\tw\nState:\tS (sleeping)\n')
        m = ns['tree_memory'](10)
        check('tree: a live process with no reading makes the sample incomplete', m['complete'] is False and m['rss_sum_kib'] is None, m)
    finally:
        shutil.rmtree(base, ignore_errors=True)


def t_rb_inputs():
    check('rb inputs: the bound file is the build', make_rb_inputs.build() == (T5 / RB.INPUTS_REL).read_bytes(), None)
    inputs = json.loads((T5 / RB.INPUTS_REL).read_bytes())
    check('rb inputs: 12 files, 175,679,203 B, the checkpoint at epoch 1 step 5,515', len(inputs['tree']) == 12 and inputs['tree_total_bytes'] == 175679203 and inputs['checkpoint_row']['global_step'] == 5515 and inputs['named']['checkpoint']['sha256'].startswith('28b4ec56'), None)
    check('rb inputs: 20 roots, N 705,832, the T8 seed and RNG sources', len(inputs['roots']) == 20 and sum(r['h_count'] for r in inputs['roots']) == 705832 and inputs['seed'] == 20261006 and inputs['rng_sources'] == ['python', 'numpy', 'torch', 'loader_generator', 'cuda'], None)
    check('rb inputs: the T8 job ended, recorded by SHA', inputs['t8_job']['terminal']['sha256'].startswith('b6a8a62d') and inputs['t8_job']['pid'] == 749952 and inputs['t8_job']['start_ticks'] == 709024695, inputs['t8_job'])
    t8 = (T5 / 'cl98_server_test_d0_tools/tpack_t8r2/T8_ROOTS_FINAL.json').read_bytes()
    roots = json.loads(t8)['roots']
    check('rb inputs: the lists and SHAs of the final roots table', [(r['root_id'], r['file_list'], r['file_list_sha256']) for r in inputs['roots']] == [(r['root_id'], r['h5_dir'] + '/file_list.pkl', r['file_list_sha256']) for r in roots], None)
    payload = C.prepare(RB.GATE, T5)[4]
    rbjob = job_payload_of(payload)
    check('rb: the read-back deployed is T8\'s bytes', payload['deploy']['files']['t8_readback.py']['sha256'] == RB.READBACK_SHA and set(payload['deploy']['files']) == set(RB.REV9_SHA) | {'t8_readback.py', 'job_rb.py'}, sorted(payload['deploy']['files']))
    check('rb: wait 3,600, no card, the T8 PID and token', rbjob['wait']['readback'] == 3600 and rbjob['cpu_env']['CUDA_VISIBLE_DEVICES'] == '' and payload['t8']['pid'] == 749952 and payload['ledger']['t8_token'] == RB.T8_TOKEN and payload['ledger']['t8_task_id'] == 'autobot_training:t8-full', None)
    check('rb: no reservation, no write domain', 'write_domain' not in payload and 'run_reservations' not in payload and RS.make_payload(RB.PATHS, 'x')['run_ids'] == [], None)
    with mock.patch.object(RB, 'INPUTS_REL', 'cl98_server_test_d0_tools/tpack_wk/wk_window_indices.json'):
        try:
            p = RB.binding_checks(T5)[0]
        except Exception as exc:
            p = [repr(exc)]
        check('rb: inputs that are not the ended T8 run are refused', bool(p), p)


def main():
    out = Path(sys.argv[1])
    t_runners()
    payload, job = t_values()
    t_config_rule(payload, job)
    t_selection(job)
    t_memory_readers(job)
    t_rb_inputs()
    failed = [c for c in CHECKS if not c['ok']]
    out.write_text(json.dumps({'total': len(CHECKS), 'failed': len(failed), 'failures': failed, 'checks': [c['check'] for c in CHECKS]}, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps({'total': len(CHECKS), 'failed': len(failed)}))
    for f in failed[:30]:
        print('FAIL', f['check'], str(f['detail'])[:600])
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
