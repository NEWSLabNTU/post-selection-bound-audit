"""Rehearsal of the whole chain with SYNTHETIC labels (CL436 stand-in A) on 241, in the formal process layout and order.
Every case starts wmo_label.py as its own process, exactly as the formal run will.
usage: rehearse.py CFG_DIR OUT_DIR [case ...]        CFG_DIR holds config_standin.json and config_real.json
"""
import json
import os
import subprocess
import sys
import time

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, CODE)
import wmo_common as U  # noqa: E402

TMP = '/home/thsxw/cl131/cl1005_multiobj/womd/tmp'


def lines(p):
    return [json.loads(x) for x in open(p, encoding='utf-8')] if os.path.exists(p) else []


class Case:
    def __init__(self, out, base):
        self.out, self.base, self.res = out, base, {}

    def go(self, name, root=None, expect=0, test=None, edit=None, mode='standin', base=None, extra=()):
        """Run one process; returns the facts the checks look at."""
        d = os.path.join(self.out, name)
        os.mkdir(d)
        cfg = json.loads(json.dumps(base or self.base))
        cfg['access_log'] = os.path.join(d, 'ACCESS_LOG.jsonl')
        if test:
            cfg['test'] = test
        if edit:
            edit(cfg, d)
        p = os.path.join(d, 'config.json')
        U.put_json(p, cfg)
        root = root or os.path.join(d, 'root')
        t = time.time()
        with open(os.path.join(d, 'stdout.txt'), 'wb') as f:
            rc = subprocess.run(['ionice', '-c2', '-n7', 'nice', '-n', '19', sys.executable, '-B', os.path.join(CODE, 'wmo_label.py'), '--config', p,
                                 '--config-sha', U.sha_file(p), '--mode', mode, '--root', root, *extra], stdout=f, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL).returncode
        last = json.loads(open(os.path.join(d, 'stdout.txt'), encoding='utf-8').read().strip().splitlines()[-1])
        run = os.path.join(root, 'run')
        facts = {'rc': rc, 'expected_rc': expect, 'outcome': last.get('outcome'), 'category': last.get('category'), 'stage': last.get('stage'), 'detail': last.get('detail'),
                 'label_openings': last.get('label_openings'), 'seconds': round(time.time() - t, 1),
                 'access_records': len([x for x in os.listdir(run) if x.startswith('ACCESS_')]) if os.path.isdir(run) else 0,
                 'log_events': [x['event'] for x in lines(cfg['access_log'])], 'main': os.path.exists(root + '/RESULTS_MAIN.json'),
                 'descriptive': os.path.exists(root + '/RESULTS_DESCRIPTIVE.json')}
        facts['events'] = lines(run + '/EVENTS.jsonl')
        self.res[name] = facts
        return root, facts, cfg


def strip(o):
    if isinstance(o, dict):
        return {k: strip(v) for k, v in o.items() if k not in ('timing', 'config_sha256', 'child_failures', 'child_command_used')}
    return [strip(v) for v in o] if isinstance(o, list) else o


def main():
    cfg_dir, out = sys.argv[1], sys.argv[2]
    want = set(sys.argv[3:])
    os.umask(0o077)
    os.makedirs(out, exist_ok=True)
    base = json.load(open(os.path.join(cfg_dir, 'config_standin.json'), encoding='utf-8'))
    real = json.load(open(os.path.join(cfg_dir, 'config_real.json'), encoding='utf-8'))
    C = Case(out, base)
    checks = {}

    def check(name, **kv):
        checks[name] = kv
        print(U.now(), name, 'PASS' if all(kv.values()) else 'FAIL', json.dumps({k: v for k, v in kv.items() if not v}), flush=True)
    truth = base['standin_truth'][0]
    sel = lambda n: not want or n in want  # noqa: E731
    short = {'forward_scenes': 60}
    stages = lambda f: [e['stage'] for e in f['events'] if e['event'] == 'stage']  # noqa: E731
    # ---------------------------------------------------------------- 1. the label process opens once
    if sel('full'):
        root, f, _ = C.go('full')
        s = stages(f)
        m = json.load(open(root + '/RESULTS_MAIN.json')) if f['main'] else {}
        check('full', rc=f['rc'] == 0, one_opening=f['label_openings'] == 1 and f['access_records'] == 1,
              start_line_before_opening=s.index('start_line_written') < s.index('labels_opening') and f['log_events'] == ['reserved_before_open', 'closed'],
              s_f0_bitwise=all(all(c.values()) for c in m.get('checks', {}).values()) and len(m.get('checks', {})) == 3, both_results=f['main'] and f['descriptive'])
        check('k1_arm_equals_s_f0', **{'%s_%s' % (nm, s): m.get('checks', {}).get(s, {}).get(nm) is True for s in ('20261006', '20261007', '20261008')
                                       for nm in ('k1_arm_total_bitwise', 'k1_arm_action_row_identical', 'k1_arm_no_forward')})
        before = sorted((x, os.stat(os.path.join(dp, x)).st_mtime_ns) for dp, _, fs in os.walk(root) for x in fs)
        _, g, _ = C.go('full_second_start_must_fail', root=root, expect=3)
        after = sorted((x, os.stat(os.path.join(dp, x)).st_mtime_ns) for dp, _, fs in os.walk(root) for x in fs)
        check('second_start_refused', rc=g['rc'] == 3, nothing_opened=g['label_openings'] == 0, no_log_line=g['log_events'] == [], root_untouched=before == after)
    # ---------------------------------------------------------------- 2. the child fails and is retried
    if sel('child'):
        root2, f, _ = C.go('child_crashes_once', test={'child': {'crash_after': 700, 'crash_once_marker': TMP + '/once_%d' % os.getpid(), 'probe_label': truth}})
        pr = [e for e in f['events'] if e['event'] == 'child_probe'][-1]['result']
        ok = os.path.exists(os.path.join(out, 'full', 'root', 'RESULTS_MAIN.json'))
        same = [strip(json.load(open(os.path.join(out, 'full', 'root', x)))) == strip(json.load(open(os.path.join(root2, x)))) for x in ('RESULTS_MAIN.json', 'RESULTS_DESCRIPTIVE.json')] if ok and f['descriptive'] else [False]
        check('child_crash_retry', rc=f['rc'] == 0, failed_once=sum(e['event'] == 'child_failed' for e in f['events']) == 1, after_opening=[e['event'] if e['event'] == 'child_failed' else e.get('stage') for e in f['events']].index('child_failed') >
              [e.get('stage') for e in f['events']].index('labels_closed'), one_opening=f['label_openings'] == 1 and f['access_records'] == 1, same_results_as_full=all(same))
        check('child_cannot_read_label', open_refused=pr['probe'] in ('FileNotFoundError', 'PermissionError'), not_visible=pr['visible'] is False)
    if sel('fallback'):
        _, f, _ = C.go('gpu_child_dead_cpu_fallback', test=dict(short, child={'crash_after': 60, 'crash_sticky_marker': TMP + '/gpu_%d' % os.getpid(), 'crash_device': 'cuda:0'}), edit=lambda c, d: c.update(backoff_seconds=1))
        check('cpu_fallback', rc=f['rc'] == 0, moved_to_cpu=any(e['event'] == 'next_command' for e in f['events']), one_opening=f['access_records'] == 1, both_results=f['main'] and f['descriptive'])
    if sel('child_dead'):
        root3, f, _ = C.go('all_children_dead_must_stop', expect=4, test=dict(short, child={'crash_after': 60, 'crash_sticky_marker': TMP + '/all_%d' % os.getpid()}), edit=lambda c, d: c.update(backoff_seconds=1))
        _, g, _ = C.go('all_children_dead_restart_must_fail', root=root3, expect=3)
        check('dead_children_stop', rc=f['rc'] == 4 and f['category'] == 'PoolStop', no_reopening=f['access_records'] == 1 and f['label_openings'] == 1, end_line=f['log_events'] == ['reserved_before_open', 'closed'],
              restart_refused=g['rc'] == 3 and g['label_openings'] == 0)
    # ---------------------------------------------------------------- 3. the label process itself fails
    if sel('label_fails'):
        root4, f, _ = C.go('fails_after_opening_must_stop', expect=4, test={'fail_at': 'labels_closed'})
        _, g, _ = C.go('restart_after_failure_must_fail', root=root4, expect=3)
        check('label_failure_stops', rc=f['rc'] == 4, no_results=not f['main'] and not f['descriptive'], end_line=f['log_events'] == ['reserved_before_open', 'closed'], restart_refused=g['rc'] == 3 and g['label_openings'] == 0)
        _, f, _ = C.go('fails_after_main_keeps_main', expect=4, test=dict(short, fail_at='descriptive_select'))
        check('main_results_survive', rc=f['rc'] == 4, main_kept=f['main'] and not f['descriptive'], one_opening=f['access_records'] == 1)

        def spoil(c, d):
            p = c['products']['seeds']['20261007']['aggregates']
            doc = json.load(open(p[0], encoding='utf-8'))
            ch = doc['arms']['per_fold']['S|F0'][2]['chosen']
            ch['lam'] = 0.5 if ch['lam'] != 0.5 else 1.0
            q = os.path.join(d, 'AGG_SPOILED.json')
            U.put_json(q, doc)
            c['products']['seeds']['20261007']['aggregates'] = [q, U.sha_file(q)]
        _, f, _ = C.go('wrong_stored_choice_must_stop', expect=4, edit=spoil)
        check('check_2_detects_a_wrong_choice', rc=f['rc'] == 4 and f['category'] == 'CheckStop', no_results=not f['main'], right_seed_only=[e['S_F0_total_bitwise'] for e in f['events'] if e['event'] == 'check_2'] == [True, False, True])
    # ---------------------------------------------------------------- 3b. a sign error must be stopped by the second check (supplement CL1020-33)
    if sel('k1'):
        for flip in ('baseline', 'error', 'displacement', 'scorer'):
            _, f, _ = C.go('k1_%s_sign_flipped_must_stop' % flip, expect=4, test={'flip': flip})
            ev = [e for e in f['events'] if e['event'] == 'check_2']
            check('k1_detects_%s_sign' % flip, rc=f['rc'] == 4 and f['category'] == 'CheckStop', all_seeds_flagged=len(ev) == 3 and not any(e['k1_arm_total_bitwise'] for e in ev),
                  only_the_scorer_route_sees_a_scorer_error=flip != 'scorer' or all(e['S_F0_total_bitwise'] for e in ev), no_results=not f['main'] and not f['descriptive'],
                  one_opening=f['access_records'] == 1, end_line=f['log_events'] == ['reserved_before_open', 'closed'])
    # ---------------------------------------------------------------- 4. start line before the opening
    if sel('log'):
        _, f, _ = C.go('start_line_unwritable_must_refuse', expect=3, edit=lambda c, d: c.update(access_log=os.path.join(d, 'no_such_dir', 'LOG.jsonl')))
        check('no_start_line_no_opening', rc=f['rc'] == 3, nothing_opened=f['label_openings'] == 0 and f['access_records'] == 0)
        _, f, _ = C.go('fails_between_line_and_opening', expect=3, test={'fail_at': 'start_line_written'})
        check('line_without_opening_is_closed', rc=f['rc'] == 3, nothing_opened=f['label_openings'] == 0 and f['access_records'] == 0, end_line=f['log_events'] == ['reserved_before_open', 'closed'])
    # ---------------------------------------------------------------- 5. real mode refuses without its release (no provider is built, no label path opened)
    if sel('release'):
        _, f, _ = C.go('real_without_release_must_refuse', expect=3, mode='real', base=real)
        check('real_needs_release', rc=f['rc'] == 3 and f['category'] == 'Refused' and 'release' in f['detail'], nothing_opened=f['label_openings'] == 0 and f['access_records'] == 0 and f['log_events'] == [])
        p = os.path.join(out, 'fake_release.json')
        U.put_json(p, {'purpose': 'CL1005-WOMD-multi-object-single-read', 'mode': 'real', 'run_root': '/elsewhere', 'config_sha256': 'x', 'registered_release': ['/x', '0' * 64], 'owner_ruling': ['/x', '0' * 64], 'shared_log_start_line_sha256': 'L'})
        _, f, _ = C.go('real_with_foreign_release_must_refuse', expect=3, mode='real', base=real, extra=('--release', p, '--release-sha', U.sha_file(p), '--shared-line', 'L'))
        check('foreign_release_refused', rc=f['rc'] == 3 and 'run root' in f['detail'], nothing_opened=f['label_openings'] == 0 and f['access_records'] == 0)
    ok = all(all(c.values()) for c in checks.values())
    U.put_json(os.path.join(out, 'REHEARSAL_%s.json' % ('_'.join(sorted(want)) or 'all')), {'pass': ok, 'checks': checks, 'cases': C.res, 'finished': U.now(), 'labels': 'synthetic (CL436 stand-in A)'})
    print('REHEARSAL', 'PASS' if ok else 'FAIL', flush=True)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
