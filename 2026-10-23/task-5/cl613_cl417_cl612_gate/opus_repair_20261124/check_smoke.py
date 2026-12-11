"""Run as PID 1 in a private WSL user/mount/PID/network namespace, never standalone on a host."""
import importlib.util
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time


def run(source, case):
    if os.getpid() != 1 or os.getuid() != 0 or Path('/proc/1/comm').read_text().strip() != 'python3':
        raise RuntimeError('requires separate PID and user namespaces')
    # Ensure that even the absolute production /home path is a disposable tmpfs.
    subprocess.run(['mount', '--make-rprivate', '/'], check=True)
    subprocess.run(['mount', '-t', 'tmpfs', 'tmpfs', '/home'], check=True)
    signal.signal(signal.SIGTERM, signal.SIG_DFL)
    root = Path('/home/thsxw/cl417_exposure')
    watch = root / 'ctl/watch5'
    watch.mkdir(parents=True)
    (watch / 'SCRIPT_SHA256.json').write_text('{}')
    sys.argv[:] = [str(source), str(watch)]
    spec = importlib.util.spec_from_file_location('candidate', source)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    calls, children, signalled = [], [], []
    fake_time = 0
    def sleep(seconds):
        nonlocal fake_time
        fake_time += seconds
        time.sleep(.01)
        for proc in children:
            proc.poll()
    class Clock:
        strftime = staticmethod(time.strftime)
        time = staticmethod(lambda: fake_time)
    Clock.sleep = staticmethod(sleep)
    mod.time = Clock
    mod.wait_card = lambda exclude: mod.BUS
    original_kill = os.kill
    def checked_signal(pid, sig):
        child = next((p for p in children if p.pid == pid), None)
        if child is None:
            raise RuntimeError('nonfixture signal')
        signalled.append(child.args[-1].split('/')[-1])
        original_kill(pid, sig)
    mod.os.kill = checked_signal
    deploy = root / 'smoke/my_r3_b2/code'
    runtime = deploy.parent / 'runtime'
    rid = mod.run_ids('my')[0]
    def spawn(rundir, runid):
        calls.append(runid)
        if runid != rid:
            return 'fixture-formal', []
        (deploy / 'job').mkdir(parents=True)
        runtime.mkdir()
        for role in ('job_formal_local.py', 'train_entry.py'):
            children.append(subprocess.Popen(['/usr/bin/python3', '-c', 'import time; time.sleep(120)', str(deploy / role)]))
        if case == 'receipt':
            raise OSError('injected post-detach receipt write failure')
        (deploy / 'job/job.out').write_text(json.dumps(dict(section='gpu_sample',state='read',used_mib=16385 if case=='peak' else 16384))+'\n')
        (runtime / 'step_log_rank0.jsonl').write_text('{}\n' * (63 if case=='timeout' else 64))
        return str(children[0].pid), []
    mod.run_start = spawn
    exc = None
    try:
        mod.do_arm('my', lambda: set())
    except OSError as err:
        exc = str(err)
    live = [p.args[-1].split('/')[-1] for p in children if p.poll() is None]
    print(json.dumps(dict(case=case, calls=calls, signalled=signalled, live=live, phase=mod.STATE['my']['phase'], reason=mod.STATE['my'].get('why'), virtual_seconds=fake_time, exception=exc)), flush=True)
    # PID namespace teardown also contains failures; reap only the two children created above.
    for proc in children:
        if proc.poll() is None:
            original_kill(proc.pid, signal.SIGKILL)
        proc.wait()
    if case == 'receipt':
        return int(not (exc and live and len(calls)==1))
    proper_stop = signalled == ['train_entry.py', 'job_formal_local.py'] and not live
    proper_phase = mod.STATE['my']['phase'] == ('launched' if case=='pass' else 'held')
    return int(not (proper_stop and proper_phase and len(calls)==(2 if case=='pass' else 1)))


if __name__ == '__main__':
    sys.exit(run(Path(sys.argv[1]).resolve(), sys.argv[2]))
