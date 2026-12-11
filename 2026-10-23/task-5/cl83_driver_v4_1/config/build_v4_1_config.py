"""CL v0.83: derive the v4.1 C-2 config, the resume-exception ruling record and the payload manifest draft -- all
DRAFT_NOT_FROZEN, nothing deployed.

Inputs (each SHA-checked): the C-2 draft config (cl81_c2_resume, 3dd2951a), the dev-v1 failure receipt (local server
copy 49df3b1b; it also carries the close_held step), HANDOFF (9c20b9ec), the prompt (de68bee7) and the approval note
(6e37ea53), the v4.1 driver and the v4 code set.  Changes to the C-2 draft, nothing else:
  schema            cl75-serial-config-v4 -> cl75-serial-config-v4.1
  revision          text of this derivation
  code_dir          task_CL75_h5_serial_v4 -> task_CL83_h5_serial_v4_1 (new dir; the v4 dir is left as deployed)
  code_sha256       serial_driver.py -> v4.1; + unitraj/datasets/common_utils.py (checked under unitraj_root)
  execution_list    (new key) [2, 3, 4, 5, 1]
  resume.stopped_pending_ruling[dev-v1]  receipt -> failure_receipt; + close_held_receipt, ruling_record,
                    ruling_sources (bindings), + close_held_receipt_note
  c2                v4.1 wording of order_source / live items, derived_from the C-2 draft
  sources           + the C-2 draft, the prompt, the approval note
sequence, resume.start / prior_committed / accepted, acceptance, external_inflight_bytes, inputs_deploy and every
other key keep their value.  Writes ('xb'): ruling/RESUME_EXCEPTION_RULING_dev-v1.json,
config/SERIAL_CONFIG_C2_v4_1_DRAFT.json, config/CONFIG_DIFF_v4_1.json, PAYLOAD_MANIFEST_v4_1_DRAFT.json."""
import copy
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
D41 = HERE.parent
T5 = D41.parent
sys.path.insert(0, str(T5 / 'cl81_c2_resume'))
from build_c2_config import key_diff  # noqa: E402  (same diff shape as CL81 CONFIG_DIFF_C2.json)

P = '/mnt/disk1/thsxw/unitraj_av2_v1'
NEW_CODE = P + '/code/task_CL83_h5_serial_v4_1'
C2 = (T5 / r'cl81_c2_resume\SERIAL_CONFIG_C2_DRAFT.json', '3dd2951a84c232734089dbebca2e3cf3191df9198894a6a68e730009ed536a02')
RECEIPT = (T5 / r'cl75_driver_v4\stage_c\evidence\receipt_reads\dev-v1_BATCH_RECEIPT.json',
           '49df3b1b7524ad418624112f489a2c769bd02fa62bb2ff74f6f355339ff48eb6')
HANDOFF = (T5 / r'cl75_driver_v4\HANDOFF.json', '9c20b9ec9fb86a2ade7a9c61d95caa670ce56f8813379220066d82d240d59322')
PROMPT = (D41 / 'PROMPT_CL_v0_83_driver_v4_1_local.md', 'de68bee7da311f307cc97d652b82852cc0f00fb2e342ef4664e3640a9411c152')
NOTE = (D41 / 'APPROVAL_NOTE_CL_v0_83.md', '6e37ea53d586446378b633a08251c3e27aa600d288e5cb510aad7ee1baea87f8')
V4_MANIFEST = (T5 / r'cl75_driver_v4\stage_b\evidence\PAYLOAD_MANIFEST.json',
               '2afe0f9f1a9a1cceaf9e9bf6567891aa98169cdd7a3835ecfe0089c28ba3df2f')
COMMON_UTILS = ('unitraj/datasets/common_utils.py', 'f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a')
EXECUTION_LIST = ['train-s02-batch-0002', 'train-s02-batch-0003', 'train-s02-batch-0004', 'train-s02-batch-0005',
                  'train-s02-batch-0001']
RULING_NAME = 'RESUME_EXCEPTION_RULING_dev-v1.json'
# text each user source must contain (checked by the driver on the deployed copy, besides the full SHA)
MUST_CONTAIN = {
    NOTE[0].name: [PROMPT[1], '批准 CL v0.83：驱动 v4.1 本地实现与测试。',
                   '先检查是否属于列明的 dev 例外，再走普通前序批分支。'],
    PROMPT[0].name: ['v4.1 **新增一条续跑例外**', '不泛化为「任意 CLOSED_RESIDUAL 都可续跑」', '9e73a61c', 'c9257f7b',
                     '49df3b1b']}


def sha(b): return hashlib.sha256(b).hexdigest()


def bound(pair):
    raw = pair[0].read_bytes()
    if sha(raw) != pair[1]:
        raise SystemExit('SHA mismatch: %s' % pair[0])
    return raw


def make_ruling_record(entry, execution_list, sources):
    """The machine-readable ruling record the v4.1 driver checks (schema cl83-resume-exception-ruling-v1).
    entry: the stopped_pending_ruling entry (with failure_receipt / close_held_receipt bindings);
    sources: [(file name, sha256, must_contain list)] of the user texts it rests on."""
    return {
        'schema': 'cl83-resume-exception-ruling-v1', 'ruling_id': 'CL83-C2-RESUME-EXCEPTION-dev-v1',
        'effect': 'RESUME_PAST_STOPPED_BATCH_ONLY_NOT_ACCEPTANCE', 'acceptance_status': 'NOT_ACCEPTED',
        'batch_id': entry['batch_id'], 'token': entry['token'], 'task_id': entry['task_id'],
        'output_root': entry['output_root'], 'ledger_state': entry['ledger_state'],
        'expected_tree_state_sha256': entry['expected_tree_state_sha256'],
        'committed_residual_bytes': entry['committed_residual_bytes'],
        'failure_receipt_sha256': entry['failure_receipt']['sha256'],
        'close_held_receipt_sha256': entry['close_held_receipt']['sha256'],
        'execution_list': list(execution_list),
        'user_sources': [{'name': n, 'sha256': s, 'must_contain': list(m)} for n, s, m in sources],
        'qualification': ('new resume exception: the independent train batches after the not-accepted prior dev batch '
                          'dev-v1 (CLOSED_RESIDUAL) may be built, so that the dev residual awaiting a ruling is kept '
                          'isolated and does not block them; CLOSED_RESIDUAL is not another kind of ACCEPTED; dev-v1 '
                          'acceptance status unchanged; only this dev-v1, never any CLOSED_RESIDUAL'),
        'still_billed': {'dev_v1_residual_bytes': entry['committed_residual_bytes'],
                         'old_held_token': '973eb53b534e4845af2ae608751484f2'},
        'not_touched': ['dev-v1 acceptance status', 'A5', 'training freeze gate'],
        'user_ruling': {'2026-10-29 11:14 (UTC+08:00)': 'option 1 (driver v4.1), to be acknowledged as a new resume '
                                                        'exception -- as recorded in the prompt; no verbatim file found locally',
                        '2026-10-29 11:27 (UTC+08:00)': 'approval note (verbatim user text), user_sources[0]'},
        'prepared_by': 'CL v0.83 executor: binding of the user texts in user_sources to the dev-v1 identity; '
                       'adoption as the ruling record is pending (STAGE_A_REPORT_v4_1.md)',
        'status': 'DRAFT_NOT_FROZEN'}


def derive():
    base = json.loads(bound(C2))
    rx = json.loads(bound(RECEIPT))
    h = json.loads(bound(HANDOFF))
    bound(PROMPT)
    bound(NOTE)
    v4m = json.loads(bound(V4_MANIFEST))
    driver_sha = sha((D41 / 'serial_driver.py').read_bytes())
    old = base['resume']['stopped_pending_ruling'][0]
    close = next(s for s in rx['steps'] if s['step'] == 'close_held')['result']
    # every value of the dev-v1 entry against the receipt and HANDOFF (no value taken from one place only)
    if not (old['batch_id'] == rx['batch_id'] == h['stop']['batch_id'] == 'dev-v1'
            and old['token'] == rx['token'] == close['token'] == h['stop']['ledger_row']['token']
            and old['receipt']['sha256'] == RECEIPT[1] == h['stop']['receipt_sha256']
            and old['expected_tree_state_sha256'] == close['residual']['tree_state_sha256']
            == h['stop']['close_held']['residual']['tree_state_sha256']
            and old['committed_residual_bytes'] == close['committed_residual_bytes'] == rx['ledger_actual_written_bytes']
            and old['outcome'] == rx['status_label'] and old['ledger_state'] == rx['ledger_state'] == 'CLOSED_RESIDUAL'
            and old['output_root'] == h['stop']['ledger_row']['output_root'] and old['task_id'] == h['stop']['ledger_row']['task_id']):
        raise SystemExit('dev-v1 entry / receipt / HANDOFF disagree')
    if base['code_sha256'] != v4m['code_files']:
        raise SystemExit('C-2 draft code_sha256 is not the v4 payload')

    entry = {k: v for k, v in old.items() if k != 'receipt'}
    entry['failure_receipt'] = dict(old['receipt'])
    entry['close_held_receipt'] = dict(old['receipt'])
    entry['close_held_receipt_note'] = ("v4 writes the close_held result as the 'close_held' step of the batch receipt "
                                        "(ledger_settle); no separate close_held file exists, as for acceptance[].close_receipt")
    sources = [(NOTE[0].name, NOTE[1], MUST_CONTAIN[NOTE[0].name]), (PROMPT[0].name, PROMPT[1], MUST_CONTAIN[PROMPT[0].name])]
    for name, _, need in sources:
        text = (D41 / name).read_text(encoding='utf-8')
        if any(n not in text for n in need):
            raise SystemExit('must_contain not found in ' + name)
    record = make_ruling_record(entry, EXECUTION_LIST, sources)
    record_raw = json.dumps(record, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
    entry['ruling_record'] = {'path': NEW_CODE + '/ruling/' + RULING_NAME, 'sha256': sha(record_raw)}
    entry['ruling_sources'] = [{'path': NEW_CODE + '/ruling/' + n, 'sha256': s} for n, s, _ in sources]

    cfg = copy.deepcopy(base)
    cfg['schema'] = 'cl75-serial-config-v4.1'
    cfg['revision'] = ('CL v0.83 driver v4.1 C-2 config derived from SERIAL_CONFIG_C2_DRAFT.json %s (itself from '
                       'serial_config_v4.json 0fb017ff...); new resume exception for dev-v1 only, see '
                       'STAGE_A_REPORT_v4_1.md' % C2[1])
    cfg['code_dir'] = NEW_CODE
    cfg['code_sha256'] = dict(base['code_sha256'], **{'serial_driver.py': driver_sha, COMMON_UTILS[0]: COMMON_UTILS[1]})
    cfg['execution_list'] = list(EXECUTION_LIST)
    cfg['resume']['stopped_pending_ruling'] = [entry]
    cfg['c2'] = dict(base['c2'], **{
        'order_source': 'serial_driver v4.1: config execution_list (= ORDER from resume.start to its end, no dev / '
                        'stopped batch; checked in load_config), argv start = execution_list[0], through in execution_list',
        'derived_from': {'path': 'SERIAL_CONFIG_C2_DRAFT.json', 'sha256': C2[1]},
        'live_items_left_to_server_preflight': base['c2']['live_items_left_to_server_preflight'][:-1] + [
            'code dir %s: 11 code files + ruling/ (3 files), SHA and mode' % NEW_CODE,
            'unitraj_root %s SHA (local upstream LF copy %s; remote never read)' % COMMON_UTILS,
            'dev-v1 residual tree_state measured read-only = bound c9257f7b...; no ACCEPTANCE_<dev token>.json',
            'known to exist since CL v0.76.2 stage B: P/code/task_CL76_supplement_v1/ and control-dir supplement/']})
    cfg['sources'] = dict(base['sources'], **{'SERIAL_CONFIG_C2_DRAFT.json (v4.1 base)': C2[1],
                                              'PROMPT_CL_v0_83_driver_v4_1_local.md': PROMPT[1],
                                              'APPROVAL_NOTE_CL_v0_83.md': NOTE[1]})
    return base, cfg, record_raw, driver_sha, v4m


def main():
    base, cfg, record_raw, driver_sha, v4m = derive()
    raw = json.dumps(cfg, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
    rows = key_diff(base, cfg)
    top_same = sorted(k for k in base if k in cfg and base[k] == cfg[k])
    diff = {'schema': 'cl83-config-diff-v1', 'status': 'DRAFT_NOT_FROZEN', 'old_sha256': C2[1], 'new_sha256': sha(raw),
            'changes': rows, 'top_level_unchanged': top_same, 'top_level_unchanged_count': len(top_same),
            'sequence_unchanged': base['sequence'] == cfg['sequence'],
            'resume_start_unchanged': base['resume']['start'] == cfg['resume']['start']}
    names = [n for n in cfg['code_sha256'] if n != COMMON_UTILS[0]]
    manifest = {
        'schema': 'cl83-payload-manifest-draft-v1', 'status': 'DRAFT_NOT_FROZEN (not deployed; stage B approved separately)',
        'code_dir': NEW_CODE, 'control_dir': cfg['control_dir'],
        'code_files': {n: cfg['code_sha256'][n] for n in sorted(names)},
        'code_files_source': {n: ('cl83_driver_v4_1/serial_driver.py' if n == 'serial_driver.py'
                                  else 'unchanged v4 file, SHA as PAYLOAD_MANIFEST %s' % V4_MANIFEST[1][:8]) for n in sorted(names)},
        'ruling_files': {'ruling/' + RULING_NAME: sha(record_raw), 'ruling/' + NOTE[0].name: NOTE[1],
                         'ruling/' + PROMPT[0].name: PROMPT[1]},
        'ruling_files_source': {'ruling/' + RULING_NAME: 'cl83_driver_v4_1/ruling/' + RULING_NAME,
                                'ruling/' + NOTE[0].name: 'cl83_driver_v4_1/' + NOTE[0].name,
                                'ruling/' + PROMPT[0].name: 'cl83_driver_v4_1/' + PROMPT[0].name},
        'server_resident_bound_not_deployed': {
            cfg['unitraj_root'] + '/' + COMMON_UTILS[0]: {
                'sha256_bound': COMMON_UTILS[1], 'basis': 'local upstream copy normalised to LF; the remote file was '
                'never read -- C-2 preflight item; on mismatch v4.1 check_code refuses to start'}},
        'inputs_read_from_v4_code_dir': v4m['inputs'],
        'config': {'name': 'serial_config_c2_v4_1.json', 'sha256': sha(raw)},
        'not_deployed_here': 'serial_driver v4 dir task_CL75_h5_serial_v4 stays as deployed (its 11 files + inputs/)'}
    out = [(D41 / 'ruling' / RULING_NAME, record_raw), (HERE / 'SERIAL_CONFIG_C2_v4_1_DRAFT.json', raw),
           (HERE / 'CONFIG_DIFF_v4_1.json', json.dumps(diff, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')),
           (D41 / 'PAYLOAD_MANIFEST_v4_1_DRAFT.json', json.dumps(manifest, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8'))]
    for path, data in out:
        with open(path, 'xb') as handle:
            handle.write(data)
    print(json.dumps({'driver_sha256': driver_sha, **{p.name: sha(d) for p, d in out},
                      'changed_keys': [r['key'] for r in rows], 'top_level_unchanged_count': len(top_same)}, indent=1))


if __name__ == '__main__':
    main()
