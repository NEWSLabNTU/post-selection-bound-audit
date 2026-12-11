"""CL v0.97: do the tests bite?  Each mutation weakens one defence in a temporary copy of the tools; the named test group must then fail.  An unchanged copy is run first as the control.
Run on Linux (WSL), inside the private tmpfs:  tests/wsl_private_tmpfs.sh python3 -B -I tests/mutation_check_cl97.py <out-json>
The real files are not changed; copies live in the tmpfs."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REAL = Path(__file__).resolve().parent.parent
FILES = ('remote_lib_cl97.py', 'remote_g1_deploy.py', 'remote_g3a_start.py', 'remote_g3b_read.py', 'wait_wrapper_g3a.py', 'runner_common_cl97.py', 'run_g1_deploy.py', 'run_g3a_start.py', 'run_g3b_read.py')
L, G1, G3A, G3B, W, RC, RUN1, RUN3A, RUN3B = FILES

# (label, file, old, new, group): old must occur exactly once; group 'runner' is test_run_cl97.py
M = (
    # G1
    ('G1 create without O_EXCL', G1, 'os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 'os.open(path, os.O_CREAT | os.O_WRONLY, 0o600)', 'g1'),
    ('G1 check after the write removed', G1, "    if not target_ok or not all(unchanged.values()):\n", "    if False:\n", 'g1'),
    ('G1 after-write SHA not compared', G1, "out['all_ok'] = out['regular'] and out['mode_is_0444'] and out['size_equal'] and out['sha_equal']", "out['all_ok'] = out['regular'] and out['mode_is_0444'] and out['size_equal']", 'g1'),
    ('G1 after-write size not compared', G1, "out['all_ok'] = out['regular'] and out['mode_is_0444'] and out['size_equal'] and out['sha_equal']", "out['all_ok'] = out['regular'] and out['mode_is_0444'] and out['sha_equal']", 'g1'),
    ('G1 after-write mode not compared', G1, "out['all_ok'] = out['regular'] and out['mode_is_0444'] and out['size_equal'] and out['sha_equal']", "out['all_ok'] = out['regular'] and out['size_equal'] and out['sha_equal']", 'g1'),
    ('G1 no fchmod', G1, 'os.fchmod(fd, 0o444)', 'pass', 'g1'),
    ('G1 writes despite a failed check', G1, "    if not columns['allowed_to_continue']:\n", "    if False:\n", 'g1'),
    ('G1 base config not checked', G1, "    c('base_config_sha_equal', b.get('equal_to_bound'), sha256=b.get('sha256_whole_file'), state=b.get('state'))\n", '', 'g1'),
    ('G1 target absence not checked', G1, "    c('target_absent', True if t.get('state') == ABSENT else False if t.get('state') == PRESENT else None, state=t.get('state'))\n", '', 'g1'),
    ('G1 load_config not run', G1, "    s_load_config(ctx)\n    lc = ctx.get('load_config') or {}\n", "    lc = {'returncode': 0}\n", 'g1'),
    ('G1 removes a partial file', G1, "        emit('write', err(exc), written=False, stage=stage, note='not overwritten, not removed, not repaired')\n", "        emit('write', err(exc), written=False, stage=stage, note='x')\n        os.unlink(DEPLOYED['path'])\n", 'g1'),
    # the own-session gap
    ('gap accepted by the name alone', L, "    return {'accepted': not failed, 'failed': failed,", "    return {'accepted': row.get('comm') == 'sshd', 'failed': failed,", 'gap'),
    ('gap ignores other gaps', L, "        'other_gaps_zero': bool(gaps) and all(gaps.get(k) == 0 for k in OTHER_GAPS),\n", "", 'gap'),
    ('gap keeps the old G2 identity', L, "        'not_the_g2_identity': bool(row) and (row.get('pid'), row.get('start_ticks')) != (stale.get('pid'), stale.get('start_ticks')),\n", "", 'gap'),
    ('gap not tied to the top of the chain', L, "        'gap_row_is_top_of_chain': bool(row) and top.get('pid') == row.get('pid') and top.get('start_ticks') == row.get('start_ticks'),\n", "", 'gap'),
    ('gap ignores readable references', L, "        'no_readable_reference': scan.get('complete') is True and not scan.get('driver_rule_references') and not scan.get('references')\n                                 and not scan.get('project_processes') and not scan.get('h5_scope_processes'),\n", "", 'gap'),
    ('gap extends to more than one process', L, "        'exactly_one_gap': len(rows) == 1 and gaps.get('own_session_unreadable') == 1,\n", "", 'gap'),
    ('gap ignores the cgroup', L, "        'cgroup_is_a_session_scope': isinstance(cgroup, str) and SCOPE_SESSION_RE.match(cgroup) is not None,\n", "", 'gap'),
    ('gap uid not checked', L, "        'uids_all_this_account': row.get('uids') == [own_uid] * 4,\n", "", 'gap'),
    ('the None of a gap rewritten to True', L, "    return None, own_session_gap(scan, me, own_uid, account, stale)\n", "    return True, own_session_gap(scan, me, own_uid, account, stale)\n", 'gap'),
    ('any unknown allowed', L, "    outside = [u for u in unknown if u not in allowed_unknown]\n", "    outside = []\n", 'gap'),
    # the start check
    ('G3a starts despite the decision', G3A, "    if not columns['allowed_to_continue']:\n", "    if False:\n", 'g3a_check'),
    ('partial margin always holds', G3A, "None if not partial_known else partial >= SB.FLOOR,", "True,", 'g3a_check'),
    ('exception does not require the view as the only cause', G3A, "                              and gates['missing_inputs'] == EXTERNAL_MISSING_ONLY)\n", "                              )\n", 'g3a_check'),
    ('exception does not require a complete enumeration', G3A, "    view_is_the_only_cause = (iso.get('read_complete') is True and iso.get('complete') is not True and", "    view_is_the_only_cause = (iso.get('complete') is not True and", 'g3a_check'),
    ('exception widened to the stage gates', G3A, "EXTERNAL_UNKNOWN = ('isolation_read_view_confirmed', 'gate_realtime', 'gate_completion', 'four_gates_passed')", "EXTERNAL_UNKNOWN = ('isolation_read_view_confirmed', 'gate_realtime', 'gate_completion', 'four_gates_passed', 'gate_stage_next', 'gate_stage_completion')", 'g3a_check'),
    ('final scan not judged', G3A, "gaps = process_criteria(rows, c, ('process_scan', 'process_scan_final'))", "gaps = process_criteria(rows, c, ('process_scan',))", 'g3a_check'),
    ('token dir not checked', L, "    c('acceptance_token_dir_absent', absent('token_dir'), state=acc_state('token_dir'))\n", '', 'g3a_check'),
    ('tree not compared', G3A, "None if not complete else t['tree_state_sha256'] == EXPECTED_TREE, sha256=", "True, sha256=", 'g3a_check'),
    ('ledger actual not compared', G3A, " and row.get('actual_written_bytes') == want_actual and close.get('committed_residual_bytes') == want_actual, row=row)", ", row=row)", 'g3a_check'),
    # the start: key branches
    ('wrapper inherits the SSH stdout', G3A, "stdin=subprocess.DEVNULL, stdout=log_fd, stderr=log_fd, cwd=CONTROL,", "stdin=subprocess.DEVNULL, cwd=CONTROL,", 'start'),
    ('wrapper without its own session', G3A, "stderr=log_fd, cwd=CONTROL, start_new_session=True, close_fds=True)", "stderr=log_fd, cwd=CONTROL, close_fds=True)", 'start'),
    ('wrapper argv names the product', G3A, "LDIR + '/wait_wrapper.py', LDIR]", "LDIR + '/wait_wrapper.py', LDIR, OUT]", 'start'),
    ('wrapper cwd in the product', G3A, "stderr=log_fd, cwd=CONTROL, start_new_session=True,", "stderr=log_fd, cwd=OUT, start_new_session=True,", 'start'),
    ('wrapper keeps stdin open', G3A, "[PAYLOAD['python'], '-B', '-I', '-S', LDIR + '/wait_wrapper.py', LDIR], stdin=subprocess.DEVNULL,", "[PAYLOAD['python'], '-B', '-I', '-S', LDIR + '/wait_wrapper.py', LDIR], stdin=None,", 'start'),
    ('start after a broken stdout', G3A, "    emit('start_decision', **columns)\n", "    safe_emit('start_decision', **columns)\n", 'start'),
    ('post-start emit failure ends the run early without care', G3A, "    try:\n        emit(section, row, **kw)\n    except OSError:\n        pass\n", "    emit(section, row, **kw)\n", 'start'),
    ('wrapper writes no exit record', W, "    rc = proc.wait()\n    write_new(ldir + '/exit_record.json',", "    rc = proc.wait()\n    return 0\n    write_new(ldir + '/exit_record.json',", 'start'),
    ('wrapper invents rc 0', W, "'returncode': rc if rc >= 0 else None, 'term_signal': -rc if rc < 0 else None,", "'returncode': 0, 'term_signal': None,", 'start'),
    ('wrapper loses the signal', W, "'term_signal': -rc if rc < 0 else None,", "'term_signal': None,", 'start'),
    ('wrapper overwrites its logs', W, "out = os.open(ldir + '/driver.stdout.log', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", "out = os.open(ldir + '/driver.stdout.log', os.O_CREAT | os.O_WRONLY, 0o644)", 'start'),
    ('driver shares the wrapper session', W, "cwd=spec['cwd'], start_new_session=True, close_fds=True)", "cwd=spec['cwd'], close_fds=True)", 'start'),
    ('driver cwd in the product', W, "cwd=spec['cwd'], start_new_session=True", "cwd=spec['driver_argv'][9], start_new_session=True", 'start'),
    ('stable identity claimed without a second sample', G3A, "    stable = (len(seen) > 1 and type(driver.get('start_ticks')) is int and all(isinstance(d, dict) and d.get('start_ticks') == driver['start_ticks'] and d.get('state') not in ('Z', 'X') for d in seen))\n", "    stable = True\n", 'start'),
    # G3b
    ('G3b reads the run while it runs', G3B, "    if state == 'EXIT_RECORDED':\n        s_after_exit(ctx, True)\n", "    if True:\n        s_after_exit(ctx, True)\n", 'g3b'),
    ('record missing called a result', G3B, "    return 'UNKNOWN', 'exit_record_missing_both_gone' if a_w is False else 'exit_record_missing_wrapper_state_not_readable', facts\n", "    return 'EXIT_RECORDED', 'exit_record_missing_both_gone', facts\n", 'g3b'),
    ('contradiction ignored', G3B, "    if wrong:\n        return 'UNKNOWN', 'identity_contradiction', facts\n", "", 'g3b'),
    ('partial record accepted', G3B, "    if exit_state not in (ABSENT, PRESENT):\n        return 'UNKNOWN', 'exit_record_unreadable', facts\n", "", 'g3b'),
    ('over-cap file read as head', G3B, "    if s.st_size > cap:\n", "    if False:\n", 'g3b'),
    ('change during the read not checked', G3B, "    if not meta['complete'] or (final.st_size, final.st_mtime_ns, final.st_ino) != (s.st_size, s.st_mtime_ns, s.st_ino):\n", "    if not meta['complete']:\n", 'g3b'),
    ('two run dirs: picks the last', G3B, "    if len(runs) == 1:\n        run = TOKEN_DIR + '/' + runs[0]\n", "    if runs:\n        run = TOKEN_DIR + '/' + runs[-1]\n", 'g3b'),
    ('product read when the record is missing', G3B, "    if not full:\n", "    if False:\n", 'g3b'),
    ('section 4.3 always fits', RUN3B, "'未取得' if not known else '相符' if got == want else '不符'", "'未取得' if not known else '相符'", 'g3b'),
    ('section 4.3 unknown read as a fit', RUN3B, "'未取得' if not known else '相符' if got == want else '不符'", "'相符' if got == want or not known else '不符'", 'g3b'),
    ('a part missing is accepted', RUN3B, "if data is None or C.sha(data) != m.get('sha256') or len(data) != m.get('retrieved_bytes'):", "if data is None:", 'g3b'),
    # runners
    ('driver rc not required', RUN3B, "        rc0 = exit_rec.get('outcome') == 'driver_exited' and exit_rec.get('returncode') == 0\n", "        rc0 = True\n", 'runner'),
    ('g3b identity against G3a not compared', RUN3B, "    if identity.get('contradiction'):\n", "    if False:\n", 'runner'),
    ('g3b wrapper SHA not compared', RUN3B, "    elif wrapper_differs:\n", "    elif False:\n", 'runner'),
    ('g3b reads out of order', RUN3B, "    for k in range(1, n):\n", "    for k in range(1, 1):\n", 'runner'),
    ('existing attempt ignored', RC, "    if existing:\n", "    if False:\n", 'runner'),
    ('no two-step confirmation', RC, "    if confirmed is None:\n", "    if False:\n", 'runner'),
    ('stdin SHA not compared', RC, "    if stdin_sha != want:\n", "    if False:\n", 'runner'),
    ('listing problems ignored', RC, "    if blocks['problems']:\n", "    if False:\n", 'runner'),
    ('remote completion never unknown', RC, "    result['remote_completion_unknown'] = rc is None or rc == 255 or done is None or not result['last_row_is_done']\n", "    result['remote_completion_unknown'] = False\n", 'runner'),
    ('g3a does not need G1', RUN3A, "    return {'g1_judgement': str(path), 'deployed_ok': ok, 'problems': [] if ok else ['G1 judgement does not record deployed_ok']}\n", "    return {'problems': []}\n", 'skip'),
    ('g3a without a G1 file passes', RUN3A, "        return {'g1_judgement': str(path), 'problems': ['G1 judgement missing or unreadable: %s' % path]}\n", "        return {'problems': []}\n", 'runner'),
    ('g3a used flag lost on an unclear result', RUN3A, "    used = bool(attempt) or bool(started) or result['remote_completion_unknown']\n", "    used = bool(attempt) or bool(started)\n", 'runner'),
    ('g3a exit 0 on any launched', RUN3A, "    elif done.get('launched') is True and kind in ('exit_record_obtained', 'stable_identity_no_exit_record_yet'):\n", "    elif done.get('launched') is True:\n", 'runner'),
    ('g1 exit 0 without load_config', RUN1, " and load.get('returncode') == 0\n", "\n", 'runner'),
    ('driver argv gets a ruling', RC, "a1['batch_id'], a1['token'], a1['output_root'], a1['expected_tree_state_sha256'], entry['scene_manifest']['sha256']]", "a1['batch_id'], a1['token'], a1['output_root'], a1['expected_tree_state_sha256'], entry['scene_manifest']['sha256'], '--ruling', '/x']", 'runner'),
    ('observation over 120 s', RC, "OBSERVE_SECONDS, OBSERVE_STEP_SECONDS = 120, 5", "OBSERVE_SECONDS, OBSERVE_STEP_SECONDS = 50400, 5", 'runner'),
    ('retrieval cap raised', RC, "RETRIEVAL_CAPS = {'expected_set': 64 << 20,", "RETRIEVAL_CAPS = {'expected_set': 128 << 20,", 'runner'),
)


def run_tests(copy, group, out):
    env = dict(os.environ, CL97_DIR_UNDER_TEST=str(copy), PYTHONDONTWRITEBYTECODE='1')
    if group == 'runner':
        argv = [sys.executable, '-B', '-I', str(REAL / 'tests' / 'test_run_cl97.py'), str(out)]
    else:
        argv = [sys.executable, '-B', '-I', str(REAL / 'tests' / 'test_remote_cl97.py'), str(out), group]
    try:
        cp = subprocess.run(argv, env=env, capture_output=True, timeout=500)
        code = cp.returncode
    except subprocess.TimeoutExpired:
        return 'timeout', None
    try:
        doc = json.loads(Path(out).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return code, None
    return code, doc


def main():
    results, work = [], Path(tempfile.mkdtemp(dir='/tmp'))
    control = work / 'control'
    control.mkdir()
    for f in FILES:
        shutil.copy2(REAL / f, control / f)
    controls = {}
    for group in ('gap', 'g1', 'g3a_check', 'start', 'g3b', 'runner'):
        code, doc = run_tests(control, group, work / 'o.json')
        controls[group] = {'exit': code, 'total': doc and doc['total'], 'failed': doc and doc['failed'], 'failures': doc and doc['failures'][:5]}
    only = sys.argv[2:]
    for label, name, old, new, group in M:
        if group == 'skip' or (only and group not in only):
            continue
        copy = work / 'm'
        if copy.exists():
            shutil.rmtree(copy)
        copy.mkdir()
        for f in FILES:
            shutil.copy2(REAL / f, copy / f)
        src = (copy / name).read_text(encoding='utf-8')
        if src.count(old) != 1:
            results.append({'mutation': label, 'file': name, 'group': group, 'caught': False, 'problem': 'pattern occurs %d times' % src.count(old)})
            continue
        (copy / name).write_text(src.replace(old, new), encoding='utf-8')
        code, doc = run_tests(copy, group, work / 'o.json')
        caught = code not in (0,) and (doc is None or doc['failed'] > 0 or code == 'timeout')
        results.append({'mutation': label, 'file': name, 'group': group, 'caught': bool(caught), 'exit': code, 'failed_checks': doc and doc['failed'], 'first_failures': doc and [c['check'] for c in doc['failures'][:3]]})
        print(ascii(label), 'caught' if caught else 'NOT CAUGHT', code, flush=True)
    missed = [r for r in results if not r['caught']]
    Path(sys.argv[1]).write_text(json.dumps({'controls': controls, 'total': len(results), 'caught': len(results) - len(missed), 'not_caught': missed, 'results': results}, indent=1, ensure_ascii=False), encoding='utf-8')
    print('controls', {k: (v['exit'], v['failed']) for k, v in controls.items()})
    print('%d mutations, %d caught, %d not caught' % (len(results), len(results) - len(missed), len(missed)))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
