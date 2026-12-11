"""CL v0.98 D0 revision, local: write D0_EXECUTE_BINDING_v2.json and the derived SHAs from the retrieved preflight evidence.  No network; the evidence and the void v1 binding are only read."""
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import d0r2_common as D  # noqa: E402

C = D.C


def sha_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    stdout, judgement = D.EVIDENCE / 'stdout.jsonl', D.EVIDENCE / 'D0_PREFLIGHT_JUDGEMENT.json'
    for path, want in ((stdout, D.STDOUT_SHA), (judgement, D.JUDGEMENT_SHA), (D.EVIDENCE / 'D0_EXECUTE_BINDING.json', D.VOID_BINDING_SHA), (D.CL98 / 'd0' / 'D0_PREFLIGHT_REPORT_CL_v0_98.md', D.REPORT_SHA)):
        if sha_file(path) != want:
            raise SystemExit('%s differs from its bound SHA' % path)
    rows, bad = C.jsonl_rows(stdout.read_bytes())
    if bad:
        raise SystemExit('unparsable rows in the evidence')
    basis = {'preflight_stdout_sha256': D.STDOUT_SHA, 'preflight_judgement_sha256': D.JUDGEMENT_SHA, 'preflight_report_sha256': D.REPORT_SHA, 'void_v1_binding_sha256': D.VOID_BINDING_SHA, 'read_at_server_clock': C.one(rows, 'identity_time', 'identity').get('python_localtime')}
    binding = D.make_binding(rows, json.loads(judgement.read_bytes().decode('utf-8')), basis)
    raw = (json.dumps(binding, sort_keys=True, ensure_ascii=False, indent=1) + '\n').encode('utf-8')
    (HERE / 'D0_EXECUTE_BINDING_v2.json').write_bytes(raw)
    script_sha = C.sha(D.Joined('remote_d0r2_execute.py').read_bytes())
    runner = HERE / 'run_d0r2_execute.py'
    new, n = re.subn(r"^EXPECTED_SCRIPT_SHA = '[^']*'", "EXPECTED_SCRIPT_SHA = '%s'" % script_sha, runner.read_bytes().decode('utf-8'), flags=re.M)
    assert n == 1
    runner.write_bytes(new.encode('utf-8'))
    import run_d0r2_execute as R
    R.EXPECTED_SCRIPT_SHA = script_sha
    gate = R.make_gate(HERE / 'D0_EXECUTE_BINDING_v2.json', C.sha(raw))
    problems, _step2, data, stdin_sha, payload = C.prepare(gate, C.T5)
    print(json.dumps({'problems': problems, 'binding_sha256': C.sha(raw), 'remote_script_sha256': script_sha, 'stdin_sha256': stdin_sha, 'stdin_bytes': len(data or b''), 'runner_sha256': sha_file(runner), 'old_identity_sha256': C.sha(binding['old_config_json'].encode('utf-8')),
                      'identity_equals_unconfirmed_snapshot_value': next((r for r in rows if r.get('section') == 'snapshot'), {}).get('config_json') == binding['old_config_json'], 'new_config_sha256': binding['new_config_sha256'], 'patched_ledger_sha256': payload['patched_ledger']['sha256'], 'new_daemon_argv': payload['new_daemon_argv'], 'stale_identities': payload['stale_identities'], 'original_unknowns': binding['original_unknowns']}, ensure_ascii=False, indent=1))
    return 1 if problems else 0


if __name__ == '__main__':
    raise SystemExit(main())
