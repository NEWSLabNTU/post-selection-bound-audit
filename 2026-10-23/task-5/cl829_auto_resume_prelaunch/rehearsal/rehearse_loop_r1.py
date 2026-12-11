"""CL829 auto-resume rehearsal, part 2: the supervisor's whole loop (main -> run -> resume) on a stand-in server tree.

usage: /usr/bin/python3 -I -S -B rehearse_loop_r1.py --build BUILD_ROOT --out NEW_DIR [--only NAME ...]
The supervisor bytes, INIT and a0012 templates are taken from BUILD_ROOT/deploy/deploy_auto_resume_r1.sh (the
deployment payload) and laid out as that script lays them out. See standin_r1.py for what is a stand-in.
Prints one SCENARIO line per scenario and a final RESULT line; writes NEW_DIR/LOOP_RESULTS.json.
"""
import argparse
import ast
import base64
import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PKG = HERE.parent
T5 = PKG.parent
H = T5 / 'cl829_mtr_formal_training_entry/exec/handoff_20261206'
POINTER_NOW = T5 / 'cl829_mtr_formal_training_entry/exec/CURRENT_WOMD_241_NAS.json'
_spec = importlib.util.spec_from_file_location('standin_r1', str(HERE / 'standin_r1.py'))
S = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(S)
ROOT = S.ROOT
PS = 'ps -o pid,etime,ni,rss,args -u thsxw'
POINTER_KEYS = ('active_attempt', 'active_seed', 'active_training_pid', 'server_serial_pid', 'server_package_root',
                'server_work_root', 'gpu_uuid', 'host', 'last_complete_checkpoint', 'last_complete_epoch', 'last_failure',
                'historical_attempts_preserved', 'observed_utc', 'verified_last_step', 'status')
PRESERVE07 = "RuntimeError('Preserve failed seed without automatic restart: 20261007')"
CHAIN = ['stage_and_prepare13.sh', 'launch_verify13.sh', 'stage_and_prepare14.sh', 'launch_verify14.sh']


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def template_names(k):
    return {'prepare': 'prepare_resume%d.py' % k, 'driver': 'run_three_seeds_nas.py', 'stage': 'stage_and_prepare%d.sh' % k,
            'launch': 'launch_resume%d.sh' % k, 'verify': 'verify_progress%d.sh' % k, 'read_current': 'read_current.sh'}


class Ctx(object):
    pass


def load(build, out):
    c = Ctx()
    c.build, c.out = build, out
    deploy = (build / 'deploy/deploy_auto_resume_r1.sh').read_text(encoding='utf-8')
    lines = deploy.split('\n')
    c.files = ast.literal_eval([l for l in lines if l.startswith('files=')][0][len('files='):])
    c.shas = ast.literal_eval([l for l in lines if l.startswith('shas=')][0][len('shas='):])
    c.R12 = re.search(r"serial\['parse_receipt_sha256'\]=='([0-9a-f]{64})'", deploy).group(1)
    c.D12 = re.search(r"serial\['script_sha256'\]=='([0-9a-f]{64})'", deploy).group(1)
    c.src = base64.b64decode(c.files['auto_resume_s06.py'])
    c.code_sha = sha((PKG / 'code/auto_resume_s06.py').read_bytes())
    c.init_prod = json.loads(base64.b64decode(c.files['INIT.json']))
    c.init_prod_file_equal = base64.b64decode(c.files['INIT.json']) == (build / 'out/INIT_production_a0012.json').read_bytes()
    c.init_dry = json.loads((build / 'out/INIT_dryrun_a0011.json').read_bytes())
    c.C12 = c.init_prod['current']['config_sha256']
    return c


def deploy_emulate(c, world, state):
    """The python part of deploy_auto_resume_r1.sh, on the stand-in tree (asserts, layout, exclusive writes)."""
    assert not state.exists()
    serial = world.read_json(ROOT + '/fr12/serial_launch.json')
    assert serial['parse_receipt_sha256'] == c.R12 and serial['script_sha256'] == c.D12
    assert not world.p(ROOT + '/fr12/serial_exit.json').exists()
    assert world.live.get(serial['pid']) == str(serial['start_ticks'])
    assert world.fsha(ROOT + '/nas_cuda_recovery12/prepare_resume12.py') == c.shas['attempts/a0012/prepare_resume12.py']
    assert world.fsha(ROOT + '/nas_cuda_recovery12/run_three_seeds_nas.py') == c.shas['attempts/a0012/run_three_seeds_nas.py']
    for d in (state, state / 'attempts', state / 'attempts/a0012', state / 'records'):
        d.mkdir()
    for name, item in c.files.items():
        raw = base64.b64decode(item, validate=True)
        assert sha(raw) == c.shas[name]
        with (state / name).open('xb') as h:
            h.write(raw)


def layout_a(c, world, state):
    """Fixture for the a0011 -> a0012 replay: INIT_dryrun plus the PC pointer as it stood before a0012."""
    init = dict(c.init_dry)
    before = json.loads((H / 'recovery12/CURRENT_WOMD_241_NAS.before_a0012.json').read_bytes())
    pointer = dict((k, before[k]) for k in POINTER_KEYS)
    pointer['nas_archive_epochs_observed'] = before['nas_new_publisher_production_publications_observed']
    init['pointer'] = pointer
    for d in (state, state / 'attempts', state / 'attempts/a0011', state / 'records'):
        d.mkdir()
    with (state / 'INIT.json').open('xb') as h:
        h.write(S.dumps(init))
    for kind, name in template_names(11).items():
        raw = (H / 'recovery11' / name).read_bytes()
        assert sha(raw) == init['templates'][kind], kind
        with (state / 'attempts/a0011' / name).open('xb') as h:
            h.write(raw)


def rj(path):
    return json.loads(path.read_bytes()) if path.is_file() else None


def scenario(c, name, kind='P', plan=None, opts=None, hooks=None, patch=None, pre=None, second_start=False):
    ns = {'__name__': 'auto_resume_s06_rehearsal'}
    exec(compile(c.src, 'auto_resume_s06.py', 'exec'), ns)
    ns.update(patch or {})
    hooks = dict(hooks or {})
    base = c.out / 'scenarios' / name
    if kind == 'P':
        world = S.World(base / 'tree', c.init_prod['current'], hooks)
        world.plan = dict(plan or {})
        world.seed_a0012_running()
        state = world.p(ROOT + '/auto_resume_s06')
        deploy_emulate(c, world, state)
    else:
        world = S.World(base / 'tree', c.init_dry['current'], hooks)
        world.plan = dict(plan or {})
        world.seed_a0011_failing(None, fail_after=600)
        state = world.p(ROOT + '/auto_resume_s06')
        layout_a(c, world, state)
    if pre:
        pre(world, state)
    before = world.snapshot(exclude=state)
    host = S.make_fake_host(ns, world, dict(opts or {}))
    outcome = {}
    try:
        outcome['main_return'] = ns['main'](['auto_resume_s06.py', 'run', str(state)], host=host)
    except SystemExit as exc:
        outcome['system_exit'] = str(exc)
    if second_start:
        try:
            ns['main'](['auto_resume_s06.py', 'run', str(state)], host=host)
            outcome['second_start'] = 'returned'
        except SystemExit as exc:
            outcome['second_start'] = 'SystemExit: %s' % exc
    after = world.snapshot(exclude=state)
    stopped = rj(state / 'STOPPED.json')
    log = [json.loads(l) for l in (state / 'log.jsonl').read_bytes().splitlines()] if (state / 'log.jsonl').is_file() else []
    res = {'name': name, 'kind': kind, 'outcome': outcome,
           'stopped_reason': stopped and stopped['reason'], 'stopped_details': stopped and stopped['details'],
           'bash': [x['script'] for x in world.calls if x['call'] == 'run_bash'],
           'records': sorted(p.name for p in (state / 'records').glob('*.json')) if (state / 'records').is_dir() else [],
           'log_events': [e['event'] for e in log], 'heartbeat_phase': (rj(state / 'heartbeat.json') or {}).get('phase'),
           'pointer': rj(state / 'CURRENT.json'), 'virtual_clock_s': world.clock,
           'tree_deleted_not_by_world': sorted(p for p in before if p not in after and p not in world.written),
           'tree_written_not_by_world': sorted(p for p in after if before.get(p) != after[p] and p not in world.written)}
    return res, world, state, ns


def common_checks(res):
    out = {}
    out['STOPPED.json written'] = res['stopped_reason'] is not None
    out['heartbeat phase stopped'] = res['heartbeat_phase'] == 'stopped'
    out['last log event supervisor_stopped'] = bool(res['log_events']) and res['log_events'][-1] == 'supervisor_stopped'
    out['no server file deleted'] = res['tree_deleted_not_by_world'] == []
    out['no server file written by the supervisor'] = res['tree_written_not_by_world'] == []
    return out


def a_checks(c, res, world, state, ns):
    """The a0011 -> a0012 replay against the manual a0012 files, documents and pointer."""
    out = {}
    real = dict((kind, (H / 'recovery12' / name).read_text(encoding='utf-8')) for kind, name in template_names(12).items())
    real['launch_verify'] = (H / 'recovery12/launch_verify12.sh').read_text(encoding='utf-8')
    names = dict(template_names(12), launch_verify='launch_verify12.sh')
    got = dict((kind, (state / 'attempts/a0012' / name).read_text(encoding='utf-8')) for kind, name in names.items())
    r_new = world.fsha(ROOT + '/evo_nas_cuda_recovery12/TARGET_NAS_PARSE_RECEIPT.json')
    c_new = world.fsha(ROOT + '/evo_nas_cuda_recovery12/MTR_WOMD_S20261006_NAS.json')
    for kind in ('prepare', 'driver', 'read_current'):
        out['a0012 %s byte-equal to manual' % kind] = got[kind] == real[kind]
    out['a0012 stage equal to manual after the ps line'] = '\n'.join(l for l in got['stage'].split('\n') if not l.startswith(PS)) == real['stage']
    for kind in ('launch', 'verify', 'launch_verify'):
        out['a0012 %s equal to manual after stand-in receipt/config digests' % kind] = \
            got[kind].replace(r_new, c.R12).replace(c_new, c.C12) == real[kind]
    # stand-in documents against the real #6181 documents
    allowed = {'MTR_WOMD_S20261006_NAS.json': None, 'restart_s20261006_nas.json': ['/evidence/failure_events/sha256', '/evidence/failed_stderr/sha256'],
               'TARGET_NAS_PARSE_RECEIPT.json': ['[0]/config/sha256']}
    real_cfg = json.loads((H / 'recovery12/observed/6181/MTR_WOMD_S20261006_NAS.json').read_bytes())
    old_cfg = json.loads((H / 'recovery11/observed/6151/MTR_WOMD_S20261006_NAS.json').read_bytes())
    last = len(real_cfg['fields']['parent_roots']['value']) - 1
    cfg_allowed = ['/fields/parent_roots/value[%d]/lineage_sha256' % last, '/mtr/restart/sha256']
    if len(real_cfg['fields']['verification_roots']['value']) != len(old_cfg['fields']['verification_roots']['value']):
        cfg_allowed.append('/fields/verification_roots/value')
    allowed['MTR_WOMD_S20261006_NAS.json'] = cfg_allowed
    doc_report = {}
    for name in S.DOCS:
        mine = world.p(ROOT + '/evo_nas_cuda_recovery12/' + name).read_bytes()
        theirs = (H / 'recovery12/observed/6181' / name).read_bytes()
        diffs = [list(d) for d in ns['doc_diff'](json.loads(theirs), json.loads(mine))]
        ok = (mine == theirs) if name not in allowed else all(d[0] == 'changed' and d[1] in allowed[name] for d in diffs)
        doc_report[name] = {'byte_equal': mine == theirs, 'differences': diffs, 'ok': ok}
        out['stand-in a0012 document %s matches #6181 (allowed: %s)' % (name, allowed.get(name, 'byte-equal'))] = ok
    # the supervisor's pointer right after the a0012 resume against the manual pointer update (d7fd28dd)
    snap = world.snapshots.get('pointer_before_stage13')
    manual = json.loads(POINTER_NOW.read_bytes())
    ptr_report = {}
    if snap is None:
        out['pointer snapshot after round 1 taken'] = False
    else:
        auto = json.loads(snap)
        for key in ('active_attempt', 'active_training_pid', 'server_serial_pid', 'server_package_root', 'server_work_root',
                    'last_complete_epoch', 'historical_attempts_preserved', 'verified_last_step'):
            ptr_report[key] = auto.get(key) == manual.get(key)
        lcc = dict(manual['last_complete_checkpoint'])
        lcc.pop('source', None)
        ptr_report['last_complete_checkpoint (manual minus source)'] = auto.get('last_complete_checkpoint') == lcc
        ptr_report['nas archive epochs'] = auto.get('nas_archive_epochs_observed') == manual['nas_new_publisher_production_publications_observed']
        ptr_report['last_failure exit_code/observed_utc'] = dict((k, (auto.get('last_failure') or {}).get(k)) for k in ('exit_code', 'observed_utc')) == manual['last_failure']
        for key, ok in ptr_report.items():
            out['pointer after a0012 resume: %s equals manual' % key] = ok
    rec = rj(state / 'records/RESUME_a0012.json') or {}
    facts = rec.get('resumed_from') or {}
    want = c.init_prod['previous_failure']
    for key in ('run_id', 'completed_epochs', 'global_step', 'checkpoint_path', 'checkpoint_sha256', 'config_sha256', 'receipt_sha256', 'last_step'):
        out['a0011 facts gathered by the supervisor: %s equals build (from #6181/#6179)' % key] = facts.get(key) == want.get(key)
    return out, {'documents': doc_report, 'pointer': ptr_report}


def p_chain_checks(res, state):
    out = {}
    out['stopped completed'] = res['stopped_reason'] == 'completed'
    out['bash calls = stage13, launch13, stage14, launch14'] = res['bash'] == CHAIN
    out['records = RESUME_a0013, RESUME_a0014'] = res['records'] == ['RESUME_a0013.json', 'RESUME_a0014.json']
    ptr = res['pointer'] or {}
    out['pointer active a0014'] = ptr.get('active_attempt') == 'cl829-mtr-womd-s20261006-a0014'
    out['pointer history ends a0011, a0012, a0013'] = (ptr.get('historical_attempts_preserved') or [])[-3:] == ['a0011', 'a0012', 'a0013']
    out['pointer last complete epoch 37'] = ptr.get('last_complete_epoch') == 37
    out['pointer status running_after_automatic_resume'] = ptr.get('status') == 'running_after_automatic_resume'
    p13 = (state / 'attempts/a0013/prepare_resume13.py').read_text(encoding='utf-8')
    p14 = (state / 'attempts/a0014/prepare_resume14.py').read_text(encoding='utf-8')
    out['prepare13 Sixth interruption'] = 'Sixth CUDA launch-timeout interruption' in p13
    out['prepare14 Seventh interruption'] = 'Seventh CUDA launch-timeout interruption' in p14
    out['prepare14 no a0012 token'] = 'a0012' not in p14 and 'evo_nas_cuda_recovery12' not in p14
    r13, r14 = rj(state / 'records/RESUME_a0013.json'), rj(state / 'records/RESUME_a0014.json')
    out['RESUME_a0013 files digests equal state files'] = all(sha((state / 'attempts/a0013' / n).read_bytes()) == d for n, d in r13['files'].items())
    out['RESUME_a0014 resumed from a0013 epoch 37'] = r14['resumed_from']['attempt'] == 13 and r14['resumed_from']['completed_epochs'] == 37
    out['RESUME_a0014 previous_failure is a0012 epoch 33'] = r14['previous_failure']['attempt'] == 12 and r14['previous_failure']['completed_epochs'] == 33
    out['RESUME ordinal indexes 5, 6'] = (r13['binding']['ordinal_index'], r14['binding']['ordinal_index']) == (5, 6)
    out['verification PASS both'] = (r13['verification'], r14['verification']) == ('PASS', 'PASS')
    want = ['supervisor_start', 'failure_seen', 'failure_facts', 'stage_start', 'launch_start', 'resumed',
            'failure_seen', 'failure_facts', 'stage_start', 'launch_start', 'resumed', 'supervisor_stopped']
    out['log event order'] = res['log_events'] == want
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--build', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--only', nargs='*')
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=False)
    c = load(Path(a.build), out)
    results = {'python': sys.version.split()[0], 'payload_sha256': sha(c.src), 'code_sha256': c.code_sha,
               'init_payload_equals_build_file': c.init_prod_file_equal, 'scenarios': []}
    failed = []

    def report(name, expect, checks, res, extra=None):
        ok = all(checks.values())
        entry = {'name': name, 'expect': expect, 'passed': ok, 'checks': checks, 'result': res}
        if extra:
            entry['extra'] = extra
        results['scenarios'].append(entry)
        bad = [k for k, v in checks.items() if not v]
        print('SCENARIO %s %s reason=%s bash=%s%s' % (name, 'PASS' if ok else 'FAIL', res.get('stopped_reason'), res.get('bash'),
                                                     (' failed_checks=%s' % bad) if bad else ''))
        if not ok:
            failed.append(name)
            print('  details: %s' % json.dumps(res.get('stopped_details'), default=str)[:1500])

    print('PAYLOAD supervisor sha %s equals code: %s; INIT payload equals build file: %s' % (sha(c.src), sha(c.src) == c.code_sha, c.init_prod_file_equal))
    if sha(c.src) != c.code_sha or not c.init_prod_file_equal:
        failed.append('payload')
    want = lambda n: not a.only or n in a.only

    # ---------------- A: the a0011 -> a0012 transition replayed on the stand-in, then 12 fails at 33 -> 13 completes
    if want('A_replay_11_12_then_chain'):
        def before_bash(world, name, n):
            p = world.p(ROOT + '/auto_resume_s06/CURRENT.json')
            if name.startswith('stage_and_prepare') and p.is_file():
                world.snapshots['pointer_before_stage%d' % n] = p.read_bytes()
        res, world, state, ns = scenario(c, 'A_replay_11_12_then_chain', 'A', {12: ('fail', 33, 6 * 3600), 13: ('complete', 3 * 3600)},
                                         opts={'before_bash': before_bash}, hooks={'real_12': {'R12': c.R12, 'C12': c.C12}})
        checks = common_checks(res)
        checks['stopped completed'] = res['stopped_reason'] == 'completed'
        checks['bash = stage12, launch12, stage13, launch13'] = res['bash'] == ['stage_and_prepare12.sh', 'launch_verify12.sh', 'stage_and_prepare13.sh', 'launch_verify13.sh']
        checks['records = RESUME_a0012, RESUME_a0013'] = res['records'] == ['RESUME_a0012.json', 'RESUME_a0013.json']
        more, extra = a_checks(c, res, world, state, ns)
        checks.update(more)
        report('A_replay_11_12_then_chain', 'manual-equivalent a0012, then one more automatic resume, then completed', checks, res, extra)

    # ---------------- P: production layout (deploy payload), a0012 fails at 33 -> a0013 fails at 37 -> a0014 completes
    PLAN = {12: ('fail', 33, 2 * 3600), 13: ('fail', 37, 4 * 3600), 14: ('complete', 3 * 3600)}
    if want('P_production_chain'):
        res, world, state, ns = scenario(c, 'P_production_chain', 'P', PLAN)
        checks = common_checks(res)
        checks.update(p_chain_checks(res, state))
        report('P_production_chain', 'two automatic resumes from the deployed a0012 layout, then completed', checks, res)

    first_gpu = {}

    def gpu_late(world):
        first_gpu.setdefault('t', world.clock)
        free = '20000' if world.clock - first_gpu['t'] < 2 * 3600 else '24582'
        return [S.GPU1, S.BUS1, '12000', free, '50']
    if want('P22_gpu_free_after_2h'):
        res, world, state, ns = scenario(c, 'P22_gpu_free_after_2h', 'P', PLAN, opts={'card': gpu_late})
        checks = common_checks(res)
        checks.update(p_chain_checks(res, state))
        r13 = rj(state / 'records/RESUME_a0013.json')
        checks['admitted card free 24582'] = r13['card_at_admission'][3] == '24582'
        report('P22_gpu_free_after_2h', 'GPU1 below admission for 2 h, then admitted; chain completes', checks, res)

    def lcc(world, k):
        return world.att[k]['lcc']

    def stop_file(world, state):
        (state / 'STOP').write_bytes(b'')

    def stop_on_first_card(world):
        world.p(ROOT + '/auto_resume_s06/STOP').write_bytes(b'')
        return [S.GPU1, S.BUS1, '20000', '12000', '90']

    def rewrite_exit2(world, k):
        world.write_json('%s/fr%d/s20261006/exit.json' % (ROOT, k), {'exit_code': 2, 'observed_utc': 'stand-in'}, 'wb')

    def lineage_extra(world, k):
        world.append_jsonl('%s/runs/%s/RUN_LINEAGE.jsonl' % (ROOT, S.ident(k)), {'kind': 'checkpoint_started', 'epoch': 34})

    def archive_twice(world, k):
        x = lcc(world, k)
        world.append_jsonl(world.rundir(k) + '/run_events.jsonl', {'kind': 'nas_archive_complete', 'attempts': 2, 'checkpoint': x['checkpoint_path']})

    def replica_of(world, k):
        return world.read_json(lcc(world, k)['checkpoint_path'] + '.tensor_digests.json')['replica']

    def tamper_doc(world, n):
        p = ROOT + '/evo_nas_cuda_recovery%d/application_nas.json' % n
        doc = world.read_json(p)
        doc['stand_in_extra'] = True
        world.write_json(p, doc, 'wb')

    def bad_receipt_line(world, n, text):
        rc, stdout = world.stage(n, text)
        return rc, re.sub(r'(CL829_CUDA_RESUME_RECEIPT_SHA )[0-9a-f]{64}', r'\g<1>' + '0' * 64, stdout)

    cases = [
        ('F01_operator_stop_at_start', {}, {}, {}, None, stop_file, 'operator_stop', [], []),
        ('F02_driver_gone_without_serial_exit', {12: ('vanish', 3600)}, {}, {}, None, None, 'driver_gone_without_serial_exit', [], []),
        ('F03_completed', {12: ('complete', 3600)}, {}, {}, None, None, 'completed', [], []),
        ('F04_seed07_failure', {12: ('serial_exit', {'error': PRESERVE07, 'exit_code': 1}, 3600)}, {}, {}, None, None, 'serial_exit_outside_scope', [], []),
        ('F05_child_alive_after_serial_exit', PLAN, {}, {'after_fail': lambda w, k: w.live.__setitem__(*w.att[k]['child'])}, None, None,
         'processes_alive_after_serial_exit', [], []),
        ('F06_child_exit_2', PLAN, {}, {'after_fail': rewrite_exit2}, None, None, 'child_exit_not_1', [], []),
        ('F07_failure_type_oom', {12: ('fail', 33, 3600, {'failure_type': 'OutOfMemoryError', 'message': 'CUDA out of memory'})}, {}, {}, None, None,
         'failure_type_outside_scope', [], []),
        ('F08_same_epoch_fails_again_no_new_checkpoint', {12: ('fail', 27, 3600)}, {}, {}, None, None, 'no_new_published_checkpoint', [], []),
        ('F09_lineage_last_row_mismatch', PLAN, {}, {'after_fail': lineage_extra}, None, None, 'lineage_last_row_mismatch', [], []),
        ('F10_archive_attempts_2', PLAN, {}, {'after_fail': archive_twice}, None, None, 'nas_archive_not_complete_once', [], []),
        ('F11_replica_size_differs', PLAN, {}, {'after_fail': lambda w, k: w.write(replica_of(w, k), b'x', 'ab')}, None, None, 'replica_size_differs', [], []),
        ('F12_replica_tensor_receipt_differs', PLAN, {}, {'after_fail': lambda w, k: w.write(replica_of(w, k) + '.tensor_digests.json', b' ', 'ab')}, None, None,
         'replica_tensor_receipt_differs', [], []),
        ('F13_next_epoch_checkpoint_present', PLAN, {}, {'after_fail': lambda w, k: w.write('%s/runs/%s/checkpoints/epoch=034-%s.ckpt.tmp' % (ROOT, S.ident(k), w.att[k]['branch']), b'')},
         None, None, 'next_epoch_checkpoint_present', [], []),
        ('F14_checkpoint_missing', PLAN, {}, {'after_fail': lambda w, k: w.remove(lcc(w, k)['checkpoint_path'])}, None, None, 'checkpoint_missing', [], []),
        ('F15_replica_missing', PLAN, {}, {'after_fail': lambda w, k: w.remove(replica_of(w, k))}, None, None, 'replica_missing', [], []),
        ('F16_package_binding_differs', PLAN, {}, {}, None, lambda w, s: w.write(ROOT + '/evo_nas_cuda_recovery12/MTR_WOMD_S20261006_NAS.json', b' ', 'ab'),
         'attempt_binding_differs', [], []),
        ('F17_next_attempt_root_exists', PLAN, {}, {}, None, lambda w, s: w.p(ROOT + '/fr13').mkdir(), 'next_attempt_root_exists', [], []),
        ('F18_template_tampered', PLAN, {}, {}, None, lambda w, s: (s / 'attempts/a0012/prepare_resume12.py').open('ab').write(b'#'),
         'template_digest_differs', [], []),
        ('F19_disk_below_50GiB', PLAN, {'disk_free': 40 * 2 ** 30}, {}, None, None, 'disk_free_below_50GiB', [], []),
        ('F20_gpu_identity_differs', PLAN, {'card': lambda w: [S.GPU0, '00000000:02:00.0', '100', '32000', '0']}, {}, None, None, 'gpu_identity_differs', [], []),
        ('F21_gpu1_never_admissible', PLAN, {'card': lambda w: [S.GPU1, S.BUS1, '20000', '12000', '90']}, {}, None, None, 'gpu1_not_admissible', [], []),
        ('F23_task_process_alive_before_stage', PLAN, {'task_processes': [424242]}, {}, None, None, 'task_process_alive_before_stage', [], []),
        ('F24_stage_rc_1', PLAN, {'bash': {('stage_and_prepare', 13): lambda w, n, t: (1, 'stand-in stage failure\n')}}, {}, None, None,
         'stage_failed', ['stage_and_prepare13.sh'], []),
        ('F25_stage_timeout_no_signal', PLAN, {'bash': {('stage_and_prepare', 13): lambda w, n, t: (None, 'partial\n')}}, {}, None, None,
         'stage_failed', ['stage_and_prepare13.sh'], []),
        ('F26_stage_receipt_line_differs', PLAN, {'bash': {('stage_and_prepare', 13): bad_receipt_line}}, {}, None, None,
         'stage_receipt_line_differs', ['stage_and_prepare13.sh'], []),
        ('F27_staged_driver_differs', PLAN, {}, {'stage_after_files': lambda w, n, control: w.write(control + '/run_three_seeds_nas.py', b'\n', 'ab')}, None, None,
         'staged_driver_differs', ['stage_and_prepare13.sh'], []),
        ('F28_document_outside_allow_list', PLAN, {}, {'stage_after_prepare': tamper_doc}, None, None, 'document_check_failed', ['stage_and_prepare13.sh'], []),
        ('F29_parent_root_not_appended', PLAN, {}, {'skip_parent_root': True}, None, None, 'document_check_failed', ['stage_and_prepare13.sh'], []),
        ('F30_launch_not_submitted', PLAN, {}, {'launch_mode': {13: 'not_submitted'}}, None, None, 'launch_not_submitted',
         ['stage_and_prepare13.sh', 'launch_verify13.sh'], []),
        ('F31_verify_fails_after_submit', PLAN, {}, {'launch_mode': {13: 'verify_fails'}}, None, None, 'launch_verification_failed',
         ['stage_and_prepare13.sh', 'launch_verify13.sh'], ['RESUME_a0013.json']),
        ('F32_readback_without_rng_event', PLAN, {}, {'launch_mode': {13: 'no_rng_event'}}, None, None, 'launch_verification_failed',
         ['stage_and_prepare13.sh', 'launch_verify13.sh'], ['RESUME_a0013.json']),
        ('F34_auto_resume_budget', PLAN, {}, {}, {'MAX_AUTO_RESUMES': 1}, None, 'auto_resume_budget_exhausted',
         ['stage_and_prepare13.sh', 'launch_verify13.sh'], ['RESUME_a0013.json']),
        ('F35_operator_stop_during_gpu_wait', PLAN, {'card': stop_on_first_card}, {}, None, None, 'operator_stop', [], []),
        ('F36_operator_stop_after_stage', PLAN, {}, {'stage_after_prepare': lambda w, n: w.p(ROOT + '/auto_resume_s06/STOP').write_bytes(b'')}, None, None,
         'operator_stop_after_stage', ['stage_and_prepare13.sh'], []),
        ('F37_unexpected_error', PLAN, {}, {}, None, lambda w, s: w.write(ROOT + '/fr12/serial_launch.json', b'{not json', 'wb'), 'supervisor_error', [], []),
        ('F38_failure_after_final_epoch', {12: ('fail', 40, 3600)}, {}, {}, None, None, 'failure_after_final_epoch', [], []),
    ]
    for name, plan, opts, hooks, patch, pre, reason, bash, records in cases:
        if not want(name):
            continue
        res, world, state, ns = scenario(c, name, 'P', plan, opts, hooks, patch, pre)
        checks = common_checks(res)
        checks['stop reason %s' % reason] = res['stopped_reason'] == reason
        checks['bash calls %s' % bash] = res['bash'] == bash
        checks['records %s' % records] = res['records'] == records
        if not records:
            checks['pointer not written'] = res['pointer'] is None
        if name == 'F21_gpu1_never_admissible':
            checks['waited more than 6 h'] = (res['stopped_details'] or {}).get('waited_s', 0) > 6 * 3600
        if name == 'F25_stage_timeout_no_signal':
            checks['rc None'] = (res['stopped_details'] or {}).get('rc', 'x') is None
        if name in ('F31_verify_fails_after_submit', 'F32_readback_without_rng_event'):
            ptr = res['pointer'] or {}
            checks['pointer names a0013'] = ptr.get('active_attempt') == 'cl829-mtr-womd-s20261006-a0013'
            checks['pointer status launched_verification_failed_supervisor_stopped'] = ptr.get('status') == 'launched_verification_failed_supervisor_stopped'
            rec = rj(state / 'records/RESUME_a0013.json') or {}
            checks['record verification FAILED'] = rec.get('verification') == 'FAILED'
            if name == 'F32_readback_without_rng_event':
                checks['problem recovery_events'] = any(p.get('check') == 'recovery_events' for p in rec.get('problems', []))
        if name == 'F34_auto_resume_budget':
            checks['stopped at attempt 13'] = (res['stopped_details'] or {}).get('attempt') == 13
        report(name, reason, checks, res)

    if want('F33_second_start_refused'):
        res, world, state, ns = scenario(c, 'F33_second_start_refused', 'P', PLAN, pre=stop_file, second_start=True)
        checks = common_checks(res)
        checks['first run stops operator_stop'] = res['stopped_reason'] == 'operator_stop'
        checks['second start refused by lock.json'] = str(res['outcome'].get('second_start', '')).startswith('SystemExit: lock.json exists')
        report('F33_second_start_refused', 'second start in the same state directory refused', checks, res)

    results['failed'] = failed
    results['result'] = 'PASS' if not failed else 'FAIL'
    with open(str(out / 'LOOP_RESULTS.json'), 'x', encoding='utf-8') as h:
        json.dump(results, h, indent=2, sort_keys=True, default=str)
    print('RESULT %s %d scenarios, failed: %s' % (results['result'], len(results['scenarios']), failed))


if __name__ == '__main__':
    main()
