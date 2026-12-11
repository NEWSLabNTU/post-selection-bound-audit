"""CL v0.96: do the fixture tests bite?  Each mutation weakens one defence in a temporary copy; the fixture tests must then fail.
  remote mode (WSL, inside the private tmpfs): tests/wsl_private_tmpfs.sh python3 -B -I tests/mutation_check.py remote <out-json>
  runner mode (Windows):                       python -B tests/mutation_check.py runner <out-json>
The real scripts are not changed; copies live in a temporary directory (the tmpfs, or tests/_mut removed at the end)."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
REMOTE = HERE / 'remote_g2_preflight.py'
RUNNER = HERE / 'run_g2_preflight.py'
TEST_REMOTE = HERE / 'tests' / 'test_remote_g2.py'
TEST_RUNNER = HERE / 'tests' / 'test_run_g2.py'

# (label, file, old, new): old must occur exactly once
REMOTE_MUTATIONS = (
    # read boundary inherited from CL90
    ('allow-list refusal disabled', 'r', "        raise Refused('not on the read list: %s' % path)", '        pass'),
    ('never-read names not checked', 'r', "    if name in NEVER_READ or name == H5['name']:", '    if False:'),
    ('a symlink component is not refused', 'r', "            raise Refused('unauthorized symlink component: %s' % cur)", '            pass'),
    ('non-regular files not refused', 'r', "        raise Refused('not a regular file: %s' % path)\n    return path", '        pass\n    return path'),
    ('every OS error called absent', 'r', "    if isinstance(exc, FileNotFoundError):\n        return ABSENT", "    if isinstance(exc, OSError):\n        return ABSENT"),
    ('payload identity check disabled', 'r', "    if cand != {'batch_id': BATCH['batch_id'], 'close_receipt': RECEIPT, 'expected_tree_state_sha256': EXPECTED_TREE,\n                'output_root': OUT, 'token': TOKEN}:\n        out.append('batch fields differ from the candidate acceptance[1]')\n", ''),
    # 0.h5 (approval note item 3)
    ('h5 size difference does not stop the read', 'r', "    if before.st_size != limit:\n", "    if False:\n"),
    ('h5 read without a byte limit', 'r', "            while out['bytes_read'] < length:\n                block = fh.read(min(H5_BLOCK, length - out['bytes_read']))", "            while True:\n                block = fh.read(H5_BLOCK)"),
    ('h5 change not checked after the read', 'r', "    if any(v[k] != views[0][k] for v in views for k in keys) or out['bytes_read'] != limit:", "    if False:"),
    ('h5 size only checked by bytes read', 'r', "    keys = ('dev', 'ino', 'size', 'mtime_ns')", "    keys = ('dev',)"),
    ('h5 mtime not compared', 'r', "    keys = ('dev', 'ino', 'size', 'mtime_ns')", "    keys = ('dev', 'ino', 'size')"),
    ('h5 inode not compared', 'r', "    keys = ('dev', 'ino', 'size', 'mtime_ns')", "    keys = ('dev', 'size', 'mtime_ns')"),
    ('h5 no final lstat', 'r', "    views = [stat_identity(s) for s in (before, opened, after, final)]", "    views = [stat_identity(s) for s in (before, opened, after)]"),
    ('h5 read failure publishes what it has', 'r', "        out.update(err(exc), sha_state=FAILED, incomplete_reason='read_failed')\n        return out\n    except Refused", "        out.update(err(exc), sha_state=FAILED, incomplete_reason='read_failed', sha256=h.hexdigest())\n        return out\n    except Refused"),
    ('h5 bytes counted from the block size', 'r', "                out['bytes_read'] += len(block)\n                h.update(block)", "                out['bytes_read'] += H5_BLOCK\n                h.update(block)"),
    ('h5 read even when the tree differs', 'r', "    if tree.get('equal_to_expected') is not True:\n", "    if False:\n"),
    ('h5 read even when checker_plan differs', 'r', "    if ctx.get('checker_ok') is not True:\n", "    if False:\n"),
    ('no tree after the long read', 'r', "    item('tree_after', 'tree_state', lambda: tree_state(OUT))", "    pass"),
    # tree (approval note items 3 and 4)
    ('tree sorted', 'r', '    encoded = canonical_json(rows).encode("utf-8")', '    encoded = canonical_json(sorted(rows)).encode("utf-8")'),
    ('tree without the directory itself', 'r', '    encoded = canonical_json(rows).encode("utf-8")', '    encoded = canonical_json(rows[1:]).encode("utf-8")'),
    ('tree without allocated bytes', 'r', 'rows.append((relative, kind, int(st.st_size), alloc, int(st.st_mtime_ns)))', 'rows.append((relative, kind, int(st.st_size), 0, int(st.st_mtime_ns)))'),
    ('tree without mtime', 'r', 'rows.append((relative, kind, int(st.st_size), alloc, int(st.st_mtime_ns)))', 'rows.append((relative, kind, int(st.st_size), alloc, 0))'),
    ('tree names only, no path', 'r', 'relative = "." if path == root else path.relative_to(root).as_posix()', 'relative = "." if path == root else path.name'),
    ('tree separators changed', 'r', 'return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))', 'return json.dumps(value, ensure_ascii=False, sort_keys=True)'),
    ('tree hashes the truncated set at the limit', 'r', "            if len(rows) >= limit:\n", "            if False:\n"),
    ('tree follows a symlink', 'r', "                raise Refused('symlink in residual tree: %s' % path)", "                pass"),
    ('tree ignores an unlistable directory', 'r', "    if unlisted:\n", "    if False:\n"),
    # process scan (approval note item 4)
    ('other accounts are read too', 'r', "        if uids[1] != own_uid:\n            if uids[0] == own_uid:\n                out['real_uid_own_but_privileged'].append(rec)\n            else:\n                out['other_accounts_out_of_scope_count'] += 1\n            continue\n", "        if uids[1] != own_uid:\n            out['other_accounts_out_of_scope_count'] += 1\n"),
    ('out of scope not recorded', 'r', "                out['other_accounts_out_of_scope_count'] += 1\n", "                pass\n"),
    ('a vanished pid is skipped silently', 'r', "            out['exited_during_scan'].append({'pid': pid, 'when': 'stat/status'})\n", "            pass\n"),
    ('vanished not a coverage gap', 'r', "            'exited_during_scan': len(out['exited_during_scan']), 'cgroup_unreadable'", "            'exited_during_scan': 0, 'cgroup_unreadable'"),
    ('unreadable same account passes', 'r', "        if unreadable:\n            out['unreadable_same_account'].append(rec)\n            continue\n", ""),
    ('driver rule ignores cwd', 'r', "    if isinstance(items.get('cwd'), str) and under(items['cwd'], root_text):\n        reasons.append('cwd')\n", ""),
    ('driver rule ignores fds', 'r', "            if target.startswith('/') and under(target, root_text):\n", "            if False:\n"),
    ('driver rule keeps (deleted)', 'r', "            target = target[:-10] if target.endswith(' (deleted)') else target\n            if target.startswith('/') and under", "            if target.startswith('/') and under"),
    ('driver rule ignores the command line', 'r', "    if isinstance(text, bytes) and root_text in text.replace(b'\\0', b' ').decode('utf-8', 'replace'):\n        reasons.append('cmdline')\n", ""),
    ('proc_link limit removed', 'r', "    if type(pid) is not int or not PROC_LINK_RE.match(name):\n        raise Refused('not a listed /proc link: %r %r' % (pid, name))\n", ""),
    ('(sd-pam) exempt on any binary', 'r', "        'parent_exe_is_system_systemd': pexe in USER_MANAGER_EXES,\n", ""),
    ('h5 scope not a stop', 'r', "'status_unreadable', 'h5_scope_processes') if out[k]]", "'status_unreadable') if out[k]]"),
    # ledger and isolation (approval note item 1)
    ('ledger rows filtered away', 'r', "'active_held_rows': active[:RESERVATION_ROWS]", "'active_held_rows': []"),
    ('ledger answer taken as complete when not ok', 'r', "'complete': not hit and resp.get('ok') is True and isinstance(res, list) and len(active) <= RESERVATION_ROWS", "'complete': True"),
    ('ledger not gated on the bound config', 'r', "    if cfg is None:\n        emit(S, {'skipped': True, 'state': NOT_CHECKED, 'reason': 'the server config was not read as the bound config'})\n        return 'skipped'\n", "    cfg = cfg or {'endpoint': PAYLOAD['endpoint']}\n"),
    ('isolation unwritten taken for reserved', 'r', "            total += row.get('active_held_reserved_sum', 0)", "            total += row.get('active_held_unwritten_sum', 0)"),
    ('isolation partial total published', 'r', "'fresh_active_held_reserved_total': total if done else None", "'fresh_active_held_reserved_total': total"),
    ('isolation complete in spite of problems', 'r', "    done = walk['complete'] and scan['ok'] and not refs and not problems and opened == len(walk['found'])", "    done = True"),
    ('isolation opened without immutable', 'r', "'file:' + db + '?mode=ro&immutable=1', uri=True", "'file:' + db + '?mode=ro', uri=True"),
    ('isolation opened in spite of a dirty scan', 'r', "        if not scan['ok'] or held & {db + s for s in ISO_SIDES}:", "        if False:"),
    ('isolation scenarios not excluded', 'r', "ISO_SKIP_DIRS = ('scenarios',)", "ISO_SKIP_DIRS = ()"),
    ('isolation depth off by one', 'r', "ISO_MAX_DEPTH = 6 ", "ISO_MAX_DEPTH = 7 "),
    ('isolation one suffix only', 'r', "ISO_SUFFIXES = ('.sqlite3', '.sqlite')", "ISO_SUFFIXES = ('.sqlite3',)"),
    ('isolation symlink under a ledger name ignored', 'r', "                            refused.append({'path': full, 'reason': 'symlink under a ledger name'})", "                            pass"),
    ('isolation unlistable dir ignored', 'r', "            errors.append({'path': base, 'error': repr(exc)})", "            pass"),
    # acceptance dirs (approval note item 4)
    ('acceptance record not looked at', 'r', "            ('acceptance_record', accroot + '/ACCEPTANCE_%s.json' % TOKEN, 'file', 'the record this batch acceptance would write'))", "            ('acceptance_record', accroot + '/ACCEPTANCE_other.json', 'file', 'x'))"),
    ('token dir not looked at', 'r', "            ('token_dir', accroot + '/' + TOKEN, 'dir', 'the directory this batch acceptance would create'),", "            ('token_dir', accroot + '/other', 'dir', 'x'),"),
    ('acceptance dir follows links', 'r', "    s = check_components(path)\n    kind = 'dir' if", "    s = os.stat(path)\n    kind = 'dir' if"),
    # judgement in the runner
    ('judge: a missing gate input counts as a pass', 'j', "    out['passed'] = False if any(v is False for v in values) else None if any(v is None for v in values) else True", "    out['passed'] = False if any(v is False for v in values) else True"),
    ('judge: external only the configured value', 'j', "    external = max(configured, fresh) if is_count(configured) and is_count(fresh) else None", "    external = configured"),
    ('judge: external not added to the in-flight', 'j', "            r = SB.evaluate({'unwritten': inflight + external, 'artifacts': artifacts, 'reservations': reservations},", "            r = SB.evaluate({'unwritten': inflight, 'artifacts': artifacts, 'reservations': reservations},"),
    ('judge: only autobot_h5 stage gates', 'j', "        gates['stage_next'] = all(s['next_pass'] for s in per_stage.values())", "        gates['stage_next'] = per_stage['autobot_h5']['next_pass']"),
    ('judge: only autobot_h5 in stage completion', 'j', "        gates['stage_completion'] = all(s['completion_pass'] for s in per_stage.values())", "        gates['stage_completion'] = per_stage['autobot_h5']['completion_pass']"),
    ('judge: summaries not checked against the rows', 'j', "        if not all(c['equal'] for c in consistency.values()):\n            stages_ok = False\n", "        if False:\n            stages_ok = False\n"),
    ('judge: reserve not compared with FLOOR', 'j', "    floor_ok = bool(status) and status.get('reserve_free_bytes') == SB.FLOOR", "    floor_ok = bool(status)"),
    ('judge: process gaps ignored', 'j', "        c('process_reference_driver_rule', True if cov.get('complete_in_scope') is True and scan.get('complete') is True else None, gaps=cov.get('gaps'),", "        c('process_reference_driver_rule', True, gaps=cov.get('gaps'),"),
    ('judge: acceptance root stands in for the token dir', 'j', "    c('acceptance_token_dir_absent', absent('token_dir'), state=acc_state('token_dir'))", "    c('acceptance_token_dir_absent', absent('acceptance_root') is False or True, state=acc_state('token_dir'))"),
    ('judge: read_failed token dir called absent', 'j', "        return True if st == 'confirmed_absent' else False if st == 'present' else None", "        return False if st == 'present' else True"),
    ('judge: unknown overall called all true', 'j', "    overall = 'STOP' if false else 'UNKNOWN_PRESENT' if unknown else 'ALL_CRITERIA_TRUE'", "    overall = 'STOP' if false else 'ALL_CRITERIA_TRUE'"),
    ('judge: ledger row amount not compared', 'j', "ok and row.get('actual_written_bytes') == want_actual", "ok"),
    ('judge: second tree not judged', 'j', "    for label in ('tree_before', 'tree_after'):", "    for label in ('tree_before',):"),
    ('judge: h5 target not compared', 'j', "h5['sha256'] == payload['checker_plan']['target_sha256'] and cmp_row.get('equal') is True", "True"),
)
RUNNER_MUTATIONS = (
    ('approval line not compared', "    if len(argv) < 2 or argv[1] != APPROVAL_LINE:", "    if len(argv) < 2:"),
    ('timeout optional', "and argv[4] == '--ssh-timeout-s' and argv[5].isdigit() and int(argv[5]) > 0:", "and argv[4] == '--ssh-timeout-s' and argv[5].isdigit():"),
    ('stdin SHA not compared', "    if stdin_sha != want:\n", "    if False:\n"),
    ('attempt dir not checked', "    if existing:\n", "    if False:\n"),
    ('structural difference not checked', "    if paths != ['$.acceptance[1]']:\n", "    if False:\n"),
    ('candidate SHA not checked', "    if sha(cand_raw) != cand_sha:\n", "    if False:\n"),
    ('base SHA not checked', "    if sha(base_raw) != base_sha:\n", "    if False:\n"),
    ('repeated batch_id not checked', "    if len(set(ids)) != len(ids):\n", "    if False:\n"),
    ('candidate fields not compared with the prompt', "    for name, (got, want) in field_rows.items():\n        if got != want:\n", "    for name, (got, want) in field_rows.items():\n        if False:\n"),
    ('extra key in acceptance[1] allowed', "    if set(a1) != {'batch_id', 'close_receipt', 'expected_tree_state_sha256', 'output_root', 'token'}:\n", "    if False:\n"),
    ('candidate SHA not in the payload', "'candidate': {'label': '候选值，未部署', 'sha256': cand_sha,", "'candidate': {'label': '候选值，未部署', 'sha256': CANDIDATE_SHA,"),
    ('batch token hand-copied, not from the candidate', "'batch': {'batch_id': a1['batch_id'], 'token': a1['token'],", "'batch': {'batch_id': a1['batch_id'], 'token': PROMPT_VALUES['token'],"),
    ('label removed', "'candidate': {'label': '候选值，未部署',", "'candidate': {'label': 'deployed',"),
    ('script identity not scanned', "    if hard:\n", "    if False:\n"),
    ('payload fields not compared', "    problems = [k for k, (a, b) in pairs.items() if a != b]\n    hard =", "    problems = []\n    hard ="),
    ('open mode not checked', "    bad_opens = [o for o in opens if o['modes'] != ['rb']]", "    bad_opens = []"),
    ('forbidden tokens not scanned', "    for tok in FORBIDDEN_TOKENS:\n", "    for tok in ():\n"),
    ('exactly-once not checked', "    bad_counts = {t: c for t, c in counts.items() if c != 1}", "    bad_counts = {}"),
    ('sql count not checked', "                + [('sql', selects)] * (len(selects) != 3))", "                )"),
    ('VPN not required', "    if not vpn_ok:\n", "    if False:\n"),
    ('exit 6 removed', "    if verdict['overall'] != 'ALL_CRITERIA_TRUE':\n", "    if False:\n"),
    ('retry after a timeout', "    except subprocess.TimeoutExpired as exc:\n        rc, out, err, note = None, exc.stdout or b'', exc.stderr or b'', 'local timeout'", "    except subprocess.TimeoutExpired as exc:\n        cp = (ssh or subprocess.run)(SSH + [remote_cmd], input=stdin_data, capture_output=True, timeout=ssh_timeout)\n        rc, out, err, note = None, exc.stdout or b'', exc.stderr or b'', 'local timeout'"),
)


def run_remote_mutation(label, which, old, new, tmp):
    src = (REMOTE if which == 'r' else RUNNER).read_text(encoding='utf-8')
    if src.count(old) != 1:
        return {'mutation': label, 'caught': False, 'error': 'pattern occurs %d times' % src.count(old)}
    work = Path(tmp) / ('m%d' % os.getpid())
    target = work / ('mut_remote.py' if which == 'r' else 'mut_runner.py')
    work.mkdir(exist_ok=True)
    target.write_text(src.replace(old, new), encoding='utf-8')
    env = dict(os.environ)
    env['CL96_REMOTE_UNDER_TEST' if which == 'r' else 'CL96_RUNNER_UNDER_TEST'] = str(target)
    cp = subprocess.run([sys.executable, '-B', '-I', str(TEST_REMOTE)], capture_output=True, env=env, timeout=600)
    return {'mutation': label, 'caught': cp.returncode != 0, 'rc': cp.returncode, 'tail': cp.stdout.decode('utf-8', 'replace')[-300:] if cp.returncode == 0 else None}


def run_runner_mutation(label, old, new, tmp):
    src = RUNNER.read_text(encoding='utf-8')
    if src.count(old) != 1:
        return {'mutation': label, 'caught': False, 'error': 'pattern occurs %d times' % src.count(old)}
    target = HERE / '_mut_run_g2.py'  # next to the real one: its bound paths must resolve, so only the mutation can fail the tests
    target.write_text(src.replace(old, new), encoding='utf-8')
    env = dict(os.environ, CL96_RUNNER_UNDER_TEST=str(target))
    try:
        cp = subprocess.run([sys.executable, '-B', str(TEST_RUNNER)], capture_output=True, env=env, timeout=600)
    finally:
        target.unlink()
    return {'mutation': label, 'caught': cp.returncode != 0, 'rc': cp.returncode}


def main(argv):
    mode, out = argv[1], argv[2]
    rows = []
    if mode == 'remote':
        tmp = tempfile.mkdtemp(dir=os.environ.get('TMPDIR', '/tmp'))
        base = run_remote_mutation('control: an unchanged copy', 'r', "TOOL_VERSION = 'cl-v0.96-g2'", "TOOL_VERSION = 'cl-v0.96-g2'", tmp)
        base2 = run_remote_mutation('control: an unchanged runner copy', 'j', "TOOL_VERSION = 'cl-v0.96-g2'", "TOOL_VERSION = 'cl-v0.96-g2'", tmp)
        controls = [base, base2]
        for label, which, old, new in REMOTE_MUTATIONS:
            rows.append(run_remote_mutation(label, which, old, new, tmp))
            sys.stderr.write('%s %s\n' % ('caught' if rows[-1]['caught'] else 'MISSED', label))
            sys.stderr.flush()
        shutil.rmtree(tmp, ignore_errors=True)
    else:
        tmp = HERE / 'tests' / '_mut'
        tmp.mkdir(exist_ok=True)
        controls = [run_runner_mutation('control: an unchanged copy', "TOOL_VERSION = 'cl-v0.96-g2'", "TOOL_VERSION = 'cl-v0.96-g2'", tmp)]
        for label, old, new in RUNNER_MUTATIONS:
            rows.append(run_runner_mutation(label, old, new, tmp))
            sys.stderr.write('%s %s\n' % ('caught' if rows[-1]['caught'] else 'MISSED', label))
            sys.stderr.flush()
        shutil.rmtree(str(tmp), ignore_errors=True)
    missed = [r for r in rows if not r['caught']]
    bad_controls = [r for r in controls if r['caught']]  # an unchanged copy must pass, or a "caught" below means nothing
    res = {'mode': mode, 'total': len(rows), 'caught': len(rows) - len(missed), 'missed': missed, 'controls': controls, 'controls_failed': bad_controls, 'rows': rows}
    Path(out).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps({k: res[k] for k in ('mode', 'total', 'caught', 'missed', 'controls_failed')}, ensure_ascii=True, indent=0))
    return 0 if not missed and not bad_controls else 1


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
