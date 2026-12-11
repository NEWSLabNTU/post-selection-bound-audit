"""Local repeater of s84_w2b_watch (read-only); supersedes ssh/watch_w2.py for chain W2B, which stays unchanged.

Why, written before use (audit W01, W05, W06, W12, F05): the old watcher took only 'reviewed' names, retried a failed or
refused call, hid an event inside a failed call and ended its round limit with rc 0.  Here: a key is 'seen', so the
watcher is re-armed BEFORE a review starts; calls are short; the first failed or refused call returns at once; no retry.

usage: watch_w2b.py [--once] [SEEN_KEY ...]
exit 0 event, 1 (--once) no event, 2 failed or incomplete call, 3 round limit.  Raw outputs: records/watch_w2b/.
"""
import datetime
import hashlib
import pathlib
import re
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
W = HERE.parent
OUT = W / 'records' / 'watch_w2b'
ROOT = b'/home/thsxw/cl131/cl308_womd_noise_w1'


def stamp():
    return datetime.datetime.now().strftime('%Y%m%d_%H%M%S')


def fill(steps, seen):
    b = (HERE / 's84_w2b_watch.template.sh').read_bytes().replace(b'\r', b'')
    for k, v in ((b'@T@', ROOT), (b'@PROC@', b'/proc'), (b'@SEEN@', ' '.join(seen).encode()), (b'@STEPS@', b'%d' % steps)):
        b = b.replace(k, v)
    return b


def show(head, text):
    body = '\n'.join(x for x in text.split('\n') if not x.startswith('hb '))
    sys.stdout.buffer.write(('%s\n%s\n' % (head, body)).encode('utf-8'))
    sys.stdout.flush()


def main():
    args = sys.argv[1:]
    once = args[:1] == ['--once']
    seen = args[1:] if once else args
    if not all(re.fullmatch(r'[A-Za-z0-9_.:-]+', k) for k in seen):
        print('bad key')
        return 2
    OUT.mkdir(parents=True, exist_ok=True)
    body = fill(1 if once else 20, seen)
    script = OUT / ('s84_%s.sh' % stamp())
    with open(script, 'xb') as f:
        f.write(body)
    print('instance', script.name, hashlib.sha256(body).hexdigest(), 'seen', ' '.join(seen), flush=True)
    for _ in range(1 if once else 180):
        out = OUT / ('W2B_WATCH_%s.txt' % stamp())
        try:
            p = subprocess.run([sys.executable, str(W / 'ssh' / 'run_ssh.py'), str(script), '--timeout', '720'],
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=800)
            data = p.stdout
        except subprocess.TimeoutExpired as e:
            data = (e.stdout or b'') + b'\nOUTER TIMEOUT\n'
        with open(out, 'xb') as f:
            f.write(data)
        text = data.decode('utf-8', 'replace').replace('\r', '')
        good = (len(re.findall(r'^\[ssh_log\] #\d+ host=\S+ rc=0$', text, re.M)) == 1 and '\n=== end' in text
                and re.search(r'^(EVENT|NO-EVENT)', text, re.M))
        if not good:
            show('CALL FAILED OR INCOMPLETE, not retried; raw %s' % out.name, text)
            return 2
        if re.search(r'^EVENT', text, re.M):
            show('raw %s' % out.name, text)
            return 0
        if once:
            show('raw %s' % out.name, text)
            return 1
        time.sleep(2)
    print('ROUND LIMIT without an event', flush=True)
    return 3


if __name__ == '__main__':
    sys.exit(main())
