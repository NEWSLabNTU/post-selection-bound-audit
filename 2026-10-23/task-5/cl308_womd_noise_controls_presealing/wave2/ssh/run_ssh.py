"""CL308: run one logged SSH call (ssh_log.py) and record local UTC before/after with fractions.

usage: python run_ssh.py SCRIPT [--timeout S]
Writes wave1/records/ssh_calls.jsonl (one line per call: script, sha256, local UTC before/after, ssh_log number, rc).
"""
import datetime
import hashlib
import json
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
SSH_LOG = pathlib.Path(r'D:\Codex\2026-10-23\task-5\cl131_post_seed2_tools\phase_b\ssh_log.py')
REC = HERE.parent / 'records' / 'ssh_calls.jsonl'


def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='microseconds')


def main():
    script = pathlib.Path(sys.argv[1])
    timeout = sys.argv[sys.argv.index('--timeout') + 1] if '--timeout' in sys.argv else '3600'
    data = script.read_bytes()
    before = utc()
    p = subprocess.run([sys.executable, str(SSH_LOG), '10.4.42.241', '--script', str(script), '--timeout', timeout],
                       capture_output=True)
    after = utc()
    out = p.stdout.decode('utf-8', 'replace')
    m = re.search(r'\[ssh_log\] #(\d+) host=\S+ rc=(\S+)', out)
    rec = {'script': script.name, 'script_sha256': hashlib.sha256(data).hexdigest(), 'local_utc_before': before,
           'local_utc_after': after, 'ssh_log_n': int(m.group(1)) if m else None, 'rc': m.group(2) if m else None}
    with open(REC, 'a', encoding='utf-8') as f:
        f.write(json.dumps(rec) + '\n')
    sys.stdout.buffer.write(p.stdout); sys.stdout.flush()
    sys.stderr.write(p.stderr.decode('utf-8', 'replace')[-3000:])
    print('[run_ssh] before %s after %s' % (before, after))


if __name__ == '__main__':
    main()
