"""Pure-local parsing/equality/summary fixture. No entry, SSH, or case call."""
import hashlib
import json
import locale
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
EXECUTION = ROOT / 'execution_01'

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def main():
    original_approval = json.loads((EXECUTION / 'USER_VALIDATION_APPROVAL.json').read_text(encoding='utf-8'))
    original_transport = json.loads((EXECUTION / 'TRANSPORT.json').read_text(encoding='utf-8'))
    # These calls exactly model the unchanged entry's Path.read_text() default encoding.
    default_approval = json.loads((HERE / 'APPROVAL_ASCII.json').read_text())
    default_transport = json.loads((HERE / 'TRANSPORT_ASCII.json').read_text())
    fixture = json.loads((HERE / 'FIXTURE_ASCII.json').read_text())
    from prepared_wrapper import prior_failure_summary
    prior = prior_failure_summary(EXECUTION)
    expected_fixture = {
        'approval_text': '批准。是否需要打开VPN？',
        'continue_text': '繼續執行吧，不要再犯低級錯誤',
        'path_fixture': r'D:\Codex\中文路径\approval.json'}
    result = {
        'schema': 'launch-prep-local-check-v1',
        'default_encoding': locale.getpreferredencoding(False),
        'approval_objects_equal': original_approval == default_approval,
        'transport_objects_equal': original_transport == default_transport,
        'fixture_object_equal': fixture == expected_fixture,
        'approval_ascii_only': all(b < 128 for b in (HERE / 'APPROVAL_ASCII.json').read_bytes()),
        'transport_ascii_only': all(b < 128 for b in (HERE / 'TRANSPORT_ASCII.json').read_bytes()),
        'fixture_ascii_only': all(b < 128 for b in (HERE / 'FIXTURE_ASCII.json').read_bytes()),
        'candidate_files_sha256': sha(ROOT / 'FILES.json'),
        'candidate_manifest_expected': '8ec735beb2c9786cd7b3d769547b162ac5cbd41f8aa394336e3019efea1e496e',
        'prior_failure_preserved': prior,
        'validation_entry_called': False,
        'ssh_called': False,
        'case_called': False,
    }
    result['all_checks_pass'] = all((result['approval_objects_equal'], result['transport_objects_equal'],
        result['fixture_object_equal'], result['approval_ascii_only'], result['transport_ascii_only'],
        result['fixture_ascii_only'], result['candidate_files_sha256'] == result['candidate_manifest_expected'],
        prior['entry_exit']['exit_code'] == 1, prior['state'] == 'NOT_REACHED'))
    print(json.dumps(result, ensure_ascii=True, separators=(',', ':')))
    return 0 if result['all_checks_pass'] else 1

raise SystemExit(main())
