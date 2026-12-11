"""Local rehearsal of the CL v0.72 deploy + launch (no network, no server).

The v0.72 template is localized to a temp root (python = this interpreter, c_dir = a copy of the real
cross_stage_ledger.py), bound with fake preflight SHAs by finalize_config, and remote_launch.py is run exactly as on
the server (python -B -I -S -, payload from run_launch.build_payload).  Checks: refusal when nothing may exist is not
triggered; 9 code files + 3 inputs deployed with matching SHAs and mode read-only; the bound config written; the
driver's own `launch` subcommand started `run` with the bound config SHA and logs in the control dir; the driver
reached driver_start (its code SHA check passed) -- on this host it then stops at the ledger socket, as expected.
A second run must refuse (exit 3) without touching anything."""
import base64
import hashlib
import json
import shutil
import stat
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
L72 = HERE.parent
ROOT = L72.parent
C_DIR = Path(r'D:\Codex\2026-10-23\task-5\task_D_batch6_index_gate_native_v0_6\package\C')
sys.path[:0] = [str(L72 / 'evidence/launch'), str(ROOT), str(ROOT / 'config')]
import run_launch as RL  # noqa: E402
import finalize_config  # noqa: E402
import serial_driver as S  # noqa: E402

SERVER_P = '/mnt/disk1/thsxw/unitraj_av2_v1'


def sha(b): return hashlib.sha256(b).hexdigest()


def localize(node, root):
    if isinstance(node, dict):
        return {k: localize(v, root) for k, v in node.items()}
    if isinstance(node, list):
        return [localize(v, root) for v in node]
    if isinstance(node, str) and node.startswith(SERVER_P):
        return root + node[len(SERVER_P):]
    return node


def rmtree_ro(path):
    def onerror(func, p, exc):
        Path(p).chmod(stat.S_IWRITE)
        func(p)
    shutil.rmtree(path, onerror=onerror)


def main():
    out = {}
    tmp = Path(tempfile.mkdtemp(prefix='cl72_launch_')).resolve()
    try:
        root = (tmp / 'P').as_posix()
        template = localize(json.loads((L72 / 'SERIAL_CONFIG_TEMPLATE_v0_72.json').read_bytes()), root)
        template['python'] = Path(sys.executable).as_posix()
        (tmp / 'P/runtime').mkdir(parents=True)
        (tmp / 'P/code').mkdir(parents=True)
        (tmp / 'P/data/h5').mkdir(parents=True)
        cdir = Path(template['c_dir'])
        cdir.mkdir(parents=True)
        shutil.copy(C_DIR / 'cross_stage_ledger.py', cdir / 'cross_stage_ledger.py')
        pre = {'file_sha256': {e['sample']['file_list']['path']: sha(e['batch_id'].encode()) for e in template['sequence'] if e['sample']}}
        cfg = finalize_config.finalize(template, pre)
        cfg_raw = json.dumps(cfg, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
        payload = RL.build_payload(cfg_raw)
        assert len(payload['code_files']) == 9 and len(payload['inputs']) == 3
        script = RL.script_for(payload).encode('utf-8')
        cp = subprocess.run([sys.executable, '-B', '-I', '-S', '-'], input=script, capture_output=True, timeout=300)
        rows = [json.loads(l) for l in cp.stdout.decode().splitlines() if l.startswith('{')]
        kinds = [r['kind'] for r in rows]
        assert cp.returncode == 0 and kinds[0] == 'nvidia_smi' and kinds[-1] == 'done', (kinds, cp.stderr[-3000:])
        assert 'refused' not in kinds and 'deploy_failed' not in kinds
        deployed = next(r for r in rows if r['kind'] == 'code_deployed')['files']
        assert len(deployed) == 12
        for f in deployed:
            p = Path(f['path'])
            assert sha(p.read_bytes()) == f['sha256'] and not (p.stat().st_mode & stat.S_IWRITE)
        conf = next(r for r in rows if r['kind'] == 'config_written')
        assert conf['sha256'] == sha(cfg_raw) and Path(conf['path']).read_bytes() == cfg_raw
        launch = next(r for r in rows if r['kind'] == 'launch_command')
        info = json.loads([l for l in launch['stdout'].splitlines() if l.startswith('{')][-1])
        assert launch['returncode'] == 0 and info['event'] == 'driver_launched'
        assert info['argv'][-5:] == ['run', conf['path'], sha(cfg_raw), RL.START, RL.THROUGH]
        started = next(r for r in rows if r['kind'] == 'driver_started')
        control = Path(cfg['control_dir'])
        log = None
        for _ in range(60):  # the detached driver writes its first line shortly after start
            logs = sorted(control.glob('driver-*.stdout.log'))
            text = logs[0].read_text(encoding='utf-8', errors='replace') if logs else ''
            if '"driver_start"' in text:
                log = text
                break
            time.sleep(0.5)
        assert log is not None, 'driver never reached driver_start'
        first = json.loads(log.splitlines()[0])
        assert first['event'] == 'driver_start' and first['config_sha256'] == sha(cfg_raw)
        assert first['driver_version'] == 'cl63-serial-v3' and first['start'] == RL.START and first['through'] == RL.THROUGH
        for _ in range(60):  # let the detached rehearsal driver finish (it stops at the ledger socket on this host)
            err = sorted(control.glob('driver-*.stderr.log'))
            if err and err[0].stat().st_size:
                break
            time.sleep(0.5)
        err_text = err[0].read_text(encoding='utf-8', errors='replace') if err else ''
        out['deploy_and_launch'] = {'returncode': cp.returncode, 'stderr_bytes': len(cp.stderr), 'kinds': kinds,
                                    'deployed_files': len(deployed), 'config_sha256': conf['sha256'],
                                    'launch_argv_tail': info['argv'][-5:-3] + ['<sha>', RL.START, RL.THROUGH],
                                    'driver_start_logged': True, 'stat_on_this_host': started['stat'],
                                    'driver_stopped_at_ledger_socket_here': err_text.strip().splitlines()[-1:] if err_text else None}
        before = sorted(p.as_posix() for p in tmp.rglob('*'))
        cp2 = subprocess.run([sys.executable, '-B', '-I', '-S', '-'], input=script, capture_output=True, timeout=300)
        rows2 = [json.loads(l) for l in cp2.stdout.decode().splitlines() if l.startswith('{')]
        assert cp2.returncode == 3 and rows2[-1]['kind'] == 'refused'
        assert sorted(p.as_posix() for p in tmp.rglob('*')) == before
        out['second_run_refused'] = {'returncode': cp2.returncode, 'paths': rows2[-1]['paths'][:2], 'nothing_changed': True}
    finally:
        time.sleep(1)
        rmtree_ro(tmp)
    out['status'] = 'PASS'
    print(json.dumps(out, indent=1, sort_keys=True, default=str))


if __name__ == '__main__':
    main()
