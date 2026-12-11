"""CL v0.88.1 section 3.1: the candidate dev-v1 resume-exception record for C-2R, derived from the old record
790968ed (read only).  Writes record/RESUME_EXCEPTION_RULING_dev-v1_c2r.json (exclusive) and
evidence/record_check.json (the full structured diff old -> new, the must_contain location check, serialisation).
Serialisation as the old record: json.dumps(indent=1, sort_keys=True, ensure_ascii=False), no final newline (checked:
the old record re-serialises byte for byte).
must_contain rule (prompt 3.1, approval note): every string is taken verbatim from the section "用户原文（逐字）" of
APPROVAL_NOTE_CL_v0_88_1.md and is checked here to lie inside that section, on one line; a string found only in the
reviewer's annex fails.  must_contain proves only that the text is present in the source file; it is not a check that
the driver understood the authorization.
Run: python -B build_record.py [--check]   (--check: rebuild in memory and compare with the written file, write nothing)"""
import copy
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
T5 = TOOLS.parent
OLD = T5 / 'cl83_driver_v4_1' / 'ruling' / 'RESUME_EXCEPTION_RULING_dev-v1.json'
OLD_SHA = '790968edfb041654115b2aabc2b6454abe0a433ecac21092aa5b7db2ced12d87'
NOTE = TOOLS / 'APPROVAL_NOTE_CL_v0_88_1.md'
NOTE_SHA = '96b4d6fafd1a60431232f62065cb1900c60b499b7df046be25dc0a26d1b5d38a'
RULING_1519 = ('RULING_2026-10-30_1519_dev_exception_rebind.md', 'e32b7f16e3bf5bd79170e9076ae9820b694db72f5b83b7fc4400ba5022697ee3')
RULING_1451 = ('RULING_2026-10-30_1451_recovery_scope.md', 'af50be48017feba2e86bcf38c3d9f75a2ef2114a3d5c865d19f334df5e540666')
OLD_CONFIG_SHA = 'b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f'
OLD_RUN = 'run-1793324090858532204'
OUT = HERE / 'RESUME_EXCEPTION_RULING_dev-v1_c2r.json'
EVID = TOOLS / 'evidence' / 'record_check.json'
SECTION = ('## 用户原文（逐字）', '## 审查方附注')

EXECUTION_LIST = ['train-s02-batch-0003', 'train-s02-batch-0004', 'train-s02-batch-0005', 'train-s02-batch-0001']
MUST_CONTAIN = [
    '批准 CL v0.88.1：C-2R 本地继续执行。',                                    # the approval line
    'RULING_2026-10-30_1519_dev_exception_rebind.md，SHA256 e32b7f16e3bf5bd79170e9076ae9820b694db72f5b83b7fc4400ba5022697ee3',
    '本次 C-2R 的完整逻辑执行列表为：train-s02-batch-0003 → train-s02-batch-0004 → train-s02-batch-0005 → train-s02-batch-0001。',
    '第 0003 批使用 task_id cl88-train-s02-batch-0003-autobot-full-r2，产物根为 /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full-r2。',
    'dev-v1 仍为 NOT_ACCEPTED，隔离保留、残留继续计费。',
    '批准为本次执行列表生成新的例外裁定记录，并改绑配置中的 ruling_record 和 ruling_sources；其余例外身份、残留绑定及核对条件不变。',
    '旧记录 790968ed… 对旧配置和旧运行的历史效力不撤销。',
    '前序依据为 RULING_2026-10-30_1451_recovery_scope.md，SHA256 af50be48017feba2e86bcf38c3d9f75a2ef2114a3d5c865d19f334df5e540666。',
]
REQUIRED = {'approval line': 0, 'full execution list': 2, 'dev-v1 NOT_ACCEPTED': 4, 'reference to af50be48': 7}
MUST_NOT_CHANGE = ('schema', 'effect', 'acceptance_status', 'batch_id', 'token', 'task_id', 'output_root', 'ledger_state',
                   'expected_tree_state_sha256', 'committed_residual_bytes', 'failure_receipt_sha256',
                   'close_held_receipt_sha256', 'qualification', 'not_touched', 'still_billed')
CANDIDATE = ('按本附言授权制备的候选记录 (candidate record prepared under the authorization of APPROVAL_NOTE_CL_v0_88_1.md '
             '%s...; deployment, preflight and launch are not approved by it)' % NOTE_SHA[:8])


def sha(b):
    return hashlib.sha256(b).hexdigest()


def dump(obj):
    return json.dumps(obj, indent=1, sort_keys=True, ensure_ascii=False).encode('utf-8')


def user_section(text):
    a, b = text.index(SECTION[0]), text.index(SECTION[1])
    return text[a + len(SECTION[0]):b], text[b:]


def locate(text, strings):
    """Per string: inside the user section (on one line)?  also in the annex?  (local tool check; the driver matches
    the whole file and cannot tell the sections apart)."""
    user, annex = user_section(text)
    lines = user.split('\n')
    return [{'text': s, 'in_user_section': s in user, 'on_one_line': any(s in l for l in lines),
             'also_in_annex': s in annex, 'in_whole_file': s in text} for s in strings]


def diff(a, b, where='$'):
    out = []
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            p = '%s.%s' % (where, k)
            if k not in a:
                out.append({'op': 'added', 'path': p, 'new': b[k]})
            elif k not in b:
                out.append({'op': 'removed', 'path': p, 'old': a[k]})
            else:
                out += diff(a[k], b[k], p)
    elif isinstance(a, list) and isinstance(b, list) and len(b) > len(a) and b[:len(a)] == a:
        out += [{'op': 'appended', 'path': '%s[%d]' % (where, i), 'new': b[i]} for i in range(len(a), len(b))]
    elif a != b or type(a) is not type(b):
        out.append({'op': 'changed', 'path': where, 'old': a, 'new': b})
    return out


def build():
    old_raw, note_raw = OLD.read_bytes(), NOTE.read_bytes()
    if sha(old_raw) != OLD_SHA or sha(note_raw) != NOTE_SHA:
        raise SystemExit('old record / approval note SHA mismatch')
    old = json.loads(old_raw)
    if dump(old) != old_raw:
        raise SystemExit('old record does not re-serialise byte for byte; stop')
    text = note_raw.decode('utf-8')
    loc = locate(text, MUST_CONTAIN)
    bad = [x['text'] for x in loc if not (x['in_user_section'] and x['on_one_line'])]
    if bad:
        raise SystemExit('must_contain outside the user section (stop, do not fill from elsewhere): %s' % bad)
    missing_required = [k for k, i in REQUIRED.items() if not loc[i]['in_user_section']]
    if missing_required:
        raise SystemExit('user section lacks %s: stop' % missing_required)
    rec = copy.deepcopy(old)
    rec['execution_list'] = list(EXECUTION_LIST)
    rec['ruling_id'] = 'CL88-1-C2R-RESUME-EXCEPTION-dev-v1'
    rec['user_sources'].append({'name': NOTE.name, 'sha256': NOTE_SHA, 'must_contain': list(MUST_CONTAIN)})
    rec['user_ruling']['2026-10-30 15:19 (UTC+08:00)'] = (
        'ruling record %s %s: option B adopted (new dev-v1 exception record for the C-2R execution list; the old '
        'record not revoked; third user source = the v0.88.1 approval note; three-file deployment)' % RULING_1519)
    rec['user_ruling']['2026-10-30 15:27 (UTC+08:00)'] = (
        'approval note %s %s (verbatim user text in its section 用户原文（逐字）), user_sources[2]' % (NOTE.name, NOTE_SHA))
    rec['prepared_by'] = (
        'CL v0.88.1 executor, from the old record %s... under the ruling record %s (the user adopted option B at '
        '15:19) and the approval note %s (15:27); must_contain proves only that each text is present in its source '
        'file, not that the driver understood the authorization' % (OLD_SHA[:8], RULING_1519[0], NOTE.name))
    rec['status'] = CANDIDATE
    rec['supersedes'] = {
        'record': {'name': OLD.name, 'sha256': OLD_SHA},
        'scope': ('replaces the record referenced by the C-2R config only (runtime/task_CL75_h5_serial/'
                  'serial_config_c2r_v4_1.json, execution list 0003 -> 0004 -> 0005 -> 0001); nothing else'),
        'not_revoked': ('%s... stays the authorization record of the old config %s... and of the old run %s; its '
                        'historical effect is not revoked' % (OLD_SHA[:8], OLD_CONFIG_SHA[:8], OLD_RUN)),
        'old_config': {'name': 'SERIAL_CONFIG_C2_v4_1_DRAFT.json', 'sha256': OLD_CONFIG_SHA},
        'old_run_tag': OLD_RUN,
        'prior_basis': {'name': RULING_1451[0], 'sha256': RULING_1451[1],
                        'role': 'recovery direction and order (R1b) only; not the authorization of this rebind or of the wider deployment write domain'},
        'rebind_authorized_by': [{'name': RULING_1519[0], 'sha256': RULING_1519[1]}, {'name': NOTE.name, 'sha256': NOTE_SHA}],
    }
    return old, rec, loc


def main(argv):
    old, rec, loc = build()
    data = dump(rec)
    if '--check' in argv:
        same = OUT.read_bytes() == data
        print(json.dumps({'rebuilt_equals_file': same, 'sha256': sha(data)}))
        return 0 if same else 1
    with open(OUT, 'xb') as handle:
        handle.write(data)
    d = diff(old, rec)
    keys = sorted(set(old) | set(rec))
    per_key = {k: ('added' if k not in old else 'removed' if k not in rec else 'unchanged' if old[k] == rec[k] else 'changed')
               for k in keys}
    out = {'old': {'path': str(OLD.relative_to(T5)), 'sha256': OLD_SHA},
           'new': {'path': str(OUT.relative_to(T5)), 'sha256': sha(data), 'bytes': len(data),
                   'serialisation_as_old': True, 'final_newline': data.endswith(b'\n')},
           'per_top_key': per_key, 'structured_diff': d,
           'must_not_change_unchanged': {k: old[k] == rec[k] for k in MUST_NOT_CHANGE},
           'old_user_sources_byte_identical': dump(old['user_sources']) == dump(rec['user_sources'][:2]),
           'must_contain_location': loc,
           'required_kinds': {k: MUST_CONTAIN[i] for k, i in REQUIRED.items()},
           'note': 'must_contain proves only that the text is present; it is not a check of authorization semantics'}
    EVID.write_bytes(json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False).encode('utf-8'))
    print(json.dumps({'out': str(OUT), 'sha256': sha(data), 'bytes': len(data), 'per_top_key': per_key}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
