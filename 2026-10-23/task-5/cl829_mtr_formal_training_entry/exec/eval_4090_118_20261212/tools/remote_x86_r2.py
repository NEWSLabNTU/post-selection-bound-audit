"""Run one saved script on 133 / 139 / 241 / 118 and keep the record (pattern of cl993 remote133.py).
usage: python -B remote_x86.py HOST SCRIPT RECORD_NAME [--timeout S]
HOST is one of 10.4.42.133, 10.4.42.139, 10.4.42.241.  The record (../records/RECORD_NAME, never overwritten) holds the PC
clock before and after, the script path and SHA-256, the raw remote stdout+stderr and the ssh exit code.  The script goes on
stdin to 'bash --noprofile --norc -s' with CRLF turned into LF.  Scripts containing a denied word are refused.
"""
import datetime
import hashlib
import re
import subprocess
import sys
from pathlib import Path

DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps|rm|mv|docker)\b")
HOSTS = ('10.4.42.133', '10.4.42.139', '10.4.42.241', '10.2.15.118')
HERE = Path(__file__).resolve().parent
RECORDS = HERE.parent / 'records'


def now():
    return datetime.datetime.now().astimezone().isoformat()


def main(argv):
    host, script, name = argv[0], Path(argv[1]).resolve(), argv[2]
    timeout = int(argv[4]) if len(argv) > 4 and argv[3] == '--timeout' else 600
    if host not in HOSTS:
        sys.exit('host not allowed: ' + host)
    raw = script.read_bytes()
    body = raw.replace(b'\r\n', b'\n')
    if DENY.search(body.decode('utf-8', 'replace')):
        sys.exit('script refused: denied word ' + DENY.search(body.decode('utf-8', 'replace')).group(0))
    if not body.decode('utf-8', 'replace').startswith('nvidia-smi'):
        sys.exit('script refused: first command must be nvidia-smi')
    cmd = ['ssh', '-F', 'none', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'UpdateHostKeys=no',
           '-o', 'ConnectTimeout=8', '-i', str(Path.home() / '.ssh/id_ed25519'), 'thsxw@' + host,
           'bash --noprofile --norc -s']
    record = RECORDS / name
    with record.open('xb') as f:
        f.write(f'PC_START {now()}\nHOST {host}\nSCRIPT {script}\nSCRIPT_SHA256 {hashlib.sha256(raw).hexdigest()}\n'
                f'--- remote output ---\n'.encode('utf-8'))
        f.flush()
        try:
            code = subprocess.run(cmd, input=body, stdout=f, stderr=subprocess.STDOUT, timeout=timeout).returncode
        except subprocess.TimeoutExpired:
            code = 'timeout after %d s' % timeout
        f.write(f'\n--- end ---\nSSH_EXIT {code}\nPC_END {now()}\n'.encode('utf-8'))
    print(record.read_text(encoding='utf-8', errors='replace'))


if __name__ == '__main__':
    main(sys.argv[1:])
