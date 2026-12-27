"""PC side. Starts, exchanges public keys, reads status. No ciphertext and no ACK passes here.

usage: python pump.py CONFIG.json COMMAND ...
    deploy HOST             install prog files into <root>/service (older copies are moved aside)
    leg STAGE [HOURS]       one transfer: project | s20261006 | s20261007 | s20261008
    show HOST NAME          state of one phase (t:STAGE for a transfer stage)
    sh HOST FILE.sh [SEC]   run one saved script
CONFIG: {"tag","root":{"241","142"},"python":{"241","142"},"release":path}
Every remote command goes through the two logged wrappers.
A dropped line or a timeout is not a failure: a command that changes something carries a
token, its first arrival makes a folder on the host, and later copies only read the result.
"""
import base64
import hashlib
import json
import secrets
import subprocess
import sys
import time
import zlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXEC = HERE.parent
T5 = EXEC.parents[1]
CH = T5 / 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel'
TOOL = {'142': (T5 / 'cl471_wayformer_training/remote/ssh142.py', '10.2.15.142'),
        '241': (T5 / 'cl131_post_seed2_tools/phase_b/ssh_log.py', '10.4.42.241')}
FILES = {'drive.py': HERE / 'drive.py', 'cards.py': HERE / 'cards.py', 'svc.py': HERE / 'svc.py',
         'retire.py': HERE / 'retire.py', 'ends13.py': CH / 'pc13/ends13.py'}
SIDE = {'142': {'phase142.py': HERE / 'phase142.py', 'dependencies142.py': CH / 'service142/dependencies142.py'},
        '241': {'wfsvc/__init__.py': None, 'wfsvc/bootstrap241.py': CH / 'service241/bootstrap241.py',
                'wfsvc/dependencies24.py': CH / 'service241/dependencies24.py'}}
INSTALL = r'''
import base64, hashlib, json, os, sys, time, zlib
os.umask(0o077)
root = sys.argv[1]
box = json.loads(zlib.decompress(bytes.fromhex(''.join(sys.stdin.read().split()))))
base = os.path.join(root, 'service')
os.makedirs(os.path.join(base, 'ex'), 0o700, exist_ok=True)
stamp = time.strftime('%m%d_%H%M%S')
for name, b in sorted(box.items()):
    raw = base64.b64decode(b)
    path = os.path.join(root, name)
    os.makedirs(os.path.dirname(path), 0o700, exist_ok=True)
    h = hashlib.sha256(raw).hexdigest()
    if os.path.lexists(path):
        if hashlib.sha256(open(path, 'rb').read()).hexdigest() == h:
            print('SAME', h, name)
            continue
        if not name.startswith('service/'):
            raise SystemExit('REFUSED, another file is there: ' + name)
        old = os.path.join(base, 'old_' + stamp, name)
        os.makedirs(os.path.dirname(old), 0o700, exist_ok=True)
        os.rename(path, old)
    with open(path, 'xb') as f:
        f.write(raw)
        f.flush()
        os.fsync(f.fileno())
    assert hashlib.sha256(open(path, 'rb').read()).hexdigest() == h
    print('PUT', h, name)
'''


class Pump:
    def __init__(self, config):
        self.c = json.loads(Path(config).read_text(encoding='utf-8'))
        self.req = EXEC / 'records' / self.c['tag']
        self.req.mkdir(parents=True, exist_ok=True)

    def sh(self, host, text, label, seconds=60):
        tool, ip = TOOL[host]
        p = self.req / ('%s_%s_%s.sh' % (time.strftime('%H%M%S'), host, label))
        n = 0
        while p.exists():
            n += 1
            p = p.with_name('%s_%s_%s_%d.sh' % (time.strftime('%H%M%S'), host, label, n))
        p.write_bytes(('nvidia-smi -L >/dev/null\n' + text).encode())
        for turn in range(4):
            r = subprocess.run([sys.executable, str(tool), ip, '--script', str(p), '--timeout', str(seconds)],
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            out = r.stdout.decode('utf-8', 'replace')
            p.with_suffix('.out%d.txt' % turn).write_bytes(r.stdout)
            if 'rc=' in out:
                return out
            time.sleep(1 + turn)
        raise SystemExit('NO CONTACT %s %s\n%s' % (host, label, out[-1500:]))

    def until(self, host, text, label, mark, seconds=90, hours=3.0):
        """Send the same repeatable text until a line starts with mark. Returns that output."""
        t0, bad = time.time(), 0
        while True:
            try:
                out = self.sh(host, text, label, seconds)
            except SystemExit as e:
                out = str(e)
            if any(x.startswith(mark) for x in out.splitlines()):
                return out
            if 'STILL RUNNING' not in out:
                bad += ' rc=0' in out
                if bad == 5:
                    raise SystemExit('REFUSED on %s %s\n%s' % (host, label, out[-3000:]))
                print(time.strftime('%F %T'), 'no answer yet from', host, label, flush=True)
                time.sleep(20)
            if time.time() - t0 > hours * 3600:
                raise SystemExit('NO ANSWER %s %s\n%s' % (host, label, out[-1500:]))

    def ask(self, host, text, label, seconds=60):
        out = self.sh(host, text, label, seconds)
        got = [x[5:] for x in out.splitlines() if x.startswith('JSON ')]
        if len(got) != 1:
            raise SystemExit('REFUSED on %s %s\n%s' % (host, label, out[-3000:]))
        return json.loads(got[0])

    def cards(self, host, words, label, payload=None):
        root = self.c['root'][host]
        d = '%s/service/ex/job_%s_%s' % (root, label, secrets.token_hex(4))
        if payload is not None:
            words += ' %s/in.json' % d
        text = '''umask 077
cat > %(d)s.in.$$ <<'JSONEND'
%(body)s
JSONEND
if mkdir %(d)s 2>/dev/null; then
  mv %(d)s.in.$$ %(d)s/in.json
  CUDA_VISIBLE_DEVICES= setsid sh -c "%(py)s -I -B %(root)s/service/cards.py %(words)s > %(d)s/part 2>&1; mv %(d)s/part %(d)s/out" </dev/null >/dev/null 2>&1 &
fi
for i in $(seq 160); do [ -f %(d)s/out ] && break; sleep 0.25; done
if [ -f %(d)s/out ]; then tail -n 12 %(d)s/out; echo; echo ANSWERED; else echo STILL RUNNING; fi
''' % dict(d=d, body=json.dumps(payload, sort_keys=True), py=self.c['python'][host], root=root, words=words)
        out = self.until(host, text, label, 'ANSWERED')
        got = [x[5:] for x in out.splitlines() if x.startswith('JSON ')]
        if len(got) != 1:
            raise SystemExit('REFUSED on %s %s\n%s' % (host, label, out[-3000:]))
        return json.loads(got[0])

    def files(self, host):
        out = {}
        for name, src in {**FILES, **SIDE[host]}.items():
            out['service/' + name] = b'' if src is None else src.read_bytes()
        rel = Path(self.c['release'])
        out['service/release.json'] = rel.read_bytes()
        for name, src in self.c.get('extra', {}).get(host, {}).items():
            out[name] = Path(src).read_bytes()
        return out

    def deploy(self, host):
        box = {k: base64.b64encode(v).decode() for k, v in self.files(host).items()}
        body = zlib.compress(json.dumps(box).encode(), 9).hex()
        body = '\n'.join(body[i:i + 4000] for i in range(0, len(body), 4000))
        prog = INSTALL.encode().hex()
        text = ("P=$(echo %s | xxd -r -p)\n/usr/bin/python3 -I -B -c \"$P\" %s <<'BOXEND'\n%s\nBOXEND\n"
                % (prog, self.c['root'][host], body))
        out = self.sh(host, text, 'deploy')
        want = {k: hashlib.sha256(v).hexdigest() for k, v in self.files(host).items()}
        seen = {}
        for line in out.splitlines():
            w = line.split()
            if len(w) == 3 and w[0] in ('PUT', 'SAME'):
                seen[w[2]] = w[1]
        print('deploy %s: %d files, digests %s' % (host, len(seen), 'equal' if seen == want else 'DIFFER'))
        if seen != want:
            raise SystemExit(out[-3000:])

    def tmux(self, host, name, words):
        """stdin stays on the terminal. The log is a copy, the exit code is in ex/*.exit.json."""
        root, py = self.c['root'][host], self.c['python'][host]
        log = '%s/service/ex/%s.%s.log' % (root, name, time.strftime('%m%d_%H%M%S'))
        cmd = "umask 077; CUDA_VISIBLE_DEVICES= %s -I -B %s/service/%s 2>&1 | tee %s" % (py, root, words, log)
        once = '%s/service/ex/start_%s_%s' % (root, name, secrets.token_hex(4))
        text = ("if mkdir %s 2>/dev/null; then tmux new-session -d -s %s_%s \"%s\"; fi\nsleep 1\ntmux ls\necho STARTED\n"
                % (once, self.c['tag'], name, cmd))
        return self.until(host, text, 'start_' + name, 'STARTED')

    def show(self, host, name):
        text = ('CUDA_VISIBLE_DEVICES= %s -I -B %s/service/cards.py show %s 2>&1 | tail -n 12\n'
                % (self.c['python'][host], self.c['root'][host], name))
        return json.loads([x[5:] for x in self.until(host, text, 'show', 'JSON ').splitlines() if x.startswith('JSON ')][0])

    def mounts(self, folder='/home/thsxw/labdrive_home'):
        """up, down or no ssh, for the Lab Drive mount of each host. Read only."""
        text = ('t=$(findmnt -no FSTYPE %s); n=$(timeout 25 ls %s 2>/dev/null | wc -l)\n'
                'if [ "$t" = fuse.sshfs ] && [ "$n" -gt 0 ]; then echo MOUNT up; else echo MOUNT down; fi\n' % (folder, folder))

        def look(h):
            try:
                out = self.sh(h, text, 'mount', 45)
            except SystemExit:
                return 'no ssh'
            return 'up' if 'MOUNT up' in out.splitlines() else 'down' if 'MOUNT down' in out.splitlines() else 'no ssh'
        with ThreadPoolExecutor(2) as pool:
            return dict(zip(('142', '241'), pool.map(look, ('142', '241'))))

    def leg(self, stage, hours=None):
        hours = hours or self.c.get('hours', 6.0)
        src, dst = ('241', '142') if stage == 'project' else ('142', '241')
        verb = {'241': 'send_history', '142': 'receive_history'} if stage == 'project' else \
               {'241': 'receive_' + stage, '142': 'send_' + stage}
        t0 = time.time()
        until = time.time_ns() + int(hours * 3600e9)
        offer = self.cards(src, 'source %s %s %d' % (stage, secrets.token_hex(32), until), 'source_' + stage)
        got = self.cards(dst, 'sink ' + stage, 'sink_' + stage, payload=offer)
        need = {src: offer['permit_sha256'], dst: got['permit_sha256']}
        print('%s permits ready %.0fs, %d bytes, %d files' % (stage, time.time() - t0, offer['total_bytes'], offer['spec']['files']), flush=True)
        with ThreadPoolExecutor(2) as pool:
            a = pool.submit(self.tmux, '241', verb['241'], 'svc.py ' + stage)
            words = 'phase142.py ' + ('chain' if stage == 'project' else verb['142'])
            b = pool.submit(self.tmux, '142', 'chain' if stage == 'project' else verb['142'], words)
            a.result(), b.result()
        return self.finish(stage, hours, t0, need)

    def finish(self, stage, hours=None, t0=None, permits=None):
        """Exchange the public keys if that has not happened yet, then wait. Safe to call again."""
        hours, t0 = hours or self.c.get('hours', 6.0), t0 or time.time()
        with ThreadPoolExecutor(2) as pool:
            public, pins, went = {}, {}, {}
            for _ in range(300):
                need = [h for h in ('241', '142') if h not in public]
                for h, s in zip(need, pool.map(lambda h: self.show(h, 't:' + stage), need)):
                    if s['exit'] is not None and s['exit']['exit'] != 0:
                        raise SystemExit('EARLY EXIT %s %s' % (h, json.dumps(s)))
                    if s['public'] is not None:
                        public[h], pins[h], went[h] = s['public'], s['permit'], s['go']
                if len(public) == 2:
                    break
                time.sleep(2)
            else:
                raise SystemExit('no public key from ' + str(need))
            if permits is not None and permits != pins:
                raise SystemExit('permits differ from the ones just written')
            domain = 'Wayformer-nuPlan-CL1330-memory-v2'
            wire = json.dumps([domain, public['241'], public['142']], sort_keys=True, separators=(',', ':'), allow_nan=False)
            go = dict(stage=stage, public=public, pair_sha256=hashlib.sha256(wire.encode()).hexdigest(), permit_pins=pins)
            for x in pool.map(lambda h: self.cards(h, 'go ' + stage, 'go_' + stage, payload=go), [h for h in went if not went[h]]):
                print('go', x['go_sha256'][:12], flush=True)
        print('%s keys exchanged %.0fs, pair %s' % (stage, time.time() - t0, go['pair_sha256']), flush=True)
        return self.wait(stage, t0, hours)

    def wait(self, stage, t0, hours):
        gap = 5
        while time.time() - t0 < hours * 3600:
            with ThreadPoolExecutor(2) as pool:
                s = dict(zip(('241', '142'), pool.map(lambda h: self.show(h, 't:' + stage), ('241', '142'))))
            if all(v['exit'] is not None for v in s.values()):
                codes = {h: v['exit']['exit'] for h, v in s.items()}
                print('%s exits %s after %.0fs, drive %s' % (stage, codes, time.time() - t0, json.dumps({h: v['drive'] for h, v in s.items()})), flush=True)
                return codes == {'241': 0, '142': 0}
            time.sleep(gap)
            gap = min(gap * 1.5, 60)
        raise SystemExit('leg not finished in time')


if __name__ == '__main__':
    pump = Pump(sys.argv[1])
    cmd, rest = sys.argv[2], sys.argv[3:]
    if cmd == 'deploy':
        pump.deploy(rest[0])
    elif cmd == 'leg':
        sys.exit(0 if pump.leg(rest[0], float(rest[1]) if len(rest) > 1 else 6.0) else 2)
    elif cmd == 'show':
        print(json.dumps(pump.show(*rest), indent=1))
    elif cmd == 'sh':
        print(pump.sh(rest[0], Path(rest[1]).read_text(encoding='utf-8'), Path(rest[1]).stem, int(rest[2]) if len(rest) > 2 else 60))
    else:
        raise SystemExit(__doc__)
