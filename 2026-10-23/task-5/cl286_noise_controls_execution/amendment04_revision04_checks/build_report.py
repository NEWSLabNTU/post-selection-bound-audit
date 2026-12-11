# -*- coding: utf-8 -*-
from pathlib import Path
from datetime import datetime, timezone, timedelta
import hashlib, json, re

C = Path(__file__).resolve().parent
T = C.parent
W = T.parent
F = T / 'amendment04_work/revision04_fixture'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))

def cell(value):
    return str(value).replace('|', '\\|').replace('\r', '').replace('\n', '<br>')

before, after = (read(C / ('INPUT_HASHES_' + name + '.json')) for name in ('BEFORE', 'AFTER'))
scope = read(C / 'SCOPE_PROOF.json')
results_path = F / 'results.json'
results = read(results_path)
procedure = T / 'RELEASE_PROCEDURE_AMENDMENT_04.md'
test = T / 'amendment04/tests/revision04_install.py'
runtime = test.with_name('revision03_runtime_root.py')
assert results['passed'] is False and len(results['assertions']) == 251
assert all(a['passed'] and a['actual'] == a['expected'] for a in results['assertions'])
assert len(results['exceptions']) == 1 and 'WinError 1314' in results['exceptions'][0]
assert results['procedure_sha256'] == sha(procedure) == scope['procedure_sha256']
assert results['test_sha256'] == sha(test)
assert results['runtime_test_sha256'] == sha(runtime)
assert scope['all_seven_sha_unchanged'] and scope['real_pending_empty']
assert scope['prefix47_byte_identical'] and scope['suffix_byte_identical']
assert not list((T / 'access_log_pending').iterdir())
for path, digest in after.items():
    assert sha(W / path) == digest
log_before = read(C / 'FORMAL_LOG_BEFORE.json')['Hash'].lower()
log_after = read(C / 'FORMAL_LOG_AFTER.json')['Hash'].lower()
assert log_before == log_after
brief = W / 'cl413_rulings_1635_freeze_heldout/PROMPT_CL286_AMENDMENT_04_REVISION_04.md'
assert sha(brief) == '9fac0222960aaf19049abe3d85e0680cde82f66f4bc629a121884b1143377f81'
protected, other = [], []
for name in before:
    if '/amendment04/' in name and not name.endswith('revision03_runtime_root.py'):
        assert before[name] == after[name]
        protected.append('| `{}` | `{}` | `{}` | UNCHANGED |'.format(name.split('/', 1)[1], before[name], after[name]))
    else:
        other.append('| `{}` | `{}` | `{}` |'.format(name, before[name], after[name]))
assert len(protected) == 7
attempt_paths = [F / 'previous_attempts/attempt_01/results.json', F / 'previous_attempts/attempt_02/results.json', results_path]
reasons = ['Windows fsync 只读描述符 EBADF；已修正', '隔离路径长度限制；已缩短测试路径', 'WinError 1314；按派发停止，未重试']
attempt_rows = []
for number, (path, reason) in enumerate(zip(attempt_paths, reasons), 1):
    data = read(path)
    passed = sum(a['passed'] for a in data['assertions'])
    attempt_rows.append('| {} | {} | {} / {} | {} | `{}`；SHA `{}` |'.format(
        number, len(data['assertions']), passed, len(data['assertions']) - passed, reason, path, sha(path)))
artifacts = [C / name for name in ('INPUT_HASHES_BEFORE.json','INPUT_HASHES_AFTER.json','AMENDMENT04_BEFORE.json',
    'SCOPE_PROOF.json','FORMAL_LOG_BEFORE.json','FORMAL_LOG_AFTER.json','RELEASE_PROCEDURE_BEFORE.md',
    'RUNTIME_SECTION.md','RELEASE_PROCEDURE.diff','program_common.py','install_body.py','restore_body.py')]
artifacts += [test, runtime, results_path] + attempt_paths[:2]
blocked = dict(status='stopped_as_dispatched', reason='WinError 1314 creating required dangling file symlink',
               required_action='stop and report rather than skip the case', test_passed=False,
               assertions_completed=251, assertions_passed=251, procedure_sha256=sha(procedure),
               test_results_sha256=sha(results_path), unexecuted_required_cases=[
                   'dangling link rejection','supplied-root link rejection','supplied-ancestor link rejection'],
               runtime_recovery_main_executed=False, real_pending_empty=True,
               formal_log_sha256_before=log_before, formal_log_sha256_after=log_after)
(C / 'STOP_RECORD.json').write_bytes((json.dumps(blocked, indent=2)+'\n').encode())
artifacts.append(C / 'STOP_RECORD.json')
values = dict(
    TIME=datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds'),
    PROTECTED='\n'.join(protected), OTHER_INPUTS='\n'.join(other), SCOPE_PATH=str(C / 'SCOPE_PROOF.json'),
    PROCEDURE_PATH=str(procedure), PROCEDURE_SHA=sha(procedure),
    DIFF_PATH=str(C / 'RELEASE_PROCEDURE.diff'), DIFF_SHA=sha(C / 'RELEASE_PROCEDURE.diff'),
    SECTION=(C / 'RUNTIME_SECTION.md').read_text(encoding='utf-8').rstrip(),
    DIFF=(C / 'RELEASE_PROCEDURE.diff').read_text(encoding='utf-8').rstrip(),
    TEST_PATH=str(test), TEST_SHA=sha(test), RUNTIME_SHA=sha(runtime), ATTEMPTS='\n'.join(attempt_rows),
    RESULT_PATH=str(results_path), RESULT_SHA=sha(results_path),
    ASSERTIONS='\n'.join('| {} | {} | {} | PASS |'.format(i,cell(a['case']),cell(a['assertion'])) for i,a in enumerate(results['assertions'],1)),
    EXCEPTION=results['exceptions'][0].rstrip(), LOG_BEFORE=log_before, LOG_AFTER=log_after,
    ARTIFACTS='\n'.join('| `{}` | `{}` |'.format(path, sha(path)) for path in artifacts))
template = (C / 'REPORT_TEMPLATE.md').read_text(encoding='utf-8')
assert set(re.findall(r'%%([A-Z_]+)%%', template)) == set(values)
report = re.sub(r'%%([A-Z_]+)%%',lambda match:values[match.group(1)],template)
assert not re.search(r'%%[A-Z_]+%%',report) and '\ufffd' not in report
path = T / 'REPORT_CL286_AMENDMENT_04_REVISION_04.md'
path.write_bytes(report.encode('utf-8'))
record = dict(report=str(path),sha256=sha(path),status='stopped_as_dispatched',results_sha256=sha(results_path))
(C / 'REPORT_SHA256.json').write_bytes((json.dumps(record,indent=2)+'\n').encode())
print(json.dumps(record))
