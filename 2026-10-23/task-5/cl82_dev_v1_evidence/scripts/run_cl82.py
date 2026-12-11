"""CL v0.82 local runner: one SSH per call, read-only on the server (remote_cl82.py through stdin).
Before connecting: the prompt (47a703ce...) and approval note (0c9c4f48...) are SHA-checked and the note must carry
the pasted line; every bound local input is compared with the FULL SHA of its existing binding record (never an
abbreviation).  Any mismatch: stop, no connection.  Each call writes evidence/<mode>/attempt_NN/ (new dir, 'x' mode).
argv: PREFLIGHT | R1 | R2"""
import base64
import datetime
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
OUT = HERE.parent
T5 = OUT.parent
NL = Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23')
GOVERNING = {
    OUT / 'PROMPT_CL_v0_82_R1_R2_readonly.md': '47a703ceea72aa7ebbfedd1deff20c54329342b20628daf14d1d1b8c6b8af018',
    OUT / 'APPROVAL_NOTE_CL_v0_82.md': '0c9c4f4845cd060b12553ef901323289848ac0693caa09deca5bcb01422a0744',
}
APPROVAL_LINE = '批准 CL v0.82：R1 + R2 只读读取'
# Full SHAs, each taken from an existing binding record (record named on the right).
V4_CONFIG = (T5 / 'cl75_driver_v4/stage_b/SERIAL_CONFIG_v4_BOUND.json',
             '0fb017ff90be8f529b45283915c0c7e8d6a1308428351d98028096a5634d01c3')  # CL81_REPORT.md L26; dev-v1 receipt serial.config_sha256
HANDOFF = (T5 / 'cl75_driver_v4/HANDOFF.json',
           '9c20b9ec9fb86a2ade7a9c61d95caa670ce56f8813379220066d82d240d59322')  # CL81_REPORT.md L22
MANIFEST = (T5 / 'cl81_b0_supplement/deploy/task_CL76_supplement_v1/inputs/dev_scene_manifest.json',
            '31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75')  # v4 config sequence[dev-v1].scene_manifest.sha256
ELIGIBILITY = (NL / 'task_A/code/eligibility_v1_0_1.py',
               '0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945')  # task_A/SHA256SUMS.txt L11
ELIGIBILITY_SUMS = NL / 'task_A/SHA256SUMS.txt'
SSH = ['ssh', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts', '-o', 'HostKeyAlgorithms=ssh-ed25519',
       '-o', 'ConnectTimeout=15', 'thsxw@10.4.42.243']
WATCH_NAMES = ('serial_driver', 'supplement_committed', 'run_full_autobot_h5', 'd_parent', 'supervisor.py',
               'expected_set', 'verify_full_h5', 'dev_filter_confirm', 'corrected_target_gate',
               'run_dynamic_autobot_sample', 'production_entry', 'train.py')
TIMEOUT = 4 * 3600


def sha(b):
    return hashlib.sha256(b).hexdigest()


def bound(item, label, rows):
    path, want = item
    data = path.read_bytes()
    rows.append({'label': label, 'file': str(path), 'sha256': sha(data), 'want': want, 'ok': sha(data) == want})
    if sha(data) != want:
        raise SystemExit('%s SHA mismatch: %s' % (label, path))
    return data


def local_checks():
    rows = []
    for path, want in GOVERNING.items():
        got = sha(path.read_bytes())
        rows.append({'label': 'governing', 'file': str(path), 'sha256': got, 'want': want, 'ok': got == want})
        if got != want:
            raise SystemExit('governing file SHA mismatch: %s' % path)
    if APPROVAL_LINE not in (OUT / 'APPROVAL_NOTE_CL_v0_82.md').read_text(encoding='utf-8'):
        raise SystemExit('approval note lacks the pasted line')
    cfg = json.loads(bound(V4_CONFIG, 'v4 serial config', rows))
    handoff = json.loads(bound(HANDOFF, 'v4 HANDOFF', rows))
    manifest = bound(MANIFEST, 'dev scene manifest', rows)
    elig = bound(ELIGIBILITY, 'eligibility_v1_0_1.py', rows)
    sums_line = '%s  code/eligibility_v1_0_1.py' % ELIGIBILITY[1]
    if sums_line not in ELIGIBILITY_SUMS.read_text(encoding='utf-8').splitlines():
        raise SystemExit('task_A SHA256SUMS.txt does not carry the eligibility full SHA')
    dev = next(s for s in cfg['sequence'] if s['batch_id'] == 'dev-v1')
    if dev['scene_manifest']['sha256'] != MANIFEST[1] or cfg['approved_contract_sha256'] != 'b1022060a1adb66e87be511e8bb704ac4bda384154d34aaae02ff974ccd0f005':
        raise SystemExit('v4 config does not bind the manifest / v0.74 full SHA')
    residual = handoff['stop']['close_held']['residual']
    if handoff['stop']['batch_id'] != 'dev-v1' or handoff['stop']['close_held']['state'] != 'CLOSED_RESIDUAL':
        raise SystemExit('HANDOFF stop is not the dev-v1 CLOSED_RESIDUAL')
    return cfg, handoff, dev, residual, manifest, elig, rows


def build_payload(mode, cfg, handoff, dev, residual, manifest, elig):
    code = cfg['code_dir']
    sources = {
        'v4_serial_config (control dir)': {'path': cfg['control_dir'] + '/serial_config_v4.json', 'sha256': V4_CONFIG[1]},
        'read_config': cfg['read_config'],
        'E run_dynamic_autobot_sample.py': {'path': cfg['e_dir'] + '/run_dynamic_autobot_sample.py',
                                            'sha256': cfg['e_sha256']['run_dynamic_autobot_sample.py']},
        'unitraj base_dataset.py (bound native)': {'path': cfg['unitraj_root'] + '/unitraj/datasets/base_dataset.py',
                                                   'sha256': cfg['unitraj_source_sha256']['unitraj/datasets/base_dataset.py']},
        'base_dataset_provenance.py (executed copy)': cfg['provenance_base_dataset'],
        'run_full_autobot_h5.py': {'path': code + '/run_full_autobot_h5.py', 'sha256': cfg['code_sha256']['run_full_autobot_h5.py']},
        'dev_scene_manifest.json (v4 code dir)': dev['scene_manifest'],
        'dataset_mapping.pkl': dev['dataset_mapping'],
        'dev2915.cbound.json': dev['start_tokens'],
    }
    return {'mode': mode, 'python': cfg['python'], 'project_root': cfg['project_root'], 'endpoint': cfg['endpoint'],
            'cross_stage_ledger': {'path': cfg['c_dir'] + '/cross_stage_ledger.py', 'sha256': cfg['cross_stage_ledger_sha256']},
            'output_root': dev['output_root'], 'dev_token': handoff['stop']['ledger_row']['token'] if 'ledger_row' in handoff['stop'] else handoff['stop']['close_held']['token'],
            'tree_state_sha256': residual['tree_state_sha256'], 'watch_names': list(WATCH_NAMES), 'bound_sources': sources,
            'read_config': cfg['read_config'],
            'manifest': {'b64': base64.b64encode(manifest).decode('ascii'), 'sha256': MANIFEST[1],
                         'server_path': dev['scene_manifest']['path']} if mode == 'R2' else None,
            'eligibility': {'b64': base64.b64encode(elig).decode('ascii'), 'sha256': ELIGIBILITY[1]} if mode == 'R2' else None}


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ('PREFLIGHT', 'R1', 'R2'):
        raise SystemExit(__doc__)
    mode = sys.argv[1]
    cfg, handoff, dev, residual, manifest, elig, rows = local_checks()
    payload = build_payload(mode, cfg, handoff, dev, residual, manifest, elig)
    remote = HERE / 'remote_cl82.py'
    script = ('PAYLOAD_B64 = %r\n' % base64.b64encode(json.dumps(payload, sort_keys=True).encode('utf-8')).decode('ascii')).encode('utf-8') + remote.read_bytes()
    base = OUT / 'evidence' / mode
    base.mkdir(parents=True, exist_ok=True)
    n = len(list(base.glob('attempt_*'))) + 1
    ev = base / ('attempt_%02d' % n)
    ev.mkdir()
    summary = {k: v for k, v in payload.items() if k not in ('manifest', 'eligibility')}
    for k in ('manifest', 'eligibility'):
        if payload[k]:
            summary[k] = {kk: vv for kk, vv in payload[k].items() if kk != 'b64'}
    (ev / 'LOCAL_CHECKS.json').write_text(json.dumps(rows, indent=1, ensure_ascii=False), encoding='utf-8')
    (ev / 'PAYLOAD.json').write_text(json.dumps({**summary, 'remote_cl82_sha256': sha(remote.read_bytes()),
                                                 'run_cl82_sha256': sha(Path(__file__).read_bytes()),
                                                 'stdin_sha256': sha(script), 'ssh_argv': SSH,
                                                 'remote_command': payload['python'] + ' -B -'}, indent=1, sort_keys=True,
                                                ensure_ascii=False), encoding='utf-8')
    start = datetime.datetime.now(datetime.timezone.utc)
    try:
        cp = subprocess.run(SSH + [payload['python'] + ' -B -'], input=script, capture_output=True, timeout=TIMEOUT)
        rc, out, err, note = cp.returncode, cp.stdout, cp.stderr, None
    except subprocess.TimeoutExpired as exc:
        rc, out, err, note = None, exc.stdout or b'', exc.stderr or b'', 'local timeout'
    end = datetime.datetime.now(datetime.timezone.utc)
    with open(ev / 'stdout.jsonl', 'xb') as h:
        h.write(out)
    with open(ev / 'stderr.raw', 'xb') as h:
        h.write(err)
    lines = [json.loads(l) for l in out.decode('utf-8', 'replace').splitlines() if l.startswith('{')]
    result = {'mode': mode, 'attempt': n, 'local_clock_utc_start': start.isoformat(), 'local_clock_utc_end': end.isoformat(),
              'exit_code': rc, 'note': note, 'stdout_bytes': len(out), 'stdout_sha256': sha(out), 'stderr_bytes': len(err),
              'stderr_tail': err.decode('utf-8', 'replace')[-3000:], 'stdin_sha256': sha(script),
              'kinds': sorted({l['kind'] for l in lines}), 'heartbeats': sum(1 for l in lines if l['kind'] == 'heartbeat'),
              'done': next((l for l in lines if l['kind'] == 'done'), None),
              'preflight_problems': next((l['problems'] for l in lines if l['kind'] == 'preflight'), None),
              'interpreter_problems': next((l['problems'] for l in lines if l['kind'] == 'interpreter'), None),
              'errors': [l for l in lines if l['kind'] == 'error']}
    (ev / 'SSH_EXIT.json').write_text(json.dumps(result, indent=1, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(result, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()
