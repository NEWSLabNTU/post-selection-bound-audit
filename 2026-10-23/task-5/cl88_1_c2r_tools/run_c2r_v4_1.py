"""CL v0.88.1 C-2R local runner for driver v4.1 (derived from CL v0.83.4 run_c2_v4_1.py fd62e9ab): ONE ssh per call, one mode
per call.  argv: <deploy|preflight|launch> "<approval line>"   (the line must equal approval_line(mode, n); it is written to
the evidence together with the attempt number n).  This tool approves nothing; each line needs its own separate approval.
Before any SSH, in every mode, read only, in this order (any problem refuses the mode):
  1. provenance_problems: the two local provenance files (c2.derived_from, c2r.derived_from) by location, name and full
     SHA, and the remote split takes exactly those two records out of the server bindings;
  2. c2r_local_problems: the six c2r.ruling files read and compared by name and full SHA; the config's ruling_record and
     ruling_sources, the record's user_sources (names, SHAs, order) and the c2r registrations agree; every must_contain of
     the third source lies inside the section 用户原文（逐字） of the approval note (a local tool check: the driver matches
     the whole file and cannot do this; must_contain proves text presence only);
  3. history_problems: judged per stage, not with the conditions of an earlier stage on today's tree --
       old deploys     v0.83.2 deploy attempt_01 (exit 3, refused before writing), v0.83.3 deploy attempt_01 (exit 5, deployed);
       old preflight   v0.83.4 preflight attempt_01 (exit 0);
       used launch     v0.83.4 launch attempt_01 (exit 0): one start already used on the OLD config.  It neither refuses
                       nor allows a start of this version and does not count in this version's one-shot;
       old run end     polls 001-004, the run report 6e521098, the old 0003 FAILED receipt 9af605d4;
       CL87 forensics  attempt_01, its 6 files;
       v0.88           local only, stopped at P2, no server attempt: cl88_c2r_tools holds exactly its registered files;
     the 156 old evidence files by the CL87 manifest (none changed, added or missing).  An unknown attempt refuses.
Attempt gates:
  deploy     attempt n >= 2 only if EVERY earlier deploy attempt proves from its own complete evidence that it stopped
             before the write branch: recorded exit 3 (no timeout), the same stdin SHA as now (a changed payload cannot use
             an earlier retry approval), stdout complete, pre_deploy_verdict all_pass false, done deployed=false, no
             write-branch event.  The line for n >= 2 carries the count.  Anything else -- exit 0 / 4 / 255 / timeout, a
             partial write -- refuses: report and stop, nothing retried, removed or completed.
  launch     one-shot in this version: any earlier attempt of this version, whatever its exit, 255, timeout or unclear result, refuses.
  preflight  may be repeated.
Server side: remote_c2r_v4_1.py (stdin; python -B -I -).  SSH parameters as in v4 stage B / C."""
import ast
import base64
import datetime
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parent
V4 = T5 / 'cl75_driver_v4'
V41 = T5 / 'cl83_driver_v4_1'
S0 = T5 / 'cl61_h5_contract/stage0/code'
R2 = T5 / 'cl61_h5_contract/stage1r2/code'
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
REMOTE_SCRIPT = HERE / 'remote_c2r_v4_1.py'
TOOL_VERSION = 'cl-v0.88.1'
APPROVALS = {'deploy': '批准 CL v0.88.1 阶段 B：deploy', 'preflight': '批准 CL v0.88.1 只读预检：preflight', 'launch': '批准 CL v0.88.1 阶段 C：launch'}
MODES = ('deploy', 'preflight', 'launch')
# D-q: the provenance files of the config (local only), at their config positions
PROVENANCE_FILES = {('c2', 'derived_from'): (T5 / 'cl81_c2_resume/SERIAL_CONFIG_C2_DRAFT.json', '3dd2951a84c232734089dbebca2e3cf3191df9198894a6a68e730009ed536a02'),
                    ('c2r', 'derived_from'): (V41 / 'config/SERIAL_CONFIG_C2_v4_1_DRAFT.json', 'b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f')}
# the history since v0.83.3 (read only)
V834_EV = T5 / 'cl83_4_c2_tools' / 'evidence'
V834_LOCAL = ('local', 'regression', 'regression_current', 'regression_v0833', 'regression_v0833_SUMMARY.json', 'regression_v0833_SUMMARY.stderr.txt',
              'wsl', 'untouched_check.json', 'RUN_RC.txt', 'START_SNAPSHOT.sha256')  # local test evidence, not attempts
V834_POLLS = ('poll_001.json', 'poll_002.json', 'poll_003.json', 'poll_004.json')
OLD_MANIFEST = (T5 / 'cl87_c2_0003_readonly_check/evidence/old_evidence/AFTER_SSH.sha256', '584103793af33e5750bbd8aa9a06d3bd6be0bf6b5d4eb439cd1f55197b27c35b')
OLD_DIRS = ('cl83_2_c2_tools/evidence', 'cl83_3_c2_tools/evidence', 'cl83_4_c2_tools/evidence')
CL87_DIR = T5 / 'cl87_c2_0003_readonly_check/evidence/check'
CL87_ATTEMPT = {'PAYLOAD.json': '96bc0d71786b92c0b4b01022b008954ecab4454efcbb01f21a692bc0f24774bd',
                'SSH_EXIT.json': '8e5d39cfc4a7f5449a13f1d4c7db6937e2cd3a34b504b7d67fe7389db403afbe',
                'attempt.json': '5b7537fb91439e3d69cd41423bbd9bb1cf8335937c5c2d01d3041689672beabf',
                'stderr.txt': 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855',
                'stdin.sha256': 'd5d8eabb1167b046aae8e223337e21b18729c61c43913474d1306efb59e82d59',
                'stdout.jsonl': '79c378e37487081e9e47f1769d811ad8502110ca7952ace47db1900c4d930f9d'}
OLD_RUN_FILES = {T5 / 'cl83_4_stage_c/STAGE_C_RUN_REPORT.md': '6e5210989a692d939cc519d3f822418311fc9e8348d7aa817fdb172f19a50279',
                 T5 / 'cl87_c2_0003_readonly_check/evidence/decoded_from_attempt_01/BATCH_RECEIPT.json': '9af605d4580b977043d7dc200d2f4f20b50b3c68da20d610a1b36abc128c957f'}
V088_DIR = T5 / 'cl88_c2r_tools'
V088_FILES = {'APPROVAL_NOTE_CL_v0_88.md': '787106a18777f29c20713c0fbe726bda45b3d1c8479cb7f6c5f2c4cbec47b621',
              'PROMPT_CL_v0_88_c2_recovery_local.md': '4b5b00ed33873153a54c14dd710be8f23609f3b1259c2a78928b36ca6d5d9aa4',
              'REPORT.md': '39ab0053341046abb60eb222e3f37e96efd81a2e1500dc0ac87eb0563ba49792',
              'RULING_2026-10-30_1451_recovery_scope.md': 'af50be48017feba2e86bcf38c3d9f75a2ef2114a3d5c865d19f334df5e540666',
              'config/SERIAL_CONFIG_C2R_v4_1_DRAFT.json': '71ad35172bf79a0ec8cc0ed5c3a8237fff205a0691682a395ba4c0618d43fd0c',
              'config/build_c2r_config.py': '310fdc5d810ccbc77066e82fcfe0b43159b8c6a69fc56dfd9625c226e06c89a5',
              'config/check_c2r_config.py': 'bd1fb0fa173170117686a64c09973560dc48c928dfe0740ed2e804f08cb77fcd',
              'evidence/check_c2r_config.json': 'c294b30ec5c3bd9bbcdf4a8c58b356e491becb4da392ac1d339cd21adb041f4a'}
NOTE_SECTION = ('## 用户原文（逐字）', '## 审查方附注')
# D-r: the v0.83.3 history (read only): deployed and verified, only bound_files_present_and_equal failed
V833_EV = T5 / 'cl83_3_c2_tools' / 'evidence'
V833_ATTEMPT = {'PAYLOAD.json': 'ee0df0842aa95a2ea7443a2fa6f98cd2982796dcc7870b2c3cf7ca3c0e840f98',
                'SSH_EXIT.json': '849a5c234d10e2ffe90c2e9cfabcd32e71226794af247519b8321211a35a6393',
                'attempt.json': '2905ab9caea8d7796dcc1e7169c324e18e6539c7db8ae2c25c873a1b18e284b7',
                'stderr.raw': 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855',
                'stdin.sha256': '7f8843cd7e64ba40d491dcd60987bb3976e7385d66ef36a983fa7a8256288e62',
                'stdout.jsonl': 'ec552ec81b7a077155474a4548214182690a3042941ac57890e25f9759eb2f27'}
V833_STDIN_SHA = '6e750e276177bf2b1c30f9bd83ba192324282aaec28cfbfb05927a6948de524e'
V833_LOCAL = ('local', 'regression', 'regression_current', 'regression_v0831', 'regression_v0832', 'wsl', 'untouched_check.json',
              'RUN_RC.txt', 'START_SNAPSHOT.sha256')  # local test evidence, not attempts
V833_EVENTS = ('nvidia_smi', 'identity', 'server_clock', 'process_scan', 'pre_deploy_verdict', 'code_deployed', 'config_written',
               'deploy_verified', 'nvidia_smi', 'identity', 'server_clock', 'loginctl_before', 'process_scan', 'config_and_dirs',
               'load_config', 'ledger_status', 'process_scan', 'isolation_ledgers', 'free_bytes', 'product_dirs', 'bound_files',
               'unitraj_root', 'dev_v1', 'start_problems', 'commit_tokens', 'process_scan', 'preflight_verdict', 'done')
V833_STOP = ['bound_files_present_and_equal']
V833_BAD = ['SERIAL_CONFIG_C2_DRAFT.json']
STATE = '代码与配置已部署并核验，启动预检未通过，C-2 尚未启动'  # the user's wording (approval note 23:26) of the v0.83.3 end state
# D-l: the v0.83.2 history (read only)
PRIOR_DIR = T5 / 'cl83_2_c2_tools'
PRIOR_EV = PRIOR_DIR / 'evidence'
PRIOR_RUNNER = (PRIOR_DIR / 'run_c2_v4_1.py', '6940244a76497206ebbc9db1cc16314a4dd1bbd701cccd27b6a9955af0cd238c')
PRIOR_ATTEMPT = {'PAYLOAD.json': 'a2ab1dc24076c44a1555ad93e71f84a06e062f74a5de94523457ccd6547cda42',
                 'SSH_EXIT.json': '7bb5f0eeb0099c1cb42acbabbbebdfe659fc2c947f52fa2292445d436cf4881e',
                 'attempt.json': '03d0363a1a09dc49cd4aa944568ab58332a0851c2206b6c8ce14e8cc9f1adfbd',
                 'stderr.raw': 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855',
                 'stdin.sha256': 'be18e3d38d0aa49f487445e4fdb97806bfa9af40d1b300fa41c577e1c323b7f1',
                 'stdout.jsonl': 'd3e0826efba7752a91b7bd4b921347144c506bb4b0c51b081e46f842ba220510'}
PRIOR_STDIN_SHA = '8c8a0d224ecaaab9f101605d51d2fba891c8c6345640903d313d9119f131395f'
PRIOR_LOCAL = ('local', 'regression', 'regression_v0831', 'wsl', 'untouched_check.json')  # local test evidence, not attempts
PRIOR_SAME = ('deploy_attempt_problems', 'strict_jsonl', 'WRITE_BRANCH')  # the judge and what it uses
WRITE_BRANCH = ('code_deployed', 'config_written', 'deploy_failed', 'deploy_verified', 'preflight_verdict',
                'launch_command', 'driver_started')
SSH = ['ssh', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts', '-o', 'HostKeyAlgorithms=ssh-ed25519',
       '-o', 'ConnectTimeout=15', 'thsxw@10.4.42.243']
REMOTE = P + '/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -'
TIMEOUT = {'deploy': 5 * 3600, 'preflight': 5 * 3600, 'launch': 5 * 3600}

# bound local evidence (path, SHA-256)
B = {
    'config': (HERE / 'config/SERIAL_CONFIG_C2R_v4_1_B.json', '0dc9a6528161def3216bc3e011b4660b24007f50f4ace45e236d458fcfe0b9e2'),
    'record': (HERE / 'record/RESUME_EXCEPTION_RULING_dev-v1_c2r.json', '8280ade7a5c42681e9fdfd2d25c9006d0f72b4095d6ca00929a7b8d4182e4224'),
    'note': (HERE / 'APPROVAL_NOTE_CL_v0_88_1.md', '96b4d6fafd1a60431232f62065cb1900c60b499b7df046be25dc0a26d1b5d38a'),
    'manifest_v4_1': (V41 / 'PAYLOAD_MANIFEST_v4_1_DRAFT.json', '4e340c5c3054299192ab6f12d4dc059add9c1387ae8a56e6f38562283ca6ca79'),
    'driver_v4_1': (V41 / 'serial_driver.py', '4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70'),
    'old_record': (V41 / 'ruling/RESUME_EXCEPTION_RULING_dev-v1.json', '790968edfb041654115b2aabc2b6454abe0a433ecac21092aa5b7db2ced12d87'),
    'v834_launch_payload': (T5 / 'cl83_4_c2_tools/evidence/launch/attempt_01/PAYLOAD.json', 'b18fcfb20fabf11d063912c49e522348f67bb109518210a6ce2dad2db68dc26c'),
    'cl87_stdout': (T5 / 'cl87_c2_0003_readonly_check/evidence/check/attempt_01/stdout.jsonl', '79c378e37487081e9e47f1769d811ad8502110ca7952ace47db1900c4d930f9d'),
    'poll_004': (T5 / 'cl83_4_c2_tools/evidence/polls/poll_004.json', '44414615cb2d01c155b012dce3c9604dbf5e75b4ff4841bd4d8ed3f3f76ae6fe'),
}
NEW_FILES = (('APPROVAL_NOTE_CL_v0_88_1.md', 'note'), ('RESUME_EXCEPTION_RULING_dev-v1_c2r.json', 'record'), ('serial_config_c2r_v4_1.json', 'config'))
STAGE_C_RUN = 'run-1793324090858532204'
B0002 = {'token': '5e3dbde305b14ebca3652c817aadcb1c', 'committed_bytes': 25576890368,
         'receipt_rel': 'train-s02-batch-0002/%s/BATCH_RECEIPT.json' % STAGE_C_RUN,
         'receipt_sha256': 'c00634d7fbbc63f2f3a421389f4fc10ae40bcb1ab4ad060b985be9d8faa96de2'}
PROGRESS = {'sha256': 'c892f9afc9099a1efbe1c1e218d54883a36ecfd09ba6eb677ced3b27a841898c', 'size': 17451, 'lines': 15}
CONFIG_NAME = 'serial_config_c2r_v4_1.json'


def sha(b): return hashlib.sha256(b).hexdigest()


def bound(key):
    path, want = B[key]
    raw = path.read_bytes()
    if want is not None and sha(raw) != want:
        raise SystemExit('SHA mismatch: %s' % path)
    return raw


def item(data): return {'b64': base64.b64encode(data).decode('ascii'), 'sha256': sha(data)}


def remote_module():
    ns = {'PAYLOAD_B64': base64.b64encode(b'{}').decode(), '__name__': 'remote_c2r_v4_1'}
    exec(compile(REMOTE_SCRIPT.read_text(encoding='utf-8'), 'remote_c2r_v4_1.py', 'exec'), ns)
    return ns


def jsonl(raw):
    return [json.loads(l) for l in raw.decode('utf-8', 'replace').splitlines() if l.startswith('{')]


def control_expected(cfg, old_payload):
    """The state after stage C: the entries the v0.83.4 launch payload bound (unchanged since; progress.jsonl replaced by
    the 15-line baseline), the v0.83.3 config file, and what stage C added, as far as it is locally known: the driver logs
    and the old 0003 run dir by CL87 (names, sizes, SHAs), the 0002 receipt by its SHA.  The rest of the 0002 run dir has no
    local baseline: control_record_only."""
    exp = {k: dict(v) for k, v in old_payload['control_expected'].items()}
    exp['progress.jsonl'] = {'kind': 'f', 'mode': '0o100644', 'size': PROGRESS['size'], 'sha256': PROGRESS['sha256']}
    exp['serial_config_c2_v4_1.json'] = {'kind': 'f', 'mode': '0o100444', 'sha256': old_payload['config_sha256']}
    rows = jsonl(bound('cl87_stdout'))
    item = lambda name: next(r for r in rows if r.get('item') == name)  # noqa: E731
    log = 'driver-run-train-s02-batch-0002-1793324090620804401'
    head = next(r for r in rows if r.get('item') == log + '.stdout.log' and r.get('kind') == 'chunked_header')
    err = item(log + '.stderr.log')
    exp[log + '.stdout.log'] = {'kind': 'f', 'size': head['size'], 'sha256': head['sha256_retrieved'], 'mtime_ns': head['mtime_ns']}
    exp[log + '.stderr.log'] = {'kind': 'f', 'size': err['size'], 'sha256': err['sha256_retrieved']}
    b3 = 'train-s02-batch-0003'
    exp[b3] = {'kind': 'd'}
    for e in item('listing')['entries']:
        rel = b3 + '/' + e['rel']
        exp[rel] = {'kind': 'd' if e['type'] == 'dir' else 'f', 'mtime_ns': e['mtime_ns']}
        if e['type'] != 'dir':
            exp[rel]['size'] = e['size']
    exp['%s/%s/BATCH_RECEIPT.json' % (b3, STAGE_C_RUN)]['sha256'] = next(r for r in rows if r.get('kind') == 'sha_check')['sha256_whole_file']
    for r in rows:
        if r.get('item') == 'run_dir_file':
            exp['%s/%s/%s' % (b3, STAGE_C_RUN, r['name'])]['sha256'] = r['sha256_retrieved']
    exp['train-s02-batch-0002'] = {'kind': 'd'}
    exp['train-s02-batch-0002/' + STAGE_C_RUN] = {'kind': 'd'}
    exp[B0002['receipt_rel']] = {'kind': 'f', 'sha256': B0002['receipt_sha256']}
    return exp, sorted(item('C_top_names')['names']), 'train-s02-batch-0002/%s/' % STAGE_C_RUN


def old_0003_registration(cfg):
    sup = cfg['c2r']['superseded_0003']
    rows = jsonl(bound('cl87_stdout'))
    table = next(r for r in rows if r.get('item') == 'stat_table')
    return {'token': sup['token'], 'task_id': sup['task_id'], 'output_root': sup['output_root'], 'receipt_path': sup['receipt']['path'],
            'receipt_sha256': sup['receipt']['sha256'], 'committed_residual_bytes': sup['close_held']['committed_residual_bytes'],
            'expected_tree_state_sha256': sup['close_held']['residual']['tree_state_sha256'],
            'names_and_sizes': sorted([e['name'], e['size']] for e in table['entries'])}


def build_payload(mode, with_files=None):
    assert mode in APPROVALS
    with_files = mode == 'deploy' if with_files is None else with_files
    cfg_raw = bound('config')
    cfg = json.loads(cfg_raw)
    man = json.loads(bound('manifest_v4_1'))
    old = json.loads(bound('v834_launch_payload'))
    bound('driver_v4_1')
    bound('old_record')
    assert old['code_files'] == man['code_files'] and old['ruling_files'] == man['ruling_files']
    assert {k: v for k, v in cfg['code_sha256'].items() if '/' not in k} == man['code_files']
    e = cfg['resume']['stopped_pending_ruling'][0]
    new_files = [{'name': n, 'sha256': sha(bound(k)), 'size': len(bound(k))} for n, k in NEW_FILES]
    file_items = {n: item(bound(k)) for n, k in NEW_FILES}
    assert e['ruling_record']['sha256'] == sha(bound('record')) and e['ruling_sources'][2]['sha256'] == sha(bound('note'))
    billed = dict(old['committed_billed'])
    billed['train-s02-batch-0002'] = [B0002['token'], B0002['committed_bytes']]
    assert {p['batch_id']: p['token'] for p in cfg['resume']['prior_committed']} == {b: v[0] for b, v in billed.items()}
    exp, top, record_only = control_expected(cfg, old)
    assert len(top) == 24 and {k.split('/')[0] for k in exp} == set(top)
    b3 = next(x for x in cfg['sequence'] if x['batch_id'] == 'train-s02-batch-0003')
    poll = json.loads(bound('poll_004'))
    payload = {
        'mode': mode, 'project_root': cfg['project_root'], 'code_dir': cfg['code_dir'], 'v4_code_dir': old['v4_code_dir'],
        'control_dir': cfg['control_dir'], 'config_name': CONFIG_NAME, 'config_sha256': sha(cfg_raw),
        'code_files': man['code_files'], 'ruling_files': man['ruling_files'], 'v4_code_files': old['v4_code_files'], 'v4_inputs': old['v4_inputs'],
        'control_expected': exp, 'control_top_names': top, 'control_record_only': record_only, 'supplement_code_dir': old['supplement_code_dir'],
        'unitraj_bound': old['unitraj_bound'], 'unitraj_register_only': old['unitraj_register_only'],
        'common_utils_key': old['common_utils_key'], 'common_utils_sha256': old['common_utils_sha256'],
        'dev': old['dev'], 'old_held': old['old_held'], 'old_held_output_root': old['old_held_output_root'],
        'accepted_token': old['accepted_token'], 'acceptance_sha256': old['acceptance_sha256'], 'committed_billed': billed,
        'start': 'train-s02-batch-0003', 'through': 'train-s02-batch-0001',
        'new_0003': {'task_id': b3['task_id'], 'output_root': b3['output_root']}, 'old_0003': old_0003_registration(cfg),
        'rebind': {'ruling_record': e['ruling_record'], 'ruling_sources': e['ruling_sources']},
        'new_files': new_files, 'write_order': [n for n, _ in NEW_FILES], 'progress': PROGRESS,
        'b0002_receipt_rel': B0002['receipt_rel'], 'b0002_receipt_sha256': B0002['receipt_sha256'],
        'autobot_committed_baseline': poll['result']['ledger']['autobot_h5']['committed_bytes'],
        'isolation_root': old['isolation_root'], 'bound_count': len(remote_module()['provenance_split'](cfg)[0]),
        'target_roots': old['target_roots'], 'ledger_daemon_argv': old['ledger_daemon_argv'], 'watch_names': old['watch_names']}
    if with_files:
        payload['file_items'] = file_items
    return payload


def script_for(payload):
    body = REMOTE_SCRIPT.read_bytes()
    return ('PAYLOAD_B64 = %r\n' % base64.b64encode(json.dumps(payload, sort_keys=True).encode('utf-8')).decode('ascii')).encode('utf-8') + body


def summary_payload(payload):
    out = {k: v for k, v in payload.items() if k != 'file_items'}
    if 'file_items' in payload:
        out['file_items_sha256'] = {k: v['sha256'] for k, v in payload['file_items'].items()}
    return out


def approval_line(mode, n):
    """The line attempt n of this mode needs: deploy n >= 2 carries the count; launch exists only for n == 1."""
    if mode == 'deploy' and n >= 2:
        return '%s 第 %d 次' % (APPROVALS['deploy'], n)
    return APPROVALS[mode]


def attempt_dirs(ev):
    return sorted(p for p in ev.glob('attempt_*') if p.is_dir())


def strict_jsonl(raw):
    """Every non-empty line must be a JSON object with a kind; None if the output is not completely parseable."""
    rows = []
    for line in raw.decode('utf-8', 'replace').splitlines():
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except ValueError:
            return None
        if not isinstance(row, dict) or 'kind' not in row:
            return None
        rows.append(row)
    return rows


def deploy_attempt_problems(adir, stdin_sha):
    """Why an earlier deploy attempt does NOT prove that it stopped before the write branch ([] = proven)."""
    problems = []
    need = ('attempt.json', 'stdin.sha256', 'PAYLOAD.json', 'stdout.jsonl')
    missing = [n for n in need if not (adir / n).is_file()]
    if missing:
        return ['evidence files missing: %s' % missing]
    att = json.loads((adir / 'attempt.json').read_text(encoding='utf-8'))
    if att.get('exit_code') != 3:
        problems.append('remote exit code %r, not 3' % att.get('exit_code'))
    if att.get('note'):
        problems.append('attempt note %r' % att.get('note'))
    if (adir / 'stdin.sha256').read_text(encoding='utf-8').strip() != stdin_sha:
        problems.append('stdin SHA differs from this run (other tool or payload)')
    rows = strict_jsonl((adir / 'stdout.jsonl').read_bytes())
    if rows is None:
        return problems + ['stdout not completely parseable']
    kinds = [r['kind'] for r in rows]
    if not rows or kinds[0] != 'nvidia_smi' or kinds[-1] != 'done':
        problems.append('stdout incomplete: first %r, last %r' % (kinds[:1], kinds[-1:]))
    pre = next((r for r in rows if r['kind'] == 'pre_deploy_verdict'), None)
    if not pre or pre.get('all_pass') is not False:
        problems.append('no pre_deploy_verdict with all_pass false')
    done = rows[-1] if rows and kinds[-1] == 'done' else {}
    if done.get('deployed') is not False:
        problems.append('done does not say deployed=false')
    entered = sorted(set(kinds) & set(WRITE_BRANCH))
    if entered:
        problems.append('write-branch events present: %s' % entered)
    return problems


def gate(mode, ev, stdin_sha):
    """(attempt number, problems): problems non-empty -> this call must not run."""
    dirs = attempt_dirs(ev)
    n = len(dirs) + 1
    if mode == 'launch' and dirs:
        return n, ['launch is one-shot: earlier attempt(s) %s exist (whatever their outcome)' % [d.name for d in dirs]]
    problems = []
    if mode == 'deploy':
        for d in dirs:
            problems += ['%s: %s' % (d.name, p) for p in deploy_attempt_problems(d, stdin_sha)]
    return n, problems


def top_segments(src, names):
    """Source segments of the named top-level functions / assignments (None for an absent name)."""
    out = dict.fromkeys(names)
    for n in ast.parse(src).body:
        key = n.name if isinstance(n, (ast.FunctionDef, ast.ClassDef)) else \
            n.targets[0].id if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) else None
        if key in out:
            out[key] = ast.get_source_segment(src, n)
    return out


def prior_judge(prior_runner=None, own=None):
    """(deploy_attempt_problems to judge the v0.83.2 attempt with, how): this file's own when it and what it uses are
    byte-identical to the bound v0.83.2 runner, otherwise the v0.83.2 runner's own, loaded read-only (no bytecode).
    own: the source to compare instead of this file (tests only)."""
    path, want = prior_runner or PRIOR_RUNNER
    raw = path.read_bytes()
    if sha(raw) != want:
        raise SystemExit('SHA mismatch: %s' % path)
    old = top_segments(raw.decode('utf-8'), PRIOR_SAME)
    if all(old.values()) and top_segments(own or Path(__file__).read_text(encoding='utf-8'), PRIOR_SAME) == old:
        return deploy_attempt_problems, 'own (byte-identical to v0.83.2 %s: %s)' % (want[:8], ', '.join(PRIOR_SAME))
    ns = {'__name__': 'run_c2_v4_1_v0_83_2', '__file__': str(path)}
    exec(compile(raw.decode('utf-8'), str(path), 'exec'), ns)
    return ns['deploy_attempt_problems'], 'loaded from v0.83.2 %s (own copy differs)' % want[:8]


def prior_version_problems(prior_ev=None, prior_runner=None):
    """D-l: ([] = the v0.83.2 history is exactly the registered deploy attempt_01, proven a pre-deploy refusal; info).
    Read only; judged with the OLD stdin SHA, never this version's."""
    ev = prior_ev or PRIOR_EV
    try:
        judge, how = prior_judge(prior_runner)
    except (SystemExit, Exception) as exc:
        return ['v0.83.2 runner not usable as judge: %s' % exc], {'judge': None}
    info = {'evidence': str(ev), 'judge': how, 'stdin_sha256': PRIOR_STDIN_SHA}
    if not ev.is_dir():
        return ['v0.83.2 evidence dir missing: %s' % ev], info
    problems = []
    for name in ('launch', 'preflight'):
        if (ev / name).exists():
            problems.append('v0.83.2 %s/ exists (%s)' % (name, 'launch is one-shot over both versions' if name == 'launch' else 'not registered'))
    other = sorted(p.name for p in ev.iterdir() if p.name not in ('deploy', 'launch', 'preflight') + PRIOR_LOCAL)
    if other:
        problems.append('v0.83.2 evidence has unregistered entries: %s' % other)
    stray = sorted(p.relative_to(ev).as_posix() for p in ev.rglob('attempt_*') if p.relative_to(ev).as_posix() != 'deploy/attempt_01')
    if stray:
        problems.append('v0.83.2 attempt entries other than deploy/attempt_01: %s' % stray)
    a = ev / 'deploy' / 'attempt_01'
    if not (ev / 'deploy').is_dir() or not a.is_dir():
        return problems + ['v0.83.2 deploy/attempt_01 missing'], info
    names = sorted(p.name for p in (ev / 'deploy').iterdir())
    if names != ['attempt_01']:
        problems.append('v0.83.2 deploy/ holds %s, not exactly [attempt_01]' % names)
    files = sorted(p.name for p in a.iterdir())
    if files != sorted(PRIOR_ATTEMPT):
        problems.append('v0.83.2 deploy/attempt_01 holds %s, not exactly the 6 registered files' % files)
    for name, want in sorted(PRIOR_ATTEMPT.items()):
        got = sha((a / name).read_bytes()) if (a / name).is_file() else None
        if got != want:
            problems.append('v0.83.2 deploy/attempt_01/%s SHA %s, registered %s' % (name, got, want))
    try:
        problems += ['v0.83.2 deploy/attempt_01: %s' % p for p in judge(a, PRIOR_STDIN_SHA)]
    except Exception as exc:
        problems.append('v0.83.2 deploy/attempt_01 not judgeable: %r' % exc)
    return problems, info


def binding_pairs(found):
    """{(path, sha256)} of a bindings() result."""
    return {(p, s) for p, digests in found.items() for s in digests}


def provenance_problems(cfg=None, prov_files=None):
    """D-q, local, before any SSH: ([] = both derived_from records of the config are exactly the local provenance files,
    which exist with their registered SHAs, and the remote split takes out those two records and nothing else; info)."""
    files = prov_files or PROVENANCE_FILES
    try:
        cfg = json.loads(bound('config')) if cfg is None else cfg
        ns = remote_module()
    except (SystemExit, Exception) as exc:
        return ['config or remote script not usable: %s' % exc], {}
    problems, info = [], {'files': {}}
    regs = []
    for (block, key), (path, want) in sorted(files.items()):
        node = cfg.get(block)
        rec = node.get(key) if isinstance(node, dict) else None
        got = sha(path.read_bytes()) if path.is_file() else None
        reg = {'path': path.name, 'sha256': want}
        regs.append((reg['path'], reg['sha256']))
        info['files']['%s.%s' % (block, key)] = {'file': str(path), 'file_sha256': got, 'registered_sha256': want, 'config_record': rec}
        if got is None:
            problems.append('provenance file missing: %s' % path)
        elif got != want:
            problems.append('provenance file SHA %s, registered %s' % (got, want))
        if rec != reg:
            problems.append('config %s.%s is %r, not exactly %r' % (block, key, rec, reg))
        if ns['PROVENANCE'].get((block, key)) != reg:
            problems.append('remote PROVENANCE at %s.%s differs from the local registration' % (block, key))
    if set(ns['PROVENANCE']) != set(files):
        problems.append('remote PROVENANCE positions differ from the local registration')
    full = ns['bindings'](cfg)
    server, items, split = ns['provenance_split'](cfg)
    problems += ['remote provenance_split: %s' % p for p in split]
    left = binding_pairs(full) - set(regs)
    if binding_pairs(server) != left:
        problems.append('server bindings are not the full bindings minus the provenance records: extra %s, missing %s'
                        % (sorted(binding_pairs(server) - left), sorted(left - binding_pairs(server))))
    info.update(items=items, bindings_full=len(full), server_bindings=len(server), looked_up_on_server=False)
    return problems, info


def user_section(text):
    """(text inside the section 用户原文（逐字）, text of the annex); ValueError when the headings are missing."""
    a, b = text.index(NOTE_SECTION[0]), text.index(NOTE_SECTION[1])
    return text[a + len(NOTE_SECTION[0]):b], text[b:]


def registration_problems(cfg, rec, note_raw):
    """Local tool checks; the driver checks the name / SHA pairs and whole-file must_contain, not these."""
    p = []
    s = cfg['resume']['stopped_pending_ruling'][0]
    pairs = [(Path(b['path']).name, b['sha256']) for b in s['ruling_sources']]
    srcs = rec.get('user_sources') or []
    if pairs != [(x.get('name'), x.get('sha256')) for x in srcs]:
        p.append('ruling_sources and record user_sources differ in name, SHA or order')
    if len(pairs) != 3:
        p.append('expected three ruling_sources, found %d' % len(pairs))
    reb = (cfg.get('c2r') or {}).get('dev_exception_rebind') or {}
    if reb.get('new_record') != {'name': Path(s['ruling_record']['path']).name, 'sha256': s['ruling_record']['sha256']}:
        p.append('c2r.dev_exception_rebind.new_record differs from ruling_record')
    if sha(note_raw) != (pairs[2][1] if len(pairs) > 2 else None):
        p.append('the local approval note is not the third ruling source')
    try:
        user, _ = user_section(note_raw.decode('utf-8'))
        lines = user.split('\n')
        need = (srcs[2].get('must_contain') if len(srcs) > 2 else None) or []
        if not need:
            p.append('the third user source names no must_contain')
        p += ['must_contain outside the user section: %r' % n for n in need if not any(n in l for l in lines)]
    except (ValueError, UnicodeDecodeError) as exc:
        p.append('approval note sections not found: %r' % exc)
    return p


def ruling_file_problems(cfg, root=None):
    """The six c2r.ruling files, each really read here (by name and full SHA)."""
    items = ((cfg.get('c2r') or {}).get('ruling') or {}).get('items') or []
    p = [] if len(items) == 6 else ['c2r.ruling lists %d items, not six' % len(items)]
    for i in items:
        f = (root or T5) / i['local_dir'] / i['name']
        got = sha(f.read_bytes()) if f.is_file() else None
        if got != i['sha256']:
            p.append('c2r.ruling %s: read %s, registered %s' % (i['name'], got, i['sha256']))
    note = next((i for i in items if i['name'] == NEW_FILES[0][0]), None)
    if not note or note['sha256'] != B['note'][1]:
        p.append('the approval note is not registered in c2r.ruling with its full SHA')
    return p


def c2r_local_problems(cfg=None, rec=None, note_raw=None, root=None):
    try:
        cfg = json.loads(bound('config')) if cfg is None else cfg
        rec = json.loads(bound('record')) if rec is None else rec
        note_raw = bound('note') if note_raw is None else note_raw
    except (SystemExit, Exception) as exc:
        return ['config / record / approval note not usable: %s' % exc]
    return ruling_file_problems(cfg, root) + registration_problems(cfg, rec, note_raw)


def deployed_attempt_problems(adir, stdin_sha):
    """D-r: why the v0.83.3 deploy attempt is NOT the registered "deployed and verified, only the named criterion
    failed" ([] = it is).  Its own judge, not the deploy-retry gate deploy_attempt_problems (exit 3, nothing written)."""
    missing = [n for n in sorted(V833_ATTEMPT) if not (adir / n).is_file()]
    if missing:
        return ['evidence files missing: %s' % missing]
    problems = []
    for name in ('attempt.json', 'SSH_EXIT.json'):
        rec = json.loads((adir / name).read_text(encoding='utf-8'))
        if rec.get('mode') != 'deploy' or rec.get('attempt') != 1:
            problems.append('%s: mode %r attempt %r, not deploy 1' % (name, rec.get('mode'), rec.get('attempt')))
        if rec.get('exit_code') != 5:
            problems.append('%s: remote exit code %r, not 5' % (name, rec.get('exit_code')))
        if rec.get('note'):
            problems.append('%s: note %r' % (name, rec.get('note')))
        if rec.get('stdin_sha256') != stdin_sha:
            problems.append('%s: stdin SHA %r, not the old %s' % (name, rec.get('stdin_sha256'), stdin_sha))
    if (adir / 'stdin.sha256').read_text(encoding='utf-8').strip() != stdin_sha:
        problems.append('stdin.sha256 is not the old stdin SHA %s' % stdin_sha)
    rows = strict_jsonl((adir / 'stdout.jsonl').read_bytes())
    if rows is None:
        return problems + ['stdout not completely parseable']
    kinds = [r['kind'] for r in rows]
    if not rows or kinds[0] != 'nvidia_smi' or kinds[-1] != 'done':
        problems.append('stdout incomplete: first %r, last %r' % (kinds[:1], kinds[-1:]))
    if tuple(kinds) != V833_EVENTS:
        problems.append('event chain differs from the registered one: %s' % kinds)
    one = lambda kind: next((r for r in rows if r['kind'] == kind), {})  # noqa: E731
    if one('pre_deploy_verdict').get('all_pass') is not True:
        problems.append('no pre_deploy_verdict with all_pass true')
    if one('deploy_verified').get('ok') is not True:
        problems.append('no deploy_verified with ok true')
    done = rows[-1] if rows and kinds[-1] == 'done' else {}
    if done.get('deployed') is not True or done.get('launched') is not False:
        problems.append('done says deployed=%r launched=%r, not true / false' % (done.get('deployed'), done.get('launched')))
    pv = one('preflight_verdict')
    if pv.get('stop_reasons') != V833_STOP:
        problems.append('preflight_verdict stop_reasons %r, not %r' % (pv.get('stop_reasons'), V833_STOP))
    bad = ((pv.get('checks') or {}).get(V833_STOP[0]) or {}).get('bad')
    if bad != V833_BAD:
        problems.append('%s bad %r, not %r' % (V833_STOP[0], bad, V833_BAD))
    entered = sorted(set(kinds) & {'launch_command', 'driver_started'})
    if entered:
        problems.append('launch events present: %s' % entered)
    return problems


def v0833_history_problems(ev=None):
    """D-r: ([] = cl83_3_c2_tools/evidence is exactly the registered deploy/attempt_01, judged "deployed, only the named
    criterion failed", plus local test evidence; info).  Read only; judged with the OLD stdin SHA, never this version's.
    The check says where this version continues from; it replaces no live check."""
    ev = ev or V833_EV
    info = {'evidence': str(ev), 'judge': 'deployed_attempt_problems (not the deploy-retry gate)', 'stdin_sha256': V833_STDIN_SHA,
            'registered_state': STATE}
    if not ev.is_dir():
        return ['历史已偏离登记状态: v0.83.3 evidence dir missing: %s' % ev], info
    problems = []
    for name in ('launch', 'preflight'):
        if (ev / name).exists():
            problems.append('历史已偏离登记状态: v0.83.3 %s/ exists%s' % (name, ' (launch is one-shot over the three versions)' if name == 'launch' else ''))
    other = sorted(p.name for p in ev.iterdir() if p.name not in ('deploy', 'launch', 'preflight') + V833_LOCAL)
    if other:
        problems.append('历史已偏离登记状态: v0.83.3 evidence has unregistered entries: %s' % other)
    stray = sorted(p.relative_to(ev).as_posix() for p in ev.rglob('attempt_*') if p.relative_to(ev).as_posix() != 'deploy/attempt_01')
    if stray:
        problems.append('历史已偏离登记状态: v0.83.3 attempt entries other than deploy/attempt_01: %s' % stray)
    a = ev / 'deploy' / 'attempt_01'
    if not a.is_dir():
        return problems + ['历史已偏离登记状态: v0.83.3 deploy/attempt_01 missing'], info
    names = sorted(p.name for p in (ev / 'deploy').iterdir())
    if names != ['attempt_01']:
        problems.append('历史已偏离登记状态: v0.83.3 deploy/ holds %s, not exactly [attempt_01]' % names)
    files = sorted(p.name for p in a.iterdir())
    if files != sorted(V833_ATTEMPT):
        problems.append('历史已偏离登记状态: v0.83.3 deploy/attempt_01 holds %s, not exactly the 6 registered files' % files)
    for name, want in sorted(V833_ATTEMPT.items()):
        got = sha((a / name).read_bytes()) if (a / name).is_file() else None
        if got != want:
            problems.append('v0.83.3 deploy/attempt_01/%s SHA %s, registered %s' % (name, got, want))
    try:
        problems += ['v0.83.3 deploy/attempt_01: %s' % p for p in deployed_attempt_problems(a, V833_STDIN_SHA)]
    except Exception as exc:
        problems.append('v0.83.3 deploy/attempt_01 not judgeable: %r' % exc)
    return problems, info


def old_evidence_problems(root=None, manifest=None):
    """The 156 old evidence files as CL87 listed them: none changed, added or missing."""
    root = root or T5
    path, want = manifest or OLD_MANIFEST
    if not path.is_file() or sha(path.read_bytes()) != want:
        return ['old evidence manifest differs: %s' % path]
    listed = dict((l.split('  ', 1)[1], l.split('  ', 1)[0]) for l in path.read_text(encoding='utf-8').splitlines())
    present = {p.relative_to(root).as_posix() for d in OLD_DIRS for p in (root / d).rglob('*') if p.is_file()}
    p = ['old evidence added: ' + r for r in sorted(present - set(listed))] + ['old evidence missing: ' + r for r in sorted(set(listed) - present)]
    p += ['old evidence changed: ' + r for r in sorted(present & set(listed)) if sha((root / r).read_bytes()) != listed[r]]
    if len(listed) != 156:
        p.append('old evidence manifest lists %d files, not 156' % len(listed))
    return p


def v0834_history_problems(ev=None):
    """([] = cl83_4_c2_tools/evidence is exactly the registered preflight and launch attempts and the four polls plus local
    test evidence; info).  The launch attempt is registered as a start already used on the OLD config; it refuses nothing
    and allows nothing here."""
    ev = ev or V834_EV
    info = {'evidence': str(ev), 'used_launch': 'v0.83.4 launch attempt_01, exit 0: a start used on the old config b8515647...; not counted in this version'}
    if not ev.is_dir():
        return ['v0.83.4 evidence dir missing: %s' % ev], info
    p = []
    other = sorted(x.name for x in ev.iterdir() if x.name not in ('preflight', 'launch', 'polls') + V834_LOCAL)
    if other:
        p.append('v0.83.4 evidence has unregistered entries: %s' % other)
    stray = sorted(x.relative_to(ev).as_posix() for x in ev.rglob('attempt_*') if x.relative_to(ev).as_posix() not in ('preflight/attempt_01', 'launch/attempt_01'))
    if stray:
        p.append('v0.83.4 attempt entries other than preflight/launch attempt_01: %s' % stray)
    polls = sorted(x.name for x in (ev / 'polls').iterdir()) if (ev / 'polls').is_dir() else []
    if tuple(polls) != V834_POLLS:
        p.append('v0.83.4 polls are %s, not exactly the four registered' % polls)
    for mode in ('preflight', 'launch'):
        a = ev / mode / 'attempt_01'
        if not a.is_dir():
            p.append('v0.83.4 %s/attempt_01 missing' % mode)
            continue
        att = json.loads((a / 'attempt.json').read_text(encoding='utf-8'))
        if att.get('mode') != mode or att.get('exit_code') != 0 or att.get('note'):
            p.append('v0.83.4 %s attempt_01: mode %r exit %r note %r' % (mode, att.get('mode'), att.get('exit_code'), att.get('note')))
        rows = strict_jsonl((a / 'stdout.jsonl').read_bytes()) or []
        v = next((r for r in rows if r['kind'] == 'preflight_verdict'), {})
        done = rows[-1] if rows else {}
        if v.get('all_pass') is not True or done.get('kind') != 'done':
            p.append('v0.83.4 %s attempt_01: verdict or done row not as registered' % mode)
        if mode == 'launch' and (done.get('launched') is not True or not any(r['kind'] == 'driver_started' for r in rows)):
            p.append('v0.83.4 launch attempt_01: no started driver')
        if mode == 'preflight' and done.get('launched') is not False:
            p.append('v0.83.4 preflight attempt_01 launched')
    return p, info


def run_end_and_forensics_problems(cl87_dir=None, run_files=None):
    """The old run's end state (report, old 0003 FAILED receipt) and CL87: attempt_01 only, its 6 files."""
    d = cl87_dir or CL87_DIR
    p = []
    names = sorted(x.name for x in d.iterdir()) if d.is_dir() else []
    if names != ['attempt_01']:
        p.append('CL87 check/ holds %s, not exactly [attempt_01]' % names)
    a = d / 'attempt_01'
    files = sorted(x.name for x in a.iterdir()) if a.is_dir() else []
    if files != sorted(CL87_ATTEMPT):
        p.append('CL87 attempt_01 holds %s, not exactly the 6 registered files' % files)
    p += ['CL87 attempt_01/%s changed' % n for n, s in sorted(CL87_ATTEMPT.items()) if not (a / n).is_file() or sha((a / n).read_bytes()) != s]
    p += ['old run file changed: %s' % f for f, s in (run_files or OLD_RUN_FILES).items() if not f.is_file() or sha(f.read_bytes()) != s]
    return p


def v088_problems(root=None):
    """v0.88: local only, stopped at P2, no server attempt -- exactly its registered files, unchanged."""
    d = root or V088_DIR
    if not d.is_dir():
        return ['cl88_c2r_tools missing']
    found = {x.relative_to(d).as_posix() for x in d.rglob('*') if x.is_file()}
    p = ['cl88_c2r_tools file added: ' + n for n in sorted(found - set(V088_FILES))] + ['cl88_c2r_tools file missing: ' + n for n in sorted(set(V088_FILES) - found)]
    p += ['cl88_c2r_tools file changed: ' + n for n in sorted(found & set(V088_FILES)) if sha((d / n).read_bytes()) != V088_FILES[n]]
    return p


def history_problems(prior_ev=None, v833_ev=None, v834_ev=None):
    """Every stage by its own judge (approval note v0.88 item 3); returns (labelled problems, info)."""
    prior, prior_info = prior_version_problems(prior_ev)
    v833, v833_info = v0833_history_problems(v833_ev)
    v834, v834_info = v0834_history_problems(v834_ev)
    old = old_evidence_problems()
    end = run_end_and_forensics_problems()
    v088 = v088_problems()
    labelled = [(label, x) for label, x in (('v0.83.2 history', prior), ('v0.83.3 history', v833), ('v0.83.4 history', v834), ('old evidence', old),
                                            ('old run end and CL87', end), ('v0.88', v088)) if x]
    info = {'prior_version_check': {'problems': prior, **prior_info}, 'v0833_history_check': {'problems': v833, **v833_info},
            'v0834_history_check': {'problems': v834, **v834_info}, 'old_evidence_check': {'problems': old},
            'run_end_and_cl87_check': {'problems': end}, 'v088_check': {'problems': v088, 'state': 'local only, stopped at P2, no server attempt'}}
    return labelled, info


def across_versions(mode, n):
    """The state this version continues from, as registered by the history checks (not a live check)."""
    out = {'history_state': 'v0.83.4 launch attempt_01 登记为旧配置上已用掉的一次启动；旧运行第 0003 批 FAILED_HELD_CLOSED；历史核验不代替实时检查'}
    if mode == 'launch':
        out.update(launch_attempt_of_this_version=n, over_versions_note='本版本第 %d 次 launch 尝试；旧配置上已用掉的一次不计入、不抵消' % n)
    return out


def run_mode(argv, ssh=None, ev_root=None, prior_ev=None, v833_ev=None, v834_ev=None, prov_files=None):
    """One call: provenance, the local c2r checks, the history, the gate, then one SSH (injectable for tests), then
    every evidence file."""
    if len(argv) != 3 or argv[1] not in MODES:
        raise SystemExit('usage: run_c2r_v4_1.py <mode> "<approval line>"; modes: %s' % sorted(APPROVALS))
    mode, approval = argv[1], argv[2]
    prov, prov_info = provenance_problems(prov_files=prov_files)
    local = c2r_local_problems()
    hist, hist_info = history_problems(prior_ev, v833_ev, v834_ev)
    refused = [(label, p) for label, p in [('provenance', prov), ('c2r local', local)] + hist if p]
    if refused:
        raise SystemExit('; '.join('%s refused (%s): %s' % (mode, label, json.dumps(p, ensure_ascii=False)) for label, p in refused))
    ev = (ev_root or HERE / 'evidence') / mode
    ev.mkdir(parents=True, exist_ok=True)
    payload = build_payload(mode)
    script = script_for(payload)
    n, problems = gate(mode, ev, sha(script))
    if problems:
        raise SystemExit('%s refused: %s' % (mode, json.dumps(problems, ensure_ascii=False)))
    if approval != approval_line(mode, n):
        raise SystemExit('%s attempt %d needs the approval line %r' % (mode, n, approval_line(mode, n)))
    adir = ev / ('attempt_%02d' % n)
    adir.mkdir()
    (adir / 'stdin.sha256').write_text(sha(script) + '\n', encoding='utf-8')
    (adir / 'PAYLOAD.json').write_text(json.dumps({**summary_payload(payload), 'remote_script_sha256': sha(REMOTE_SCRIPT.read_bytes()),
                                                   'runner_sha256': sha(Path(__file__).read_bytes()), 'tool_version': TOOL_VERSION,
                                                   'approval_line': approval, 'attempt': n, **across_versions(mode, n),
                                                   **hist_info, 'c2r_local_check': {'problems': local},
                                                   'provenance_check': {'problems': prov, **prov_info}},
                                                  indent=1, sort_keys=True, ensure_ascii=False), encoding='utf-8')
    start = datetime.datetime.now(datetime.timezone.utc)
    try:
        cp = (ssh or subprocess.run)(SSH + [REMOTE], input=script, capture_output=True, timeout=TIMEOUT[mode])
        rc, out, err, note = cp.returncode, cp.stdout, cp.stderr, None
    except subprocess.TimeoutExpired as exc:
        rc, out, err, note = None, exc.stdout or b'', exc.stderr or b'', 'local timeout'
    end = datetime.datetime.now(datetime.timezone.utc)
    result = {'mode': mode, 'attempt': n, **across_versions(mode, n), 'approval_line': approval, 'tool_version': TOOL_VERSION,
              'local_clock_utc_start': start.isoformat(), 'local_clock_utc_end': end.isoformat(), 'exit_code': rc, 'note': note,
              'stdout_bytes': len(out), 'stderr_bytes': len(err), 'stderr_tail': err.decode('utf-8', 'replace')[-2000:],
              'stdin_sha256': sha(script)}
    (adir / 'attempt.json').write_text(json.dumps(result, indent=1, ensure_ascii=False), encoding='utf-8')
    (adir / 'stdout.jsonl').write_bytes(out)
    (adir / 'stderr.raw').write_bytes(err)
    rows = jsonl(out)
    result['kinds'] = [r['kind'] for r in rows]
    for kind in ('pre_deploy_verdict', 'preflight_verdict'):
        v = next((r for r in rows if r['kind'] == kind), None)
        result[kind] = v and {'all_pass': v['all_pass'], 'stop_reasons': v['stop_reasons']}
    started = next((r for r in rows if r['kind'] == 'driver_started'), None)
    result['driver'] = started and {k: started[k] for k in ('pid', 'stat', 'ppid_is_1', 'own_session', 'alive', 'logs')}
    result['done'] = next((r for r in rows if r['kind'] == 'done'), None)
    if rc == 255 and not out:
        result['note_255'] = 'exit 255 with no output: whether the remote ran is unknown; not taken as "never connected"'
    text = json.dumps(result, indent=1, ensure_ascii=False, default=str)
    (adir / 'SSH_EXIT.json').write_text(text, encoding='utf-8')
    print(text)
    return result


def main(argv):
    run_mode(argv)


if __name__ == '__main__':
    main(sys.argv)
