"""CL268 stage 2: local watch of the detached run (read-only ssh/s3_status.sh every 4 min) until run.done or a
ckptcheck/run rc appears.  Log: records/RUN_WATCH_CL268S2.log.  Exit 0 when done, 11 after 12 h."""
import datetime, os, pathlib, re, subprocess, sys, time

HERE = pathlib.Path(__file__).resolve().parent
SSH_LOG = r'D:\Codex\2026-10-23\task-5\cl131_post_seed2_tools\phase_b\ssh_log.py'
LOG = HERE / 'records' / 'RUN_WATCH_CL268S2.log'
ENV = dict(os.environ, PYTHONIOENCODING='utf-8')
t0 = time.time()
while True:
    try:
        p = subprocess.run([sys.executable, SSH_LOG, '10.4.42.241', '--script', str(HERE / 'ssh' / 's3_status.sh'),
                            '--timeout', '120'], capture_output=True, timeout=300, env=ENV, stdin=subprocess.DEVNULL)
        out = p.stdout.decode('utf-8', 'replace').replace('\r', '')
    except Exception as exc:
        out = 'local %s: %s\n' % (type(exc).__name__, exc)
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write('##### local %s\n%s\n' % (datetime.datetime.now().astimezone().isoformat(timespec='seconds'), out))
    if re.search(r'^run\.done: ', out, re.M) or re.search(r'^ckptcheck\.rc: [^0]', out, re.M):
        sys.exit(0)
    if time.time() - t0 > 12 * 3600:
        sys.exit(11)
    time.sleep(240)
