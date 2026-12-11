"""CL131 phase B SSH wrapper: every remote call is logged (request, stdout, stderr, rc, SHA).
usage: python ssh_log.py HOST (--cmd CMD | --script FILE) [--timeout S]
Refuses sudo / kill / pkill / killall / reboot / systemctl / nvidia-smi admin flags and any rm outside the CL131 dirs.
"""
import argparse, datetime, hashlib, json, pathlib, re, subprocess, sys, shlex

HERE = pathlib.Path(__file__).resolve().parent
LOG = HERE / 'ssh_log'
HOSTS = {'10.4.42.241'}
DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps)\b")
RM = re.compile(r"\brm\s+[^;&|\n]*")
ALLOWED_RM = ('/home/thsxw/cl131/', '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/')


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('host')
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--cmd')
    g.add_argument('--script')
    g.add_argument('--upload', help='CL196: stream a raw input to an exclusive-create destination')
    ap.add_argument('--destination')
    ap.add_argument('--resume-supplement-01', action='store_true')
    ap.add_argument('--timeout', type=int, default=3600)
    ap.add_argument('--allow-term-own', action='store_true', help='permit only `kill -TERM "$p"` (own process, user-approved)')
    a = ap.parse_args()
    resume_authorized = a.resume_supplement_01 and hashlib.sha256((HERE.parent / 'PROMPT_CL196_SUPPLEMENT_01.md').read_bytes()).hexdigest() == '3dd521560240243c7182c0072e2f923032193182ba9f827f16124650e47d58f4'
    if a.upload is not None and ((HERE.parent / 'STOP_SUPPLEMENT_01.txt').exists() or ((HERE.parent / 'STOP_REQUESTED.txt').exists() and not resume_authorized)):
        print('STOP: no further uploads after recorded task stop condition'); return 30
    if a.host not in HOSTS:
        print('REFUSED host'); return 2
    upload_path = None
    if a.upload is not None:
        upload_path = pathlib.Path(a.upload).resolve()
        raw_root = pathlib.Path('D:/Codex/womd_probe/raw').resolve()
        if raw_root not in upload_path.parents:
            raise ValueError('upload outside authorized raw root')
        dest = pathlib.PurePosixPath(a.destination)
        if dest.parent not in (pathlib.PurePosixPath('/mnt/evo/thsxw/womd_probe/raw'), pathlib.PurePosixPath('/mnt/evo/thsxw/womd_probe/raw/validation')) or dest.name != upload_path.name:
            raise ValueError('invalid destination')
        code = ('import sys,pathlib,hashlib; p=pathlib.Path(sys.argv[1]); '
                'p.parent.mkdir(parents=True,exist_ok=True); h=hashlib.sha256(); n=0; '
                'f=p.open("xb"); '
                '\nfor b in iter(lambda:sys.stdin.buffer.read(8388608),b""):\n f.write(b); h.update(b); n+=len(b)'
                '\nf.close(); print("UPLOAD",str(p),n,h.hexdigest())')
        text = remote = 'nvidia-smi && export CUDA_VISIBLE_DEVICES= && nice -n 19 python3 -c ' + shlex.quote(code) + ' ' + shlex.quote(str(dest))
        data = None
    elif a.cmd is not None:
        text, data, remote = a.cmd, None, a.cmd
    else:
        data = pathlib.Path(a.script).read_bytes(); text = data.decode('utf-8', 'replace'); remote = 'bash --noprofile --norc -s'
    checked = re.sub(r'kill -TERM "\$p"', '', text) if a.allow_term_own else text
    if DENY.search(checked):
        print('REFUSED: denied word'); return 2
    for m in RM.findall(text):
        if not all(any(t.startswith(p) for p in ALLOWED_RM) for t in m.split()[1:] if not t.startswith('-')):
            print('REFUSED: rm outside CL131 dirs: %s' % m); return 2
    LOG.mkdir(exist_ok=True)
    n = len([p for p in LOG.iterdir() if p.is_dir()]) + 1
    d = LOG / ('%04d_%s' % (n, a.host)); d.mkdir()
    (d / 'request.txt').write_text(text, encoding='utf-8')
    cmd = ['ssh', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'ConnectTimeout=15',
           '-o', 'ServerAliveInterval=15', '-o', 'ServerAliveCountMax=4', 'thsxw@' + a.host, remote]
    meta = {'n': n, 'host': a.host, 'start': now(), 'request_sha256': hashlib.sha256(text.encode()).hexdigest()}
    try:
        if upload_path is not None:
            with upload_path.open('rb') as source:
                p = subprocess.run(cmd, stdin=source, capture_output=True, timeout=a.timeout)
        else:
            p = subprocess.run(cmd, input=data, stdin=None if data is not None else subprocess.DEVNULL, capture_output=True, timeout=a.timeout)
        rc, so, se = p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired as e:
        rc, so, se = 'timeout', e.stdout or b'', e.stderr or b''
    meta.update(end=now(), rc=rc, stdout_sha256=hashlib.sha256(so).hexdigest(), stderr_sha256=hashlib.sha256(se).hexdigest())
    (d / 'stdout.txt').write_bytes(so); (d / 'stderr.txt').write_bytes(se)
    (d / 'meta.json').write_text(json.dumps(meta, indent=1), encoding='utf-8')
    with open(LOG / 'index.jsonl', 'a', encoding='utf-8') as f:
        f.write(json.dumps(meta) + '\n')
    sys.stdout.write(so.decode('utf-8', 'replace')); sys.stderr.write(se.decode('utf-8', 'replace')[-4000:])
    print('\n[ssh_log] #%d host=%s rc=%s' % (n, a.host, rc))
    return rc if isinstance(rc, int) else 124


if __name__ == '__main__':
    sys.exit(main())
