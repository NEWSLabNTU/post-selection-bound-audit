"""Local repeater of s78_w2_watch (read-only).  Every raw output is kept in records/watch/.

usage: python watch_w2.py [NAME ...]    NAME = a receipt already reviewed (stage name, or DECISION)
Returns, printing the raw output, on the first event or after three consecutive failed calls; repeats on NO-EVENT.
It never starts, stops or writes anything on 241.
"""
import datetime
import hashlib
import pathlib
import re
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / 'records' / 'watch'


def stamp():
    return datetime.datetime.now().strftime('%Y%m%d_%H%M%S')


def main():
    names = sys.argv[1:]
    if not all(re.fullmatch(r'[A-Za-z0-9_]+', n) for n in names):
        sys.exit('bad name')
    OUT.mkdir(parents=True, exist_ok=True)
    body = (HERE / 's78_w2_watch.template.sh').read_bytes().replace(b'@REVIEWED@', ' '.join(names).encode())
    script = OUT / ('s78_w2_watch_%s.sh' % stamp())
    with open(script, 'xb') as f:
        f.write(body)
    print('instance', script.name, hashlib.sha256(body).hexdigest(), flush=True)
    failures = 0
    for _ in range(24):
        out = OUT / ('W2_WATCH_%s.txt' % stamp())
        p = subprocess.run([sys.executable, str(HERE / 'run_ssh.py'), str(script), '--timeout', '3000'],
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        with open(out, 'xb') as f:
            f.write(p.stdout)
        text = p.stdout.decode('utf-8', 'replace').replace('\r', '')
        good = '[ssh_log]' in text and re.search(r'\[ssh_log\] #\d+ host=\S+ rc=0$', text, re.M) and '=== end' in text
        failures = 0 if good else failures + 1
        if (good and re.search(r'^EVENT', text, re.M)) or failures >= 3:
            shown = '\n'.join(x for x in text.split('\n') if not x.startswith('hb '))
            sys.stdout.buffer.write(('raw %s\n%s\n' % (out.name, shown)).encode('utf-8'))
            return 0 if good else 1
        time.sleep(60 if failures else 2)
    print('24 rounds without an event', flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
