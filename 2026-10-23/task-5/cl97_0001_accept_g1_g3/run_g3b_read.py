"""CL v0.97 G3b runner: one read-only SSH over the directory and identities G3a bound (approval note G3a/G3b item 4).  Not to be called with --confirmed before G3b has its own approval.
argv: run_g3b_read.py "<approval line>" [--confirmed "<the words of the approval>"]
The first read is  批准 CL v0.97：G3b 只读取回 ; a further read, only if separately approved, is  批准 CL v0.97：G3b 只读取回 第 NN 次  (NN from 02, in order), with the same stdin: each read has its own evidence
dir evidence/g3b/read_NN/.  Nothing presets that a read will find the run finished, and nothing here starts, ends or cleans anything.
Exit: 0 all three pass conditions hold (driver rc 0, report PASS, the actual ACCEPTANCE content fits every binding); 6 running; 7 unknown (record missing, identity contradiction); 8 exit recorded, not all three hold;
1 the SSH result is not clear; 2 argv; 3 local check; 4 this read already has an attempt; 5 stopped at the local listing.  Exit 0 is still not an acceptance registration: G4 is separate."""
import base64
import json
import re
import sys

import runner_common_cl97 as C

APPROVAL_LINE = '批准 CL v0.97：G3b 只读取回'
EXPECTED_STDIN_SHA = '061a80d27019176f90037c931ad4fe2d2b6ec0552fd23e3e1ca1f6a819636b52'
SSH_TIMEOUT_S = 7200  # a limit on the wait, not a forecast; proposed in G3b_EXECUTION_REQUEST_DRAFT.md
ALLOWED = ()
COUNTS = {'subprocess.Popen(': 1, 'socket.socket(': 1, 'sqlite3.connect(': 1, '.sendall(': 1, 'os.readlink(': 1, 'os.statvfs(': 1}
READ_RE = re.compile(r'^' + re.escape(APPROVAL_LINE) + r'(?: 第 (0[2-9]|[1-9][0-9]) 次)?$')
APPROVED_CONTRACT_SHA_KEY = 'approved_contract_sha256'


def extend_payload(payload, cand, cand_raw, script_sha):
    payload.update(gate='g3b', remote_script_sha256=script_sha, launcher={'dir_name': C.LAUNCHER_DIR_NAME, 'wrapper_sha256': C.sha(C.WRAPPER_SCRIPT.read_bytes())}, retrieval_caps=dict(C.RETRIEVAL_CAPS),
                   approved_contract_sha256=cand[APPROVED_CONTRACT_SHA_KEY], rule_version=cand['rule_version'])


def prerequisite(ev):
    path = ev / 'g3a' / 'attempt_01' / 'PAYLOAD.json'  # written before the SSH: a G3a whose result stayed unclear still counts as attempted
    return {'g3a_attempt': str(path), 'problems': [] if path.is_file() else ['G3a has no attempt record: nothing to read back']}


def assemble(rows, adir):
    """The retrieved files, whole or not at all: parts are joined, the SHA must equal the remote one, a file with a problem has no bytes here."""
    meta = {r['item']: r for r in rows if r.get('section') == 'retrieved'}
    parts = {}
    for r in rows:
        if r.get('section') == 'retrieved_part':
            parts.setdefault(r['item'], {})[r['part']] = r['b64']
    files, status = {}, {}
    out = adir / 'files'
    for label, m in meta.items():
        st = {k: m.get(k) for k in ('path', 'state', 'size', 'mode', 'cap_bytes', 'complete', 'cap_hit', 'sha256', 'retrieved_bytes', 'incomplete_reason', 'error')}
        if m.get('complete') is True:
            want = m.get('parts', 0)
            got = parts.get(label, {})
            data = b''.join(base64.b64decode(got[i]) for i in range(want)) if set(got) == set(range(want)) else None
            if data is None or C.sha(data) != m.get('sha256') or len(data) != m.get('retrieved_bytes'):
                st.update(complete=False, local_problem='parts missing or SHA differs')
            else:
                files[label] = data
                out.mkdir(exist_ok=True)
                (out / label.replace('/', '__')).write_bytes(data)
        status[label] = st
    return files, status


def field_rows(record, report, files, payload, close):
    """Plan v3 section 4.3, field by field.  Each row: 相符 / 不符 / 未取得; nothing is concluded here beyond that."""
    rows = []

    def row(name, got, want, known=True):
        rows.append({'field': name, 'result': '未取得' if not known else '相符' if got == want else '不符', 'actual': got, 'expected': want})

    batch = payload['batch']
    rec_ok = isinstance(record, dict)
    rep_ok = isinstance(report, dict)
    r = record if rec_ok else {}
    layers = (report.get('layers') or {}) if rep_ok else {}
    before = (layers.get('a_files') or {}).get('identity_before') or {}
    after = (report.get('identity_after') or {}) if rep_ok else {}
    c_rules = layers.get('c_rules') or {}
    jr = (c_rules.get('judgement') or {}).get('report') or {}
    diff = jr.get('difference_report') or {}
    row('schema', r.get('schema'), 'cl75-acceptance-v1', rec_ok)
    row('result', r.get('result'), 'PASS', rec_ok)
    row('token', r.get('token'), batch['token'], rec_ok)
    row('batch_id', r.get('batch_id'), batch['batch_id'], rec_ok)
    row('output_root', r.get('output_root'), batch['output_root'], rec_ok)
    row('task_id', r.get('task_id'), batch['task_id'], rec_ok)
    row('close_held', r.get('close_held'), close, rec_ok)
    row('artifact_id', r.get('artifact_id'), close.get('artifact_id'), rec_ok)
    row('tree_state_sha256', r.get('tree_state_sha256'), batch['expected_tree_state_sha256'], rec_ok)
    row('tree_state_sha256 = report identity_after', r.get('tree_state_sha256'), (after.get('tree_state') or {}).get('tree_state_sha256'), rec_ok and rep_ok)
    for key in ('h5_sha256', 'provenance_sha256'):
        row(key + ' = report identity_before', r.get(key), before.get(key), rec_ok and rep_ok)
        row(key + ' = report identity_after', r.get(key), after.get(key), rec_ok and rep_ok)
    row('h5_sha256 = checker_plan binding', r.get('h5_sha256'), payload['checker_plan']['target_sha256'], rec_ok)
    es, ver, rep = files.get('expected_set.json'), files.get('verification.json'), files.get('ACCEPT_RESIDUAL_REPORT.json')
    row('expected_set_sha256 = retrieved', r.get('expected_set_sha256'), C.sha(es) if es is not None else None, rec_ok and es is not None)
    row('verification_report_sha256 = retrieved', r.get('verification_report_sha256'), C.sha(ver) if ver is not None else None, rec_ok and ver is not None)
    row('verification_version', r.get('verification_version'), 'v2.2', rec_ok)
    row('report_sha256 = retrieved', r.get('report_sha256'), C.sha(rep) if rep is not None else None, rec_ok and rep is not None)
    row('report result', report.get('result') if rep_ok else None, 'PASS', rep_ok)
    row('report problems', report.get('problems') if rep_ok else None, [], rep_ok)
    counts = r.get('counts') if isinstance(r.get('counts'), dict) else {}
    want_counts = {'S': diff.get('S_count'), 'A': diff.get('A_count'), **(diff.get('counts') or {}), 'membership_mismatch': 0, 'numeric_out_of_rule': 0, 'numeric_released_by_ruling': 0}
    row('counts = report judgement', counts, want_counts, rec_ok and rep_ok and bool(diff))
    row('counts.membership_mismatch', counts.get('membership_mismatch'), 0, rec_ok)
    row('counts.numeric_out_of_rule', counts.get('numeric_out_of_rule'), 0, rec_ok)
    row('counts.numeric_released_by_ruling', counts.get('numeric_released_by_ruling'), 0, rec_ok)
    row('ruling_id', r.get('ruling_id'), None, rec_ok)
    row('rule_version', r.get('rule_version'), payload['rule_version'], rec_ok)
    row('approved_contract_sha256', r.get('approved_contract_sha256'), payload['approved_contract_sha256'], rec_ok)
    row('driver_version', r.get('driver_version'), C.DRIVER_VERSION, rec_ok)
    row('config_sha256', r.get('config_sha256'), payload['deployed_config']['sha256'], rec_ok)
    ledger = r.get('ledger_row_at_acceptance') if isinstance(r.get('ledger_row_at_acceptance'), dict) else {}
    row('ledger_row_at_acceptance', {k: ledger.get(k) for k in ('token', 'state', 'actual_written_bytes', 'task_id', 'output_root')},
        {'token': batch['token'], 'state': 'CLOSED_RESIDUAL', 'actual_written_bytes': payload['ledger_actual_bytes'], 'task_id': batch['task_id'], 'output_root': batch['output_root']}, rec_ok)
    return rows


def g3a_identity_check(ev, facts):
    """What G3a brought back against what this read found on the server.  G3a having brought nothing back is said as that, not as a contradiction."""
    path = ev / 'g3a' / 'attempt_01' / 'stdout.jsonl'
    try:
        rows, _ = C.jsonl_rows(path.read_bytes())
    except OSError:
        return {'g3a_receipt': 'not_available', 'contradiction': False}
    receipt = C.one(rows, 'start_receipt')
    if not receipt or not receipt.get('driver'):
        return {'g3a_receipt': 'not_obtained_in_g3a', 'contradiction': False}
    wrong = []
    for who, key in (('wrapper', 'wrapper_identity'), ('driver', 'driver_identity')):
        a, b = receipt.get(who) or {}, facts.get(key) or {}
        if (a.get('pid'), a.get('start_ticks')) != (b.get('pid'), b.get('start_ticks')):
            wrong.append(who)
    if receipt.get('boot_id_at_start') != facts.get('boot_id_at_start'):
        wrong.append('boot_id')
    return {'g3a_receipt': 'compared', 'differs': wrong, 'contradiction': bool(wrong)}


def write_scope(rows, payload, ev):
    """Plan v3 section 4.5: new names against the listing G3a read before the start.  Registered; bytes are only added up, never a criterion."""
    path = ev / 'g3a' / 'attempt_01' / 'stdout.jsonl'
    try:
        before, _ = C.jsonl_rows(path.read_bytes())
    except OSError:
        return {'compared': False, 'reason': 'no G3a stdout'}
    token = payload['batch']['token']
    out = {'compared': True}
    for section, allowed in (('acceptance_listing', {token, 'ACCEPTANCE_%s.json' % token}), ('control_listing', set())):
        a, b = C.one(before, section, 'names').get('names'), C.one(rows, section, 'names').get('names')
        if a is None or b is None:
            out[section] = {'compared': False}
            continue
        added, removed = sorted(set(b) - set(a)), sorted(set(a) - set(b))
        out[section] = {'compared': True, 'added': added, 'removed': removed, 'outside_expected': [n for n in added if n not in allowed]}
    tree = C.one(rows, 'token_dir', 'tree_listing')
    out['token_dir_file_bytes_total'] = tree.get('file_bytes_total')
    out['token_dir_complete'] = tree.get('complete')
    return out


def judge(rows, payload, result, ev, adir):
    files, file_status = assemble(rows, adir)
    state_row = C.one(rows, 'state')
    state, reason, facts = state_row.get('state'), state_row.get('reason'), state_row.get('facts') or {}
    records = C.one(rows, 'launcher_records')
    identity = g3a_identity_check(ev, facts) if state_row else {'g3a_receipt': 'no state row', 'contradiction': False}
    wrapper_file = file_status.get('launcher/wait_wrapper.py') or {}
    wrapper_differs = wrapper_file.get('complete') is True and wrapper_file.get('sha256') != payload['launcher']['wrapper_sha256']
    if identity.get('contradiction'):
        state, reason = 'UNKNOWN', 'identity_differs_from_g3a_receipt'
    elif wrapper_differs:
        state, reason = 'UNKNOWN', 'wrapper_file_differs_from_bound_sha'
    verdict = {'gate': 'g3b', 'state': state, 'reason': reason, 'facts': facts, 'g3a_identity': identity, 'file_status': file_status, 'exit_record': records.get('exit_record'),
               'ledger_status_row': C.one(rows, 'ledger_status', 'status').get('token_rows'), 'product_tree': {k: C.one(rows, 'product_tree', 'tree_state').get(k) for k in ('state', 'tree_state_sha256', 'complete')},
               'token_dir_listing': C.one(rows, 'token_dir', 'tree_listing'), 'remote_completion_unknown': result['remote_completion_unknown'], 'scope': 'a reading of this one observation; not an acceptance, G4 is separate'}
    close, receipt_sha = C.history_close((C.T5 / C.CL90_STDOUT_REL).read_bytes())
    if receipt_sha != payload['batch']['close_receipt']['sha256']:  # the local evidence is not the bound receipt: close_held cannot fit
        close = {'local_receipt_evidence_differs': receipt_sha}
    verdict['write_scope'] = write_scope(rows, payload, ev)
    named = [r for r in rows if r.get('section') == 'code_files' and r.get('item') == 'named_sha']
    verdict['code_files_equal_bound'] = bool(named) and all(r.get('equal_to_bound') is True for r in named) if named else None
    exit_rec = records.get('exit_record') if isinstance(records.get('exit_record'), dict) else {}
    record, report = None, None
    if state == 'EXIT_RECORDED':
        try:
            record = json.loads(files['ACCEPTANCE'].decode('utf-8')) if 'ACCEPTANCE' in files else None
            report = json.loads(files['ACCEPT_RESIDUAL_REPORT.json'].decode('utf-8')) if 'ACCEPT_RESIDUAL_REPORT.json' in files else None
        except ValueError as exc:
            verdict['parse_error'] = repr(exc)
        fields = field_rows(record, report, files, payload, close)
        verdict['section_4_3_fields'] = fields
        rc0 = exit_rec.get('outcome') == 'driver_exited' and exit_rec.get('returncode') == 0
        rep_pass = isinstance(report, dict) and report.get('result') == 'PASS' and report.get('problems') == []
        rec_fits = bool(fields) and all(f['result'] == '相符' for f in fields)
        verdict['three_conditions'] = {'driver_rc_0': rc0, 'report_pass': rep_pass, 'acceptance_content_fits_bindings': rec_fits}
        verdict['tree_matches_expected'] = C.one(rows, 'product_tree', 'tree_state').get('tree_state_sha256') == payload['batch']['expected_tree_state_sha256']
    if result['exit_code'] != 0 or result['remote_completion_unknown']:
        code = 1
    elif state == 'RUNNING':
        code = 6
    elif state == 'EXIT_RECORDED':
        code = 0 if all(verdict['three_conditions'].values()) and verdict['tree_matches_expected'] else 8
    else:
        code = 7
    verdict['summary'] = {'exit': code, 'state': state, 'reason': reason, 'three_conditions': verdict.get('three_conditions'), 'exit_outcome': exit_rec.get('outcome'), 'returncode': exit_rec.get('returncode'), 'term_signal': exit_rec.get('term_signal')}
    return verdict, code


GATE = C.Gate('g3b', APPROVAL_LINE, C.HERE / 'remote_g3b_read.py', SSH_TIMEOUT_S, EXPECTED_STDIN_SHA, ALLOWED, COUNTS, extend_payload, judge, prerequisite)


def read_group(argv, ev):
    """(gate for this approval line, evidence group) or (None, why).  A further read names its number, and the reads before it must exist."""
    m = READ_RE.match(argv[1]) if len(argv) > 1 else None
    if not m:
        return None, 'argv[1] must be %r, or that line + " 第 NN 次" from 02' % APPROVAL_LINE
    n = int(m.group(1) or 1)
    for k in range(1, n):
        if not (ev / 'g3b' / ('read_%02d' % k) / 'attempt_01').is_dir():
            return None, 'read %02d has no attempt: reads go in order' % k
    gate = C.Gate(GATE.name, argv[1], GATE.remote_script, GATE.ssh_timeout_s, GATE.expected_stdin_sha, GATE.allowed_tokens, GATE.counts, GATE.extend_payload, GATE.judge, GATE.prerequisite)
    return gate, 'read_%02d' % n


def main(argv, ev_root=None, **kw):
    ev = C.Path(ev_root) if ev_root else C.HERE / 'evidence'
    gate, group = read_group(argv, ev)
    if gate is None:
        print('refused: %s' % group)
        return 2
    return C.run_gate(gate, argv, ev_root=ev_root, attempt_group=group, **kw)


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
