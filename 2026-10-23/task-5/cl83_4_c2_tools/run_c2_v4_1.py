"""CL v0.83.4 C-2 local runner for driver v4.1: ONE ssh per call, one mode per call.
argv: <deploy|preflight|launch> "<approval line>"   (the line must equal approval_line(mode, n); it is written to the
evidence together with the attempt number n)
Attempt gates (v0.83.2, approval note 19:50 item 2; every earlier attempt dir is kept, nothing is overwritten):
  deploy     attempt n >= 2 only if EVERY earlier deploy attempt shows, from its own complete evidence, that it never
             entered the write branch: recorded exit code exactly 3 (no timeout), the same stdin SHA as now (same tool and
             payload), stdout complete (every line JSON, first `nvidia_smi`, last `done`), `pre_deploy_verdict` with
             all_pass false, `done` deployed=false, and none of the write-branch events.  The line for n >= 2 carries
             the count: "... deploy 第 n 次".  Anything else -- exit 0 / 4 / 5 / 255 / timeout, missing or truncated
             output, an unclear result -- refuses (exit 255 with no output is NOT taken as "never connected").
  launch     one-shot: any earlier launch attempt dir, whatever its outcome, refuses.
  preflight  may be repeated.
v0.83.3 (approval note 21:33, D-l): before any SSH, in every mode, the v0.83.2 history is checked read-only
(prior_version_problems): cl83_2_c2_tools/evidence holds exactly the registered deploy/attempt_01 (6 files, full SHAs
bound) and, apart from it, only the local test evidence; deploy_attempt_problems -- byte-identical to v0.83.2 (checked
on the AST source segments, otherwise loaded from the bound v0.83.2 runner) -- returns [] for it with the OLD stdin SHA
8c8a0d22...  Anything else (a changed or missing file, attempt_02, launch/, preflight/, any other attempt entry)
refuses.  This version's own attempts are numbered from 1 in its own evidence/; its deploy attempts carry the count
over both versions (attempt 1 = the 2nd deploy attempt in all); launch is one-shot over both versions.
v0.83.4 (approval note 23:26): before any SSH, in every mode, in this order -- (D-q) provenance_problems: the local
file cl81_c2_resume/SERIAL_CONFIG_C2_DRAFT.json exists with SHA 3dd2951a..., the bound config's c2.derived_from is
exactly that name and SHA, and the remote provenance_split takes exactly that one record out (169 -> 168 server
bindings, the set equal to the full one minus it); (D-r) the v0.83.2 history exactly as in v0.83.3 (pre-deploy
refusal, nothing written; old stdin 8c8a0d22...), then v0833_history_problems: cl83_3_c2_tools/evidence holds only
deploy/attempt_01 (6 files, full SHAs bound) besides its local test evidence, judged by deployed_attempt_problems --
its own judge "deployed, only the named criterion failed" with the old stdin 6e750e27..., not the deploy-retry gate;
(D-s) deploy is refused in this version, whatever the line.  Any problem refuses the mode.  launch is one-shot over
the three versions; preflight stays repeatable, also after a launch attempt of this version.
Server side: remote_c2_v4_1.py (stdin; python -B -I -, site-packages needed for numpy).  The payload is built only from
bound local files, each SHA-checked here (see build_payload); deploy adds the file contents.  SSH parameters as in
v4 stage B / C: -i, BatchMode=yes, StrictHostKeyChecking=yes."""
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
REMOTE_SCRIPT = HERE / 'remote_c2_v4_1.py'
TOOL_VERSION = 'cl-v0.83.4'
APPROVALS = {'preflight': '批准 CL v0.83.4 只读预检：preflight', 'launch': '批准 CL v0.83.4 阶段 C：launch'}  # D-s: no deploy
MODES = ('deploy', 'preflight', 'launch')
# D-q: the provenance file of the config's c2.derived_from (local only)
PROVENANCE_FILE = (T5 / 'cl81_c2_resume/SERIAL_CONFIG_C2_DRAFT.json', '3dd2951a84c232734089dbebca2e3cf3191df9198894a6a68e730009ed536a02')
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
    'config': (V41 / 'config/SERIAL_CONFIG_C2_v4_1_DRAFT.json', 'b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f'),
    'manifest_v4_1': (V41 / 'PAYLOAD_MANIFEST_v4_1_DRAFT.json', '4e340c5c3054299192ab6f12d4dc059add9c1387ae8a56e6f38562283ca6ca79'),
    'driver_v4_1': (V41 / 'serial_driver.py', '4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70'),
    'ruling_record': (V41 / 'ruling/RESUME_EXCEPTION_RULING_dev-v1.json', '790968edfb041654115b2aabc2b6454abe0a433ecac21092aa5b7db2ced12d87'),
    'manifest_v4': (V4 / 'stage_b/evidence/PAYLOAD_MANIFEST.json', '2afe0f9f1a9a1cceaf9e9bf6567891aa98169cdd7a3835ecfe0089c28ba3df2f'),
    'stage_b_b0_stdout': (T5 / 'cl81_b0_supplement/stage_b/evidence/stdout.jsonl', 'b191153b3b8f0166a3979ecb44a6e32ec90d01c04a3c96db9a71c9aa4903a20e'),
    'handoff': (V4 / 'HANDOFF.json', '9c20b9ec9fb86a2ade7a9c61d95caa670ce56f8813379220066d82d240d59322'),
    'progress_server_copy': (V4 / 'stage_c/evidence/receipt_reads/progress.jsonl.server', '074964ee202192bac5ab7e54b964793cbbdf4e1b7b2f2b250930880c276f72f0'),
    'dev_receipt': (V4 / 'stage_c/evidence/receipt_reads/dev-v1_BATCH_RECEIPT.json', '49df3b1b7524ad418624112f489a2c769bd02fa62bb2ff74f6f355339ff48eb6'),
    'cl82_preflight_stdout': (T5 / 'cl82_dev_v1_evidence/evidence/PREFLIGHT/attempt_02/stdout.jsonl', '6b01999ce36d6038752f0203acc2d1454ff060e60f2ff7d1d909858a7742ff3c'),
    'manifest_b0': (T5 / 'cl81_b0_supplement/PAYLOAD_MANIFEST_B0.json', '81bc83a0ebd34bf4e6019e4b68d53860cdec019ae280087d45de5bc53ffe4df2'),
}
SOURCES = {'d_parent.py': S0, 'run_full_autobot_h5.py': S0, 'base_dataset_provenance.py': S0, 'shared_budget.py': S0,
           'ledger_client.py': S0, 'supervisor.py': R2, 'verify_full_h5.py': V4, 'serial_driver.py': V41,
           'dev_filter_confirm.py': V4, 'expected_set.py': V4, 'v4_rules.py': V4}
RULING_SOURCES = {'ruling/RESUME_EXCEPTION_RULING_dev-v1.json': V41 / 'ruling/RESUME_EXCEPTION_RULING_dev-v1.json',
                  'ruling/APPROVAL_NOTE_CL_v0_83.md': V41 / 'APPROVAL_NOTE_CL_v0_83.md',
                  'ruling/PROMPT_CL_v0_83_driver_v4_1_local.md': V41 / 'PROMPT_CL_v0_83_driver_v4_1_local.md'}
VENDOR = Path(r'D:\Codex\NewsLab RTX5090\数据集\writer_adapter_2026-10-22\vendor\UniTraj')
REGISTER_ONLY = ('unitraj/datasets/types.py', 'unitraj/utils/__init__.py', 'unitraj/utils/visualization.py')
OLD_HELD = '973eb53b534e4845af2ae608751484f2'
OLD_HELD_ROOT = P + '/data/h5/train-s02-batch-0001-autobot-sample-gate'  # C2_LAUNCH_NOTES_DRAFT §4 (4e2357fe)
ACCEPTANCE_SHA = 'e85e1ae175bd13d5e2876556f6be3e5ae2c8d5ce79a23d923f615a14a857d40d'
CONFIG_NAME = 'serial_config_c2_v4_1.json'
WATCH_NAMES = ('serial_driver.py', 'supervisor.py', 'run_full_autobot_h5.py', 'expected_set.py', 'verify_full_h5.py',
               'dev_filter_confirm.py', 'supplement_committed.py', 'd_parent.py', 'run_dynamic_autobot_sample.py',
               'corrected_target_gate.py', 'production_entry.py')


def sha(b): return hashlib.sha256(b).hexdigest()


def bound(key):
    path, want = B[key]
    raw = path.read_bytes()
    if want is not None and sha(raw) != want:
        raise SystemExit('SHA mismatch: %s' % path)
    return raw


def item(data): return {'b64': base64.b64encode(data).decode('ascii'), 'sha256': sha(data)}


def remote_module():
    ns = {'PAYLOAD_B64': base64.b64encode(b'{}').decode(), '__name__': 'remote_c2_v4_1'}
    exec(compile(REMOTE_SCRIPT.read_text(encoding='utf-8'), 'remote_c2_v4_1.py', 'exec'), ns)
    return ns


def jsonl(raw):
    return [json.loads(l) for l in raw.decode('utf-8', 'replace').splitlines() if l.startswith('{')]


def control_expected(cfg):
    """Stage C end state as listed by the CL v0.76.2 stage B preflight (b191153b), plus the 20 supplement entries
    that stage B wrote (its control_files / write_scope rows), plus SHAs bound elsewhere for files the listing gives
    without SHA (each with an equal size): progress.jsonl, the dev-v1 failure receipt, the batch 9-20 receipts."""
    rows = jsonl(bound('stage_b_b0_stdout'))
    pre = next(r for r in rows if r['kind'] == 'preflight')['info']['control_listing']
    files = next(r for r in rows if r['kind'] == 'control_files')['files']
    new = next(r for r in rows if r['kind'] == 'write_scope')['new_control_entries']
    control = cfg['control_dir']
    exp, source = {}, {}
    for rel, rec in pre.items():
        exp[rel] = {k: rec[k] for k in ('kind', 'size', 'mode', 'mtime_ns', 'sha256') if k in rec}
        source[rel] = 'stage_b_b0 preflight control_listing'
    for f in files:
        rel = f['path'][len(control) + 1:]
        exp[rel] = {'kind': 'f', **{k: f[k] for k in ('size', 'mode', 'mtime_ns', 'sha256')}}
        source[rel] = 'stage_b_b0 control_files'
    for rel in new:
        if rel not in exp:
            exp[rel] = {'kind': 'd'}
            source[rel] = 'stage_b_b0 write_scope (directory, kind only)'
    assert set(new) <= set(exp) and len(new) == 20 and not set(new) & set(pre)
    extra = {'progress.jsonl': bound('progress_server_copy'),
             'dev-v1/run-1793170699599229445/BATCH_RECEIPT.json': bound('dev_receipt')}
    for rel, raw in extra.items():
        assert exp[rel]['size'] == len(raw) and 'sha256' not in exp[rel], rel
        exp[rel]['sha256'] = sha(raw)
        source[rel] += ' + SHA of the local server copy %s' % sha(raw)[:8]
    for p in cfg['resume']['prior_committed']:
        if p['receipt']['path'].startswith(control + '/'):
            rel = p['receipt']['path'][len(control) + 1:]
            assert rel in exp and 'sha256' not in exp[rel], rel
            exp[rel]['sha256'] = p['receipt']['sha256']
            source[rel] += ' + SHA bound in the config resume.prior_committed'
    return exp, source


def build_payload(mode, with_files=None):
    assert mode in APPROVALS
    with_files = mode == 'deploy' if with_files is None else with_files
    cfg_raw = bound('config')
    cfg = json.loads(cfg_raw)
    man = json.loads(bound('manifest_v4_1'))
    v4m = json.loads(bound('manifest_v4'))
    bound('driver_v4_1')
    bound('ruling_record')
    code_files, file_items = {}, {}
    for name, src in SOURCES.items():
        data = (src / name).read_bytes()
        assert sha(data) == man['code_files'][name] == cfg['code_sha256'][name], name
        code_files[name] = sha(data)
        file_items[name] = item(data)
    ruling = {}
    for rel, src in RULING_SOURCES.items():
        data = src.read_bytes()
        assert sha(data) == man['ruling_files'][rel], rel
        ruling[rel] = sha(data)
        file_items[rel] = item(data)
    assert set(code_files) == set(man['code_files']) and set(ruling) == set(man['ruling_files'])
    e = cfg['resume']['stopped_pending_ruling'][0]
    assert e['failure_receipt'] == e['close_held_receipt'] and e['failure_receipt']['sha256'] == B['dev_receipt'][1]
    h = json.loads(bound('handoff'))
    rows = jsonl(bound('stage_b_b0_stdout'))
    b67 = next(r for r in rows if r['kind'] == 'preflight')['info']['batches']
    billed = {b: [b67[b]['ledger_row']['token'], b67[b]['ledger_row']['actual_written_bytes']] for b in ('train-s02-batch-0006', 'train-s02-batch-0007')}
    billed.update({b['batch_id']: [b['token'], b['committed_bytes']] for b in h['batches'] if b['batch_id'] != 'dev-v1'})
    assert {p['batch_id']: p['token'] for p in cfg['resume']['prior_committed']} == {b: v[0] for b, v in billed.items()}
    cl82 = jsonl(bound('cl82_preflight_stdout'))
    daemon = [p for r in cl82 for p in (r.get('project_processes') or (r.get('info') or {}).get('project_processes') or [])
              if p.get('role') == 'ledger_daemon_serve']
    daemon_argv = daemon[0]['cmdline'].split() if daemon else None
    assert daemon_argv and daemon_argv[2] == cfg['c_dir'] + '/production_entry.py' and daemon_argv[-1] == 'serve', daemon_argv
    register = {rel: sha((VENDOR / rel).read_bytes().replace(b'\r\n', b'\n')) for rel in REGISTER_ONLY}
    exp, _ = control_expected(cfg)
    supplement = P + '/code/task_CL76_supplement_v1'
    payload = {
        'mode': mode, 'project_root': cfg['project_root'], 'code_dir': cfg['code_dir'], 'v4_code_dir': v4m['code_dir'],
        'control_dir': cfg['control_dir'], 'config_name': CONFIG_NAME, 'config_sha256': sha(cfg_raw),
        'code_files': code_files, 'ruling_files': ruling, 'v4_code_files': v4m['code_files'], 'v4_inputs': v4m['inputs'],
        'control_expected': exp, 'supplement_code_dir': supplement,
        'unitraj_bound': {'unitraj/datasets/common_utils.py': cfg['code_sha256']['unitraj/datasets/common_utils.py'],
                          **cfg['unitraj_source_sha256']},
        'unitraj_register_only': register,
        'common_utils_key': 'unitraj/datasets/common_utils.py',
        'common_utils_sha256': cfg['code_sha256']['unitraj/datasets/common_utils.py'],
        'dev': {'token': e['token'], 'task_id': e['task_id'], 'output_root': e['output_root'],
                'failure_receipt': e['failure_receipt']['path'], 'failure_receipt_sha256': e['failure_receipt']['sha256'],
                'expected_tree_state_sha256': e['expected_tree_state_sha256'], 'committed_residual_bytes': e['committed_residual_bytes']},
        'old_held': OLD_HELD, 'old_held_output_root': OLD_HELD_ROOT, 'accepted_token': cfg['acceptance'][0]['token'],
        'acceptance_sha256': ACCEPTANCE_SHA, 'committed_billed': billed,
        'start': 'train-s02-batch-0002', 'through': 'train-s02-batch-0001',
        'isolation_root': cfg['project_root'] + '/isolation', 'bound_count': len(remote_module()['provenance_split'](cfg)[0]),
        'target_roots': [cfg['project_root'] + '/data/h5', cfg['control_dir'], cfg['code_dir'], v4m['code_dir'], supplement,
                         cfg['project_root'] + '/isolation'],
        'ledger_daemon_argv': daemon_argv, 'watch_names': list(WATCH_NAMES)}
    assert payload['unitraj_bound'] == {'unitraj/datasets/common_utils.py': 'f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a',
                                        'unitraj/datasets/base_dataset.py': 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3',
                                        'unitraj/datasets/autobot_dataset.py': '620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41'}
    if with_files:
        payload['file_items'] = file_items
        payload['config_item'] = item(cfg_raw)
    return payload


def script_for(payload):
    body = REMOTE_SCRIPT.read_bytes()
    return ('PAYLOAD_B64 = %r\n' % base64.b64encode(json.dumps(payload, sort_keys=True).encode('utf-8')).decode('ascii')).encode('utf-8') + body


def summary_payload(payload):
    out = {k: v for k, v in payload.items() if k not in ('file_items', 'config_item')}
    if 'file_items' in payload:
        out['file_items_sha256'] = {k: v['sha256'] for k, v in payload['file_items'].items()}
        out['config_item_sha256'] = payload['config_item']['sha256']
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


def provenance_problems(cfg=None, prov_file=None):
    """D-q, local, before any SSH: ([] = the config's c2.derived_from is exactly the local provenance file, which exists
    with its registered SHA, and the remote split takes out that one record and nothing else; info).
    cfg: the parsed config to check (default: the bound config); prov_file: (path, SHA) (default PROVENANCE_FILE)."""
    path, want = prov_file or PROVENANCE_FILE
    try:
        cfg = json.loads(bound('config')) if cfg is None else cfg
        ns = remote_module()
    except (SystemExit, Exception) as exc:
        return ['config or remote script not usable: %s' % exc], {}
    c2 = cfg.get('c2')
    rec = c2.get('derived_from') if isinstance(c2, dict) else None
    got = sha(path.read_bytes()) if path.is_file() else None
    reg = {'path': path.name, 'sha256': want}
    info = {'file': str(path), 'file_sha256': got, 'registered_sha256': want, 'config_c2_derived_from': rec}
    problems = []
    if got is None:
        problems.append('provenance file missing: %s' % path)
    elif got != want:
        problems.append('provenance file SHA %s, registered %s' % (got, want))
    if rec != reg:
        problems.append('config c2.derived_from is %r, not exactly %r' % (rec, reg))
    if ns['PROVENANCE'] != reg or ns['PROVENANCE_AT'] != ('c2', 'derived_from'):
        problems.append('remote PROVENANCE %r at %r differs from the local registration' % (ns['PROVENANCE'], ns['PROVENANCE_AT']))
    full = ns['bindings'](cfg)
    server, item, split = ns['provenance_split'](cfg)
    problems += ['remote provenance_split: %s' % p for p in split]
    if item is None and not split:
        problems.append('remote provenance_split gave no provenance item')
    left = binding_pairs(full) - {(reg['path'], reg['sha256'])}
    if binding_pairs(server) != left:
        problems.append('server bindings are not the full bindings minus the provenance record: extra %s, missing %s'
                        % (sorted(binding_pairs(server) - left), sorted(left - binding_pairs(server))))
    info.update(item=item, bindings_full=len(full), server_bindings=len(server), looked_up_on_server=False)
    return problems, info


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


def across_versions(mode, n):
    """D-r / D-s: the state this version continues from (as registered by the history check, not a live check) and the
    launch attempt counted over v0.83.2, v0.83.3 and v0.83.4 (neither earlier version has one)."""
    out = {'history_state': 'v0.83.3 deploy/attempt_01（总第 2 次 deploy）登记状态：%s；历史核验不代替实时检查' % STATE}
    if mode == 'launch':
        out.update(launch_attempt_over_versions=n, over_versions_note='三个版本合计第 %d 次 launch 尝试；v0.83.2、v0.83.3 无 launch 尝试' % n)
    return out


def run_mode(argv, ssh=None, ev_root=None, prior_ev=None, v833_ev=None, prov_file=None):
    """One call: the provenance, the v0.83.2 and v0.83.3 histories, D-s, the gate, then one SSH (injectable for tests),
    then every evidence file."""
    if len(argv) != 3 or argv[1] not in MODES:
        raise SystemExit('usage: run_c2_v4_1.py <mode> "<approval line>"; modes: %s' % sorted(APPROVALS))
    mode, approval = argv[1], argv[2]
    prov, prov_info = provenance_problems(prov_file=prov_file)
    prior, prior_info = prior_version_problems(prior_ev)
    v833, v833_info = v0833_history_problems(v833_ev)
    ds = ['deploy is not allowed in %s: code and config were deployed by v0.83.3 deploy/attempt_01' % TOOL_VERSION] if mode == 'deploy' else []
    refused = [(label, p) for label, p in (('provenance', prov), ('v0.83.2 history', prior), ('v0.83.3 history', v833), ('D-s', ds)) if p]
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
                                                   'prior_version_check': {'problems': prior, **prior_info},
                                                   'v0833_history_check': {'problems': v833, **v833_info},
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
