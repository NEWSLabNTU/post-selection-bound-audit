"""Local WSL rehearsal of remote_stage_b_b0.py (no server contact).  Two halves:
  windows: python -B rehearse_stage_b_b0_wsl.py windows <scratch>  -- run_stage_b_b0.local_checks + build_payload on
           the real files, payload JSON written to <scratch>; then the WSL half via wsl.exe; then unpack/register of
           case A's stdout into temporary paths (the real SUPPLEMENT_LEDGER.jsonl is not touched).
  wsl:     python3 -B rehearse_stage_b_b0_wsl.py wsl <scratch>  -- per case a fake server tree under /tmp, a fake
           ledger (unix socket, `status` only) in a thread, the remote script fed to python3 -B -I -S - by stdin.
Cases: A stub tool succeeds; B code dir pre-exists; C ACTIVE reservation; D product tree_state differs; E the real
tool under a python without numpy (execution error, non-zero); F stub writes outside supplement/; G payload byte
corrupted (deploy refuses before writing)."""
import base64
import hashlib
import json
import os
import shutil
import socket
import subprocess
import sys
import threading
from pathlib import Path

REAL_P = '/mnt/disk1/thsxw/unitraj_av2_v1'
HERE = Path(__file__).resolve().parent


def sha(b):
    return hashlib.sha256(b).hexdigest()


def remap(obj, new):
    if isinstance(obj, str):
        return obj.replace(REAL_P, new)
    if isinstance(obj, list):
        return [remap(x, new) for x in obj]
    if isinstance(obj, dict):
        return {k: (v if k in ('b64',) else remap(v, new)) for k, v in obj.items()}
    return obj


class FakeLedger(threading.Thread):
    def __init__(self, path, rows):
        super().__init__(daemon=True)
        self.path, self.rows, self.ops = path, rows, []
        self.sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.sock.bind(path)
        self.sock.listen(8)

    def run(self):
        while True:
            try:
                conn, _ = self.sock.accept()
            except OSError:
                return
            with conn, conn.makefile('rwb') as f:
                req = json.loads(f.readline())
                self.ops.append(req.get('op'))
                resp = {'ok': True, 'result': {'reservations': self.rows}} if req.get('op') == 'status' else {'ok': False}
                f.write((json.dumps(resp) + '\n').encode())
                f.flush()


def setup_case(case, base, payload_tpl, staging):
    root = Path('/tmp/cl81b0_reh') / case
    if root.exists():
        shutil.rmtree(root)
    P = root / 'P'
    p = remap(payload_tpl, str(P))
    os.makedirs(p['v4_code_dir'] + '/inputs')
    for rel in p['v4_files']:
        dst = Path(p['v4_code_dir']) / rel
        shutil.copyfile(staging / rel, dst)
        os.chmod(dst, 0o444)
    os.makedirs(p['c_dir'])
    shutil.copyfile(base / 'cross_stage_ledger.py', Path(p['c_dir']) / 'cross_stage_ledger.py')
    control = Path(p['control_dir'])
    (control / 'acceptance').mkdir(parents=True)
    (control / 'serial_config_v4.json').write_bytes(b'{"fake": true}\n')
    (control / 'acceptance' / 'ACCEPTANCE_x.json').write_bytes(b'{"result": "PASS"}\n')
    (control / 'train-s02-batch-0009' / 'run-1').mkdir(parents=True)
    (control / 'train-s02-batch-0009' / 'run-1' / 'BATCH_RECEIPT.json').write_bytes(b'{}\n')
    os.makedirs(os.path.dirname(p['endpoint']['path']))
    sys.path.insert(0, p['c_dir'])
    import importlib
    import cross_stage_ledger as C
    importlib.reload(C)
    rows = []
    for b in p['batches']:
        out = Path(b['output_root'])
        out.mkdir(parents=True)
        (out / '0.h5').write_bytes(os.urandom(4096))
        (out / 'provenance.jsonl').write_bytes(b'{"x": 1}\n')
        (out / 'checker_plan.json').write_bytes(b'{}\n')
        ts = C._tree_state(out)
        b['committed_tree_state'] = ts
        rp = Path(b['receipt']['path'])
        rp.parent.mkdir(parents=True, exist_ok=True)
        raw = json.dumps({'status': 'COMMITTED', 'token': b['token'], 'steps': [{'step': 'two_snapshots', 'second': ts}]}).encode()
        rp.write_bytes(raw)
        b['receipt']['sha256'] = sha(raw)
        b['committed_actual_bytes'] = ts['actual_allocated_bytes']
        rows.append({'token': b['token'], 'state': 'COMMITTED', 'task_id': b['task_id'], 'output_root': str(out.resolve()),
                     'actual_written_bytes': ts['actual_allocated_bytes']})
    rows.append({'token': '973eb53b-fake', 'state': 'HELD', 'task_id': 'old', 'output_root': '/x', 'actual_written_bytes': 1 << 30})
    p['wait_seconds'] = 120
    return root, p, rows


def stub_python(root, p, mode):
    """A stand-in interpreter for the launched tool: writes what the tool would write in supplement/."""
    control = p['control_dir']
    t6, t7 = p['batches'][0]['token'], p['batches'][1]['token']
    rec = {'schema': 'cl76-supplement-v1', 'result': 'CONSISTENT', 'batch_id': None, 'task_id': 't', 'output_root': 'o',
           'h5_sha256': 'h', 'provenance_sha256': 'p', 'tree_state_sha256': 's', 'identity_before': {'a': 1},
           'identity_after': {'a': 1}, 'expected_set_sha256': 'e', 'checks': {'c7': {'ok': True}}, 'H_vs_A': {},
           'H_vs_S': {}, 'S_minus_H': [], 'counts': {}, 'decided_at': 'now', 'rule_version': 'cl74-v0.74-rev1200-b1022060',
           'approved_contract_sha256': 'b1022060a1adb66e87be511e8bb704ac4bda384154d34aaae02ff974ccd0f005'}
    body = ['import json, os, sys, time', 'control = %r' % control, 'sup = os.path.join(control, "supplement")',
            'print(json.dumps({"event": "supplement_start", "argv": sys.argv}), flush=True)']
    for t in (t6, t7):
        r = dict(rec, token=t)
        body += ['d = os.path.join(sup, %r, "run-%%d" %% time.time_ns()); os.makedirs(d)' % t,
                 'open(os.path.join(d, "SUPPLEMENT_RUN_REPORT.json"), "xb").write(b"{}")',
                 'open(os.path.join(sup, "SUPPLEMENT_%s.json"), "xb").write(%r)' % (t, json.dumps(r).encode())]
    if mode == 'outside':
        body.append('open(os.path.join(control, "stray.txt"), "xb").write(b"x")')
    body.append('sys.exit(0)')
    script = root / 'stub_tool.py'
    script.write_text('\n'.join(body) + '\n')
    py = root / 'stubpython'
    py.write_text('#!/bin/sh\n# argv: -B -I <tool> run <cfg> <sha>\nexec /usr/bin/python3 %s "$@"\n' % script)
    os.chmod(py, 0o755)
    return str(py)


def wsl_half(scratch):
    scratch = Path(scratch)
    tpl = json.loads((scratch / 'payload_template.json').read_text())
    remote = (HERE / 'remote_stage_b_b0.py').read_bytes()
    staging = HERE.parent / 'deploy' / 'task_CL76_supplement_v1'
    base = Path(tpl.pop('_cross_stage_ledger_local_dir'))
    results = {}
    for case in 'ABCDEFG':
        root, p, rows = setup_case(case, base, tpl, staging)
        if case == 'B':
            os.makedirs(p['code_dir'])
            Path(p['code_dir'], 'old.txt').write_bytes(b'old')
        if case == 'C':
            rows.append({'token': 'active-fake', 'state': 'ACTIVE', 'task_id': 'x', 'output_root': '/y', 'actual_written_bytes': 0})
        if case == 'D':
            Path(p['batches'][1]['output_root'], 'extra.bin').write_bytes(b'z')
        if case == 'G':
            first = sorted(p['files'])[3]
            raw = bytearray(base64.b64decode(p['files'][first]['b64']))
            raw[0] ^= 1
            p['files'][first]['b64'] = base64.b64encode(bytes(raw)).decode()
        if case in ('A', 'B', 'C', 'D', 'F', 'G'):
            p['python'] = stub_python(root, p, 'outside' if case == 'F' else 'ok')
        else:
            p['python'] = '/usr/bin/python3'  # the real tool: no numpy here -> execution error
        ledger = FakeLedger(p['endpoint']['path'], rows)
        ledger.start()
        script = ('PAYLOAD_B64 = %r\n' % base64.b64encode(json.dumps(p, sort_keys=True).encode()).decode()).encode() + remote
        cp = subprocess.run(['/usr/bin/python3', '-B', '-I', '-S', '-'], input=script, capture_output=True, timeout=600)
        ledger.sock.close()
        lines = [json.loads(l) for l in cp.stdout.decode().splitlines() if l.startswith('{')]
        (scratch / ('stdout_%s.jsonl' % case)).write_bytes(cp.stdout)
        by = {}
        for l in lines:
            by.setdefault(l['kind'], l)
        code_exists = os.path.isdir(p['code_dir'])
        results[case] = {
            'exit': cp.returncode, 'kinds': [l['kind'] for l in lines], 'stderr_tail': cp.stderr.decode()[-1500:],
            'ledger_ops': ledger.ops,
            'preflight_ok': (by.get('preflight') or {}).get('ok'), 'preflight_problems': (by.get('preflight') or {}).get('problems'),
            'existing_targets': ((by.get('preflight') or {}).get('info') or {}).get('existing_targets'),
            'deploy_failed': by.get('deploy_failed'), 'deploy_verified_ok': (by.get('deploy_verified') or {}).get('ok'),
            'deploy_rows_ok': [r['ok'] for r in (by.get('deploy_verified') or {}).get('rows', [])],
            'tool_rc': (by.get('supplement_exited') or {}).get('returncode'),
            'write_scope': {k: v for k, v in (by.get('write_scope') or {}).items() if k not in ('products', 't_ns')},
            'products_unchanged': {k: (v['tree_state_unchanged'], v['listing_unchanged']) for k, v in ((by.get('write_scope') or {}).get('products') or {}).items()},
            'done': by.get('done'), 'code_dir_exists_after': code_exists,
            'code_dir_entries': sorted(os.listdir(p['code_dir'])) if code_exists else None,
            'supplement_exists_after': os.path.isdir(os.path.join(p['control_dir'], 'supplement')),
            'tool_stderr_tail': None}
        if case == 'E':
            logs = list(Path(p['control_dir'], 'supplement').rglob('tool.stderr.log'))
            results[case]['tool_stderr_tail'] = logs[0].read_text()[-800:] if logs else None
    (scratch / 'wsl_results.json').write_text(json.dumps(results, indent=1, default=str))
    print(json.dumps({k: {'exit': v['exit'], 'done': (v['done'] or {}).get('supplement')} for k, v in results.items()}))


def windows_half(scratch):
    import tempfile
    scratch = Path(scratch)
    scratch.mkdir(parents=True, exist_ok=True)
    sys.path.insert(0, str(HERE))
    import run_stage_b_b0 as RS
    m, manifest_raw, cfg, cfg_raw, files, v4, v4_files, rows = RS.local_checks()
    payload = RS.build_payload(m, cfg, cfg_raw, files, v4, v4_files)
    payload['_cross_stage_ledger_local_dir'] = '/mnt/d/Codex/2026-10-23/task-5/task_D_batch6_index_gate_native_v0_6/package/C'
    (scratch / 'payload_template.json').write_text(json.dumps(payload))
    wsl_scratch = '/mnt/' + str(scratch)[0].lower() + str(scratch)[2:].replace('\\', '/')
    wsl_self = '/mnt/' + str(Path(__file__).resolve())[0].lower() + str(Path(__file__).resolve())[2:].replace('\\', '/')
    sh = scratch / 'run_wsl.sh'
    sh.write_bytes(('/usr/bin/python3 -B %s wsl %s\n' % (wsl_self, wsl_scratch)).encode())
    cp = subprocess.run(['wsl.exe', '-d', 'Ubuntu-22.04', '--', 'bash', wsl_scratch + '/run_wsl.sh'], capture_output=True, timeout=1800)
    out = {'local_checks_rows': len(rows), 'local_checks_all_ok': all(r['ok'] for r in rows), 'wsl_exit': cp.returncode,
           'wsl_stdout_tail': cp.stdout.decode('utf-8', 'replace')[-2000:], 'wsl_stderr_tail': cp.stderr.decode('utf-8', 'replace')[-2000:]}
    res = json.loads((scratch / 'wsl_results.json').read_text())
    out['cases'] = res
    # runner half on case A's stdout: unpack + local register into temporary paths
    rows_a = [json.loads(l) for l in (scratch / 'stdout_A.jsonl').read_text(encoding='utf-8').splitlines() if l.startswith('{')]
    tmp = Path(tempfile.mkdtemp(prefix='cl81b0_unpack_', dir=str(scratch)))
    unpacked = RS.unpack(rows_a, tmp / 'supplement')
    reg = tmp / 'SUPPLEMENT_LEDGER.jsonl'
    tokens = [b['token'] for b in payload['batches']]
    first = RS.register(tmp / 'supplement', tokens, reg)
    second = RS.register(tmp / 'supplement', tokens, reg)
    out['runner_unpack'] = [u['local'] and Path(u['local']).relative_to(tmp).as_posix() for u in unpacked]
    out['runner_register_first'] = first
    out['runner_register_second'] = second
    out['register_lines'] = len(reg.read_text(encoding='utf-8').splitlines())
    out['real_register_exists'] = RS.LOCAL_REGISTER.exists()
    return out


if __name__ == '__main__':
    if sys.argv[1] == 'wsl':
        wsl_half(sys.argv[2])
    else:
        print(json.dumps(windows_half(sys.argv[2]), indent=1, ensure_ascii=False, default=str))
