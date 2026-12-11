"""The acceptance shell's product dir is read-only (contract revision §4.4), proven with the real supervisor.py v2
(4c741ed7, unchanged) under unshare + Landlock in local WSL Ubuntu 22.04 (kernel Landlock), not on the server.
The shell section is the one serial_driver.py v4 builds for ACCEPT_EXPECT / ACCEPT_VERIFY (shell_section with the
acceptance folder as the only writable dir).  systemd-run is absent in WSL, so the scope wrapper is not part of
this test (it changes cgroup limits, not the write domain).  The worker tries to create, append to and truncate
product files and to create a file in the product dir, then reads the product and writes into the acceptance
folder.  Expected: every product write PermissionError, product listing and bytes unchanged, read and acceptance-
folder write succeed, supervisor receipt written into the acceptance folder."""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
V4 = HERE.parent
SUP = Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage1r2\code\supervisor.py')
WSL = ['wsl.exe', '-d', 'Ubuntu-22.04', '--']
T = '/var/tmp/cl75_landlock'  # outside /tmp: the supervisor mounts a private tmpfs on /tmp
sys.path.insert(0, str(V4))
import serial_driver as S  # noqa: E402

WORKER = r'''
import hashlib, json, os, sys
p = json.loads(open(sys.argv[1]).read())
prod, acc = os.environ["T_PRODUCT"], os.environ["T_ACC"]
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
with open(acc + "/expected_set.json", "x") as h:
    h.write("{}")
res["write_acceptance"] = "OK"
print(json.dumps(res))
'''


def wsl(cmd, stdin=None):
    return subprocess.run(WSL + ['bash', '-c', cmd], input=stdin, capture_output=True, text=True, timeout=300)


def main():
    acc = T + '/control/acceptance/tok/run-1'
    prod = T + '/product'
    bcfg = {'tmpfs_bytes': 64 << 20, 'rlimit_as_bytes': 16 << 30, 'wall_seconds': 120}
    shell = S.shell_section(bcfg, 29266132992, acc, 'ACCEPT_EXPECT')
    assert shell['writable_dirs'] == [acc] and shell['product_dir'] == acc
    shell['worker_argv'] = ['/usr/bin/python3', '-B', '-I', T + '/worker.py', T + '/control/plan_accept_expect.json']
    shell['worker_env'] = {'T_PRODUCT': prod, 'T_ACC': acc}
    plan = {'schema': 'cl75-expect-plan-v1', 'batch_id': 'train-s02-batch-0008', 'role': 'ACCEPT_EXPECT', 'shell': shell}
    setup = ('rm -rf {t} && mkdir -p {acc} {prod} && printf h5bytes > {prod}/0.h5 && printf prov > {prod}/provenance.jsonl '
             '&& cp "/mnt/d/Codex/2026-10-23/task-5/cl61_h5_contract/stage1r2/code/supervisor.py" {t}/supervisor.py').format(t=T, acc=acc, prod=prod)
    cp = wsl(setup)
    assert cp.returncode == 0, cp.stderr
    wsl('cat > %s/worker.py' % T, stdin=WORKER)
    wsl('cat > %s/control/plan_accept_expect.json' % T, stdin=json.dumps(plan))
    before = wsl('cd %s && ls -la --time-style=+%%s . && sha256sum 0.h5 provenance.jsonl' % prod).stdout
    cp = wsl('cd /tmp && unshare --user --map-root-user --mount --pid --fork --mount-proc -- '
             'python3 -B -I {t}/supervisor.py {t}/control/plan_accept_expect.json'.format(t=T))
    after = wsl('cd %s && ls -la --time-style=+%%s . && sha256sum 0.h5 provenance.jsonl' % prod).stdout
    rows = [json.loads(l) for l in cp.stdout.splitlines() if l.startswith('{')]
    exit_row = next(r for r in rows if r.get('kind') == 'supervisor_exit')
    receipt = json.loads(wsl('cat %s/%s' % (acc, S.RECEIPT_NAME['ACCEPT_EXPECT'])).stdout)
    worker = json.loads(receipt['worker_stdout']['tail'].strip().splitlines()[-1])
    denied = {k: v for k, v in worker.items() if k not in ('read_product', 'write_acceptance')}
    assert len(denied) == 6 and all(v == 'PermissionError' for v in denied.values()), denied
    assert worker['write_acceptance'] == 'OK' and before == after, (worker, before, after)
    assert exit_row['status'] == 'WORKER_EXIT_0' and receipt['landlock']['rules'][2]['path'] == acc
    out = {'status': 'PASS', 'landlock_abi': receipt['landlock']['abi'],
           'writable_rules': [r['path'] for r in receipt['landlock']['rules']], 'product_write_attempts': denied,
           'read_product_ok': len(worker['read_product']) == 64, 'acceptance_write': worker['write_acceptance'],
           'product_unchanged': before == after, 'receipt_in_acceptance_dir': True,
           'kernel': wsl('uname -r').stdout.strip(), 'supervisor_sha256': S.sha_file(SUP)}
    wsl('rm -rf %s' % T)
    print(json.dumps(out, indent=1, sort_keys=True))


if __name__ == '__main__':
    main()
