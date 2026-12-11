"""Render locally. Run on 118 only after a separate digest-bound authorization."""

import base64
import csv
import hashlib
import io
import json
import os
import signal
import stat
import subprocess
import time
from pathlib import Path


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write_new(path, data):
    with path.open('xb') as file:
        file.write(data)


def encode(value):
    return (json.dumps(value, sort_keys=True, indent=2) + '\n').encode()


def smi(fields, kind):
    text = subprocess.check_output(['nvidia-smi', '--query-' + kind + '=' + fields, '--format=csv,noheader,nounits'],
                                   text=True, timeout=8)
    return [[col.strip() for col in row] for row in csv.reader(io.StringIO(text))]


def run(packet, layout_source):
    if os.uname().nodename != 'newslab-118-server':
        raise ValueError('Wrong target host')
    subprocess.run(['nvidia-smi'], check=True, timeout=10)
    layout = {'__name__': 'gpu_boundary_v2_layout'}
    exec(compile(layout_source, 'gpu_boundary_v2_layout.py', 'exec'), layout)
    task, replica = Path(layout['TASK']), Path(layout['REPLICA'])
    uuid, pci = layout['GPU_UUID'], layout['GPU_PCI']
    if any(os.path.lexists(root) or root.parent.resolve(strict=True) != root.parent for root in (task, replica)):
        raise ValueError('A fresh write root is occupied or resolves elsewhere')
    for path, digest in packet['existing_sources'].items():
        if sha(Path(path).read_bytes()) != digest:
            raise ValueError('An existing launch source differs: ' + path)
    gpu = smi('uuid,pci.bus_id,minor_number', 'gpu')
    if [row for row in gpu if row[0] == uuid] != [[uuid, pci, '1']]:
        raise ValueError('The assigned UUID/PCI/minor tuple differs')
    if any(row[0] == uuid for row in smi('gpu_uuid,pid', 'compute-apps')):
        raise ValueError('The assigned GPU already has a compute process')
    for tool in ('/usr/bin/bwrap', '/usr/bin/strace'):
        info = Path(tool).stat()
        if not stat.S_ISREG(info.st_mode) or info.st_mode & (stat.S_ISUID | stat.S_ISGID):
            raise ValueError('Target tooling is missing or would elevate privileges: ' + tool)
        if 'security.capability' in os.listxattr(tool):
            raise ValueError('Tool has file capabilities: ' + tool)
    majors = [int(row.split()[0]) for row in Path('/proc/devices').read_text().splitlines()
              if len(row.split()) == 2 and row.split()[1] == 'nvidia-uvm']
    if len(majors) != 1:
        raise ValueError('Cannot establish the running driver UVM major')
    devices = [layout['device_identity'](path, Path(path).lstat(), majors[0])
               for path in sorted(layout['DEVICES'])]
    defaults = smi('uuid,persistence_mode,power.limit,clocks.applications.graphics,clocks.applications.memory', 'gpu')
    config_sha = packet['files']['config.json']['sha256']
    command = layout['command'](packet['environment'], config_sha, {row['path'] for row in devices})
    files = {}
    for name, item in packet['files'].items():
        data = base64.b64decode(item['base64'], validate=True)
        if Path(name).name != name or sha(data) != item['sha256']:
            raise ValueError('Packet bytes or path differ')
        files[name] = data
    if files['gpu_boundary_v2_layout.py'] != layout_source.encode():
        raise ValueError('Rendered and staged layout differ')
    task.mkdir(mode=0o700)
    replica.mkdir(mode=0o700)
    for name in ('code', 'control', 'private_shm', 'runs'):
        (task / name).mkdir(mode=0o700)
    for item in sorted(set(layout['ENVIRONMENT'].values())):
        Path(item).mkdir(mode=0o700, parents=True)
    for name, data in files.items():
        write_new((task / 'code' if name.endswith('.py') else task) / name, data)
    sources = dict(packet['existing_sources'])
    sources.update({str(task / 'code' / name): sha(value) for name, value in files.items() if name.endswith('.py')})
    policy = {'environment': packet['environment'], 'observed_devices': devices, 'uvm_major': majors[0],
              'host_namespaces': {name: os.readlink('/proc/self/ns/' + name) for name in ('pid', 'ipc', 'mnt')},
              'sources': sources, 'argv': command, 'before_gpu_settings': defaults,
              'runtime_binaries': {p: sha(Path(p).read_bytes()) for p in ('/usr/bin/bwrap', '/usr/bin/strace')}}
    write_new(task / 'policy.json', encode(policy))

    child = None
    samples, interruptions = [], []
    deadline = time.monotonic() + 400

    def terminate(kind):
        if child is not None and child.poll() is None:
            os.killpg(child.pid, kind)

    def interrupt(kind, frame):
        interruptions.append(kind)
        raise InterruptedError('Attended validation interrupted')

    for kind in (signal.SIGHUP, signal.SIGINT, signal.SIGTERM):
        signal.signal(kind, interrupt)
    problem = None
    try:
        with (task / 'control/stdout.txt').open('xb') as output:
            child = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=output,
                                     stderr=subprocess.STDOUT, start_new_session=True, close_fds=True)
            while child.poll() is None:
                if time.monotonic() >= deadline:
                    raise TimeoutError('Bounded smoke exceeded 400 seconds')
                owned = []
                for gpu_uuid, pid_text in smi('gpu_uuid,pid', 'compute-apps'):
                    pid = int(pid_text)
                    try:
                        if os.getpgid(pid) == child.pid:
                            owned.append([gpu_uuid, pid])
                    except ProcessLookupError:
                        continue
                samples.append(owned)
                if any(gpu_uuid != uuid for gpu_uuid, _ in owned):
                    raise RuntimeError('Observed owned compute on a different GPU')
                print('CL829_V2_ATTACHED', len(samples), owned, flush=True)
                try:
                    child.wait(timeout=2)
                except subprocess.TimeoutExpired:
                    pass
    except BaseException as error:
        problem = repr(error)
    finally:
        for kind in (signal.SIGHUP, signal.SIGINT, signal.SIGTERM):
            signal.signal(kind, signal.SIG_IGN)
        if child is not None and child.poll() is None:
            terminate(signal.SIGTERM)
            try:
                child.wait(timeout=20)
            except subprocess.TimeoutExpired:
                terminate(signal.SIGKILL)
                child.wait(timeout=10)
    status = child.returncode if child is not None else None
    after = smi('uuid,persistence_mode,power.limit,clocks.applications.graphics,clocks.applications.memory', 'gpu')
    pids_seen = {pid for sample in samples for _, pid in sample}
    remaining = [row for row in smi('gpu_uuid,pid', 'compute-apps') if int(row[1]) in pids_seen]
    ipc_remaining = sorted(path.name for path in (task / 'private_shm').iterdir())
    trace = task / 'control/trace.txt'
    stdout = task / 'control/stdout.txt'
    accepted_to_audit = (status == 0 and problem is None and not interruptions and pids_seen and
                         not remaining and not ipc_remaining and defaults == after and trace.is_file())
    receipt = {'status': status, 'issue': problem, 'signals': interruptions, 'samples': samples,
               'remaining_sampled_own_gpu_processes': remaining, 'own_ipc_entries_left': ipc_remaining,
               'card_settings_after': after, 'settings_equal': defaults == after,
               'trace_sha256': sha(trace.read_bytes()) if trace.is_file() else None,
               'stdout_sha256': sha(stdout.read_bytes()) if stdout.is_file() else None,
               'configuration_sha256': config_sha, 'policy_sha256': sha((task / 'policy.json').read_bytes()),
               'ready_for_offline_scope_audit': bool(accepted_to_audit)}
    write_new(task / 'control/exit.json', encode(receipt))
    print('CL829_V2_EXIT', json.dumps(receipt, sort_keys=True), flush=True)
    if not accepted_to_audit:
        raise RuntimeError('Target validation requires first-failure disposition')
