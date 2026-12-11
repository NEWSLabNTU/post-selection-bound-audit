"""The SUPP_EXPECT shell's product dir is read-only: the real supervisor.py v2 (4c741ed7, the deployment-set copy)
under unshare + Landlock in local WSL Ubuntu 22.04 (not the server), with the shell section that
supplement_committed.supp_plan builds (ACCEPT_EXPECT shell of serial_driver v4, role/receipt renamed; only writable
dir = control/supplement/<token>/run-*).  The worker tries six writes into the product dir (create, append, truncate,
mkdir, rename, unlink), then reads the product and writes into the run dir.  systemd-run is absent in WSL, so the
scope wrapper is not part of this test (it sets cgroup limits, not the write domain).  Same method as the v0.75
stage A test test_accept_shell_landlock_wsl.py.  Run with python -B."""
import json
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
DEPLOY = HERE.parent / 'deploy' / 'task_CL76_supplement_v1'
WSL = ['wsl.exe', '-d', 'Ubuntu-22.04', '--']
T = '/var/tmp/cl76_landlock'  # outside /tmp: the supervisor mounts a private tmpfs on /tmp
TOKEN = 'c8f9bda2e52743e59083faea2f10922b'
sys.path.insert(0, str(DEPLOY))
import serial_driver as S  # noqa: E402
import supplement_committed as SC  # noqa: E402

WORKER = r'''
import hashlib, json, os, sys
prod, run = os.environ["T_PRODUCT"], os.environ["T_RUN"]
res = {}
for label, fn in (("create_in_product", lambda: open(prod + "/new.json", "x").close()),
                  ("append_product_file", lambda: open(prod + "/0.h5", "ab").write(b"x")),
                  ("truncate_product_file", lambda: open(prod + "/0.h5", "r+b").truncate(1)),
                  ("mkdir_in_product", lambda: os.mkdir(prod + "/sub")),
                  ("rename_in_product", lambda: os.rename(prod + "/0.h5", prod + "/1.h5")),
                  ("unlink_in_product", lambda: os.unlink(prod + "/provenance.jsonl"))):
    try:
        fn()
        res[label] = "ALLOWED"
    except Exception as exc:
        res[label] = type(exc).__name__
res["read_product"] = hashlib.sha256(open(prod + "/0.h5", "rb").read()).hexdigest()
with open(run + "/expected_set.json", "x") as h:
    h.write("{}")
res["write_run_dir"] = "OK"
try:
    open(os.path.dirname(run) + "/sibling.json", "x").close()
    res["write_outside_run_dir"] = "ALLOWED"
except Exception as exc:
    res["write_outside_run_dir"] = type(exc).__name__
print(json.dumps(res))
'''


def wsl(cmd, stdin=None):
    return subprocess.run(WSL + ['bash', '-c', cmd], input=stdin, capture_output=True, text=True, timeout=300)


def main():
    run = T + '/control/supplement/%s/run-1' % TOKEN
    prod = T + '/product'
    bcfg = {'tmpfs_bytes': 64 << 20, 'rlimit_as_bytes': 16 << 30, 'wall_seconds': 120, 'batch_id': 'train-s02-batch-0006',
            'python': '/usr/bin/python3', 'code_dir': T, 'code_sha256': {n: 'x' for n in ('dev_filter_confirm.py', 'v4_rules.py', 'expected_set.py')},
            'unitraj_root': '/u', 'unitraj_source_sha256': {}, 'e_dir': '/e', 'e_sha256': {'run_dynamic_autobot_sample.py': 'w'},
            'metadrive_sha256': 'm', 'checker_timeout_seconds': 60, 'scene_manifest': {}, 'dataset_mapping': {},
            'a_targets': {}, 'identity_binding': {}, 'scenario_root': '/s', 'output_root': prod}
    plan, _ = SC.supp_plan(bcfg, run, 36118081536)
    shell = plan['shell']
    assert shell['writable_dirs'] == [run] and shell['product_dir'] == run and shell['receipt_name'] == SC.RECEIPT
    assert shell['rlimit_fsize_bytes'] == 36118081536 and plan['role'] == 'SUPP_EXPECT'
    shell['worker_argv'] = ['/usr/bin/python3', '-B', '-I', T + '/worker.py', T + '/control/plan_supp_expect.json']
    shell['worker_env'] = {'T_PRODUCT': prod, 'T_RUN': run}
    setup = ('rm -rf {t} && mkdir -p {run} {prod} && printf h5bytes > {prod}/0.h5 && printf prov > {prod}/provenance.jsonl '
             '&& cp "/mnt/d/Codex/2026-10-23/task-5/cl76_supplement_6_7/deploy/task_CL76_supplement_v1/supervisor.py" {t}/supervisor.py'
             ).format(t=T, run=run, prod=prod)
    cp = wsl(setup)
    assert cp.returncode == 0, cp.stderr
    wsl('cat > %s/worker.py' % T, stdin=WORKER)
    wsl('cat > %s/control/plan_supp_expect.json' % T, stdin=json.dumps({k: v for k, v in plan.items() if k != 'expect'}))
    before = wsl('cd %s && ls -la --time-style=+%%s . && sha256sum 0.h5 provenance.jsonl' % prod).stdout
    cp = wsl('cd /tmp && unshare --user --map-root-user --mount --pid --fork --mount-proc -- '
             'python3 -B -I {t}/supervisor.py {t}/control/plan_supp_expect.json'.format(t=T))
    after = wsl('cd %s && ls -la --time-style=+%%s . && sha256sum 0.h5 provenance.jsonl' % prod).stdout
    rows = [json.loads(l) for l in cp.stdout.splitlines() if l.startswith('{')]
    exit_row = next(r for r in rows if r.get('kind') == 'supervisor_exit')
    receipt = json.loads(wsl('cat %s/%s' % (run, SC.RECEIPT)).stdout)
    worker = json.loads(receipt['worker_stdout']['tail'].strip().splitlines()[-1])
    denied = {k: v for k, v in worker.items() if k not in ('read_product', 'write_run_dir', 'write_outside_run_dir')}
    assert len(denied) == 6 and all(v == 'PermissionError' for v in denied.values()), denied
    assert worker['write_run_dir'] == 'OK' and worker['write_outside_run_dir'] == 'PermissionError', worker
    assert before == after and exit_row['status'] == 'WORKER_EXIT_0'
    out = {'status': 'PASS', 'landlock_abi': receipt['landlock']['abi'],
           'writable_rules': [r['path'] for r in receipt['landlock']['rules']], 'product_write_attempts': denied,
           'read_product_ok': len(worker['read_product']) == 64, 'run_dir_write': worker['write_run_dir'],
           'write_beside_run_dir': worker['write_outside_run_dir'], 'product_unchanged': before == after,
           'receipt_in_run_dir': SC.RECEIPT, 'kernel': wsl('uname -r').stdout.strip(),
           'supervisor_sha256': S.sha_file(DEPLOY / 'supervisor.py')}
    wsl('rm -rf %s' % T)
    print(json.dumps(out, indent=1, sort_keys=True))


if __name__ == '__main__':
    main()
