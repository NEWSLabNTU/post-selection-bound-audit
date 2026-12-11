"""CL464 SSH wrapper for thsxw@10.2.15.142 (derived from CL131 ssh_log.py): every remote call is logged (request, stdout, stderr, rc, SHA).
usage: python ssh_log.py HOST (--cmd CMD | --script FILE) [--timeout S]
Refuses sudo / kill / pkill / killall / reboot / systemctl / nvidia-smi admin flags and any rm outside the CL131 dirs.
"""
import argparse, datetime, hashlib, json, pathlib, re, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
LOG = HERE / 'ssh142_log'
HOSTS = {'10.2.15.142'}
DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps|docker|podman)\b")
RM = re.compile(r"\brm\s+[^;&|\n]*")
ALLOWED_RM = ('/home/thsxw/cl464/', '/tmp3/thsxw_wf/')


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('host')
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--cmd')
    g.add_argument('--script')
    ap.add_argument('--timeout', type=int, default=3600)
    ap.add_argument('--allow-term-own', action='store_true', help='permit only `kill -TERM "$p"` (own process, user-approved)')
    a = ap.parse_args()
    if a.host not in HOSTS:
        print('REFUSED host'); return 2
    if a.cmd is not None:
        text, data, remote = a.cmd, None, a.cmd
    else:
        data = pathlib.Path(a.script).read_bytes(); text = data.decode('utf-8', 'replace'); remote = 'bash --noprofile --norc -s'
    checked = re.sub(r'kill -TERM "\$p"', '', text) if a.allow_term_own else text
    if DENY.search(checked):
        print('REFUSED: denied word'); return 2
    for m in RM.findall(text):
        if not all(any(t.startswith(p) for p in ALLOWED_RM) for t in m.split()[1:] if not t.startswith('-')):
            print('REFUSED: rm outside CL464 dirs: %s' % m); return 2
    LOG.mkdir(exist_ok=True)
    n = len([p for p in LOG.iterdir() if p.is_dir()]) + 1
    d = LOG / ('%04d_%s' % (n, a.host)); d.mkdir()
    (d / 'request.txt').write_text(text, encoding='utf-8')
    cmd = ['ssh', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'UserKnownHostsFile=' + str(HERE / 'known_hosts_142'), '-o', 'PasswordAuthentication=no', '-o', 'ConnectTimeout=15',
           '-o', 'ServerAliveInterval=15', '-o', 'ServerAliveCountMax=4', 'thsxw@' + a.host, remote]
    meta = {'n': n, 'host': a.host, 'start': now(), 'request_sha256': hashlib.sha256(text.encode()).hexdigest()}
    try:
        p = subprocess.run(cmd, input=data, stdin=None if data is not None else subprocess.DEVNULL, capture_output=True, timeout=a.timeout)
        rc, so, se = p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired as e:
        rc, so, se = 'timeout', e.stdout or b'', e.stderr or b''
    meta.update(end=now(), rc=rc, stdout_sha256=hashlib.sha256(so).hexdigest(), stderr_sha256=hashlib.sha256(se).hexdigest())
    (d / 'stdout.txt').write_bytes(so); (d / 'stderr.txt').write_bytes(se)
    (d / 'meta.json').write_text(json.dumps(meta, indent=1), encoding='utf-8')
    with open(LOG / 'index.jsonl', 'a', encoding='utf-8') as f:
        f.write(json.dumps(meta) + '\n')
    out = lambda t: (sys.stdout.buffer.write(t.encode('utf-8', 'replace')), sys.stdout.flush())
    out(so.decode('utf-8', 'replace')); sys.stderr.buffer.write(se.decode('utf-8', 'replace')[-4000:].encode('utf-8', 'replace'))
    print('\n[ssh_log] #%d host=%s rc=%s' % (n, a.host, rc))
    return 0


if __name__ == '__main__':
    sys.exit(main())
