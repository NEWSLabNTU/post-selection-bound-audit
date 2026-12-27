"""Run a saved bash script on 118 and keep a record (same record format as n0_133.py run).
Usage: <python> -B n0_118.py run <record name> <script> [script args ...]
The script goes on stdin to 'bash --noprofile --norc -s -- <args>' through the pinned transport of
cl820_labdrive_loader/exec/transport.py (host key pinned, key id_ed25519_cl776_118). Records: n0_entry/records/<name>,
never overwritten: PC clock before and after, script digest, raw output, exit code."""
import datetime, hashlib, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RECORDS = HERE.parent / 'records'
sys.path.insert(0, str(HERE.parents[2] / 'cl820_labdrive_loader/exec'))
from transport import ssh  # noqa: E402


def now():
    return datetime.datetime.now().astimezone().isoformat()


mode, name = sys.argv[1], sys.argv[2]
assert mode == 'run'
with (RECORDS / name).open('xb') as rec:
    def log(text):
        rec.write((text + '\n').encode('utf-8')); rec.flush(); print(text, flush=True)
    log(f'PC_START {now()} MODE {mode} TOOL_SHA256 {hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}')
    script = Path(sys.argv[3]).resolve(); raw = script.read_bytes(); args = sys.argv[4:]
    log(f'SCRIPT {script}\nSCRIPT_SHA256 {hashlib.sha256(raw).hexdigest()}\nARGS {args}\n--- remote output ---')
    try:
        r = subprocess.run(ssh('118', ['bash', '--noprofile', '--norc', '-s', '--', *args]), input=raw.replace(b'\r\n', b'\n'),
                           stdout=rec, stderr=subprocess.STDOUT, timeout=900)
        code = r.returncode
    except subprocess.TimeoutExpired:
        code = 'timeout after 900 s'
    rec.flush()
    log('--- end ---')
    log(f'PC_END {now()} EXIT {code}')
print('record', RECORDS / name)
raise SystemExit(0 if code == 0 else 1)
