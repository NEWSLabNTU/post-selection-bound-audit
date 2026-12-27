"""Research 11, CL1329. Logged commands on 118 for the approved synthetic K6 timing.
Same pinned host key and key file as cl820_labdrive_loader/exec/transport.py (imported,
not copied). Synthetic data only, single CPU process, no study file, no GPU.
Usage: python -B ssh118.py <record name> <script file> [--timeout seconds] [--put local=remote ...]
The script is sent on stdin to `bash -s`. Each --put sends one local file as hex inside
the same request before the script runs. Records go to ./records/<record name>.*
"""
import argparse, hashlib, importlib.util, json, subprocess, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parent.parent
RECORDS = HERE / 'records'


def now():
    return datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument('name')
    cli.add_argument('script')
    cli.add_argument('--timeout', type=int, default=120)
    cli.add_argument('--put', action='append', default=[])
    a = cli.parse_args()
    spec = importlib.util.spec_from_file_location('transport', T5 / 'cl820_labdrive_loader/exec/transport.py')
    transport = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(transport)
    body = b'set -eu\numask 077\n'
    sent = []
    for item in a.put:
        local, remote = item.split('=', 1)
        raw = Path(local).read_bytes()
        sent.append(dict(local=local, remote=remote, bytes=len(raw), sha256=sha(raw)))
        body += ("mkdir -p \"$(dirname '%s')\"\n/usr/bin/python3 -c \"import sys;open(sys.argv[1],'xb').write(bytes.fromhex(sys.stdin.read()))\" '%s' <<'HEX'\n"
                 % (remote, remote)).encode() + raw.hex().encode() + b'\nHEX\n'
        body += ("test \"$(sha256sum '%s' | cut -d' ' -f1)\" = %s\n" % (remote, sha(raw))).encode()
    script = Path(a.script).read_bytes().replace(b'\r\n', b'\n')
    body += script
    RECORDS.mkdir(exist_ok=True)
    meta = RECORDS / (a.name + '.json')
    with meta.open('x', encoding='utf-8') as f:
        start = now()
        run = subprocess.run(transport.ssh('118', ['bash', '-s']), input=body, capture_output=True, timeout=a.timeout)
        (RECORDS / (a.name + '.out')).open('xb').write(run.stdout)
        (RECORDS / (a.name + '.err')).open('xb').write(run.stderr)
        json.dump(dict(name=a.name, host='118', start=start, end=now(), rc=run.returncode, script=a.script,
                       script_sha256=sha(script), request_sha256=sha(body), put=sent,
                       stdout_sha256=sha(run.stdout), stderr_sha256=sha(run.stderr)), f, indent=1)
    sys.stdout.write(run.stdout.decode('utf-8', 'backslashreplace'))
    sys.stdout.write(run.stderr.decode('utf-8', 'backslashreplace'))
    print('[ssh118] %s rc=%d' % (a.name, run.returncode))
    return run.returncode


if __name__ == '__main__':
    sys.exit(main())
