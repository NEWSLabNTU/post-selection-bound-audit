"""Run one saved script on 118 through the pinned transport of cl820_labdrive_loader/exec/transport.py and keep the record.
usage: python -B run118.py SCRIPT RECORD_NAME [--timeout S]
The record (../records/RECORD_NAME, never overwritten) holds the PC clock, the script digest, raw output and exit code.
Refused: scripts whose first command is not nvidia-smi, or that contain a denied word.  Note the transport prefixes
CUDA_VISIBLE_DEVICES= (GPUs hidden); a script that uses a GPU sets its own value explicitly.
"""
import datetime
import hashlib
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RECORDS = HERE.parent / 'records'
T5 = HERE.parents[3]
sys.path.insert(0, str(T5 / 'cl820_labdrive_loader' / 'exec'))
from transport import ssh  # noqa: E402

DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps|rm|mv|docker)\b")


def now():
    return datetime.datetime.now().astimezone().isoformat()


def main(argv):
    script, name = Path(argv[0]).resolve(), argv[1]
    timeout = int(argv[3]) if len(argv) > 3 and argv[2] == '--timeout' else 300
    raw = script.read_bytes()
    body = raw.replace(b'\r\n', b'\n')
    text = body.decode('utf-8')
    if DENY.search(text):
        sys.exit('refused: denied word ' + DENY.search(text).group(0))
    if not text.startswith('nvidia-smi'):
        sys.exit('refused: first command must be nvidia-smi')
    record = RECORDS / name
    with record.open('xb') as f:
        f.write(('PC_START %s\nSCRIPT %s\nSCRIPT_SHA256 %s\n--- remote output ---\n' % (now(), script, hashlib.sha256(raw).hexdigest())).encode('utf-8'))
        f.flush()
        try:
            code = subprocess.run(ssh('118', ['bash', '--noprofile', '--norc', '-s']), input=body, stdout=f, stderr=subprocess.STDOUT,
                                  timeout=timeout).returncode
        except subprocess.TimeoutExpired:
            code = 'timeout after %d s' % timeout
        f.write(('\n--- end ---\nSSH_EXIT %s\nPC_END %s\n' % (code, now())).encode('utf-8'))
    print(record.read_text(encoding='utf-8', errors='replace'))
    return 0 if code == 0 else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
