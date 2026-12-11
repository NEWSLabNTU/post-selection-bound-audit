"""N0 work on 133: send code files (no overwrite) and run saved bash scripts, keeping a record of each call.

Usage:
  python -B n0_133.py deploy <record name> <remote dir> <local file> [...]
      each file goes to <remote dir>/<basename>; an existing remote file is accepted only if byte-identical
  python -B n0_133.py run <record name> <script> [script args ...]
      the script goes on stdin to 'bash --noprofile --norc -s -- <args>' (CRLF -> LF), as remote133.py does
Records go to n0_entry/records/<name> (never overwritten): PC clock before and after, digests, raw output, exit code.
Route and key as dense07_concurrency/tools/remote133.py.
"""
import datetime, hashlib, shlex, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RECORDS = HERE.parent / 'records'
RECORDS.mkdir(exist_ok=True)
SSH133 = ['ssh', '-F', 'none', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'UpdateHostKeys=no',
          '-o', 'ConnectTimeout=8', '-i', str(Path.home() / '.ssh/id_ed25519'), 'thsxw@10.4.42.133']
W = '/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/'


def now():
    return datetime.datetime.now().astimezone().isoformat()


mode, name = sys.argv[1], sys.argv[2]
with (RECORDS / name).open('xb') as rec:
    def log(text):
        rec.write((text + '\n').encode('utf-8')); rec.flush(); print(text, flush=True)
    log(f'PC_START {now()} MODE {mode} TOOL_SHA256 {hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}')
    code = 0
    if mode == 'deploy':
        remote_dir = sys.argv[3]
        assert remote_dir.startswith(W + 'n0_'), remote_dir
        for local in map(Path, sys.argv[4:]):
            data = local.read_bytes()
            digest = hashlib.sha256(data).hexdigest()
            dest = remote_dir.rstrip('/') + '/' + local.name
            prog = ('import pathlib,sys,hashlib; p=pathlib.Path(' + repr(dest) + '); d=sys.stdin.buffer.read(); '
                    'assert hashlib.sha256(d).hexdigest()==' + repr(digest) + '; p.parent.mkdir(parents=True,exist_ok=True); '
                    'assert not p.exists() or p.read_bytes()==d, "existing file differs"; '
                    'p.write_bytes(d) if not p.exists() else None; '
                    'print(p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest(),str(p))')
            r = subprocess.run(SSH133 + [shlex.join(['python3', '-B', '-c', prog])], input=data, capture_output=True, timeout=120)
            out = r.stdout.decode('utf-8', 'replace').strip()
            log(f'DEPLOY {local} local_sha256 {digest} exit {r.returncode} remote {out} stderr {r.stderr.decode("utf-8", "replace").strip()}')
            if r.returncode != 0 or out.split()[:2] != [str(len(data)), digest]:
                code = 1
                break
    elif mode == 'run':
        script = Path(sys.argv[3]).resolve()
        raw = script.read_bytes()
        args = sys.argv[4:]
        remote = 'bash --noprofile --norc -s' + (' -- ' + shlex.join(args) if args else '')
        log(f'SCRIPT {script}\nSCRIPT_SHA256 {hashlib.sha256(raw).hexdigest()}\nARGS {args}\n--- remote output ---')
        try:
            r = subprocess.run(SSH133 + [remote], input=raw.replace(b'\r\n', b'\n'), stdout=rec, stderr=subprocess.STDOUT, timeout=900)
            code = r.returncode
        except subprocess.TimeoutExpired:
            code = 'timeout after 900 s'
        rec.flush()
        log('--- end ---')
    else:
        raise SystemExit('mode?')
    log(f'PC_END {now()} EXIT {code}')
print('record', RECORDS / name)
raise SystemExit(0 if code == 0 else 1)
