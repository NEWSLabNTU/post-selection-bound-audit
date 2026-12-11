"""A one-purpose copy of ssh_log.py (a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2), by ruling CL574, re-pinned for CL613.
It sends ONE script: the --script whose bytes have the SHA-256 listed in PINNED.  For that script the DENY words do not refuse
(they are printed).  Differences from the original, all of them narrower except that one: only host 241; no --cmd and no
--allow-term-own; any script that is not pinned is refused; the meta record names this wrapper and the pinned SHA.
Unchanged: the rm rule (applied to the pinned script too), the log folder and its numbering, the ssh call, the trailer line.
PINNED holds one entry: CL417 CL612 installer v5r3 install_watch5_241.sh. Pinning makes the route available; it is not a release. The send is made only after the lead's release names this SHA.
The original ssh_log.py stays the wrapper for every other send.
usage: python ssh_log_pinned_v5r3.py 10.4.42.241 --script FILE [--timeout S]
"""
import argparse, datetime, hashlib, json, pathlib, re, subprocess, sys

HERE = pathlib.Path('D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b')
LOG = HERE / 'ssh_log'
HOSTS = {'10.4.42.241'}
PINNED = {'e596f224be1ade04855cb0ceb91456221aec82005df652c9da57254077e80803': 'CL417 CL612 install_watch5_241.sh (installer v5r3)'}
DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps)\b")
RM = re.compile(r"\brm\s+[^;&|\n]*")
ALLOWED_RM = ('/home/thsxw/cl131/', '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/')


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('host')
    ap.add_argument('--script', required=True)
    ap.add_argument('--timeout', type=int, default=3600)
    a = ap.parse_args()
    if a.host not in HOSTS:
        print('REFUSED host'); return 2
    data = pathlib.Path(a.script).read_bytes(); text = data.decode('utf-8', 'replace'); remote = 'bash --noprofile --norc -s'
    script_sha = hashlib.sha256(data).hexdigest()
    if script_sha not in PINNED:
        print('REFUSED: not the pinned script (sha256 %s)' % script_sha); return 2
    words = sorted(set(m.group(0) for m in DENY.finditer(text)))
    print('[ssh_log_pinned] pinned %s sha256=%s; DENY words present and allowed by ruling CL613: %s' % (PINNED[script_sha], script_sha, words))
    for m in RM.findall(text):
        if not all(any(t.startswith(p) for p in ALLOWED_RM) for t in m.split()[1:] if not t.startswith('-')):
            print('REFUSED: rm outside CL131 dirs: %s' % m); return 2
    LOG.mkdir(exist_ok=True)
    n = len([p for p in LOG.iterdir() if p.is_dir()]) + 1
    d = LOG / ('%04d_%s' % (n, a.host)); d.mkdir()
    (d / 'request.txt').write_text(text, encoding='utf-8')
    cmd = ['ssh', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'ConnectTimeout=15',
           '-o', 'ServerAliveInterval=15', '-o', 'ServerAliveCountMax=4', 'thsxw@' + a.host, remote]
    meta = {'n': n, 'host': a.host, 'start': now(), 'request_sha256': hashlib.sha256(text.encode()).hexdigest(), 'pinned_script_sha256': script_sha, 'wrapper': 'ssh_log_pinned_v5r3.py'}
    try:
        p = subprocess.run(cmd, input=data, stdin=None, capture_output=True, timeout=a.timeout)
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
    return 0


if __name__ == '__main__':
    sys.exit(main())
