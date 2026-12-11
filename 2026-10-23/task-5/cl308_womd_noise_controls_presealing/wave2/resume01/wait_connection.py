# -*- coding: utf-8 -*-
"""Wait out a CONNECTION failure to 241 (CL539 ruling 4; original dispatch), every attempt recorded.

Why, written before use: watch_w2b.py rightly returns at the first failure.  While the failure is one of connection,
the ruling allows retries, and one `rasdial NEWSLAB442` after three consecutive failures, at most once an hour.
Each attempt is one `watch_w2b.py --once` through run_check2.sh.  Anything that is not a connection failure (a reached
server with or without an event, a refusal, any other rc) ends the wait at once.  Nothing is disconnected or written on 241.

usage: wait_connection.py --classify RAW [RAW ...]     rehearsal on saved outputs; prints the class of each
       wait_connection.py LAST_RECONNECT_EPOCH [SEEN_KEY ...]
exit 0 server reached; 4 not a connection failure; 5 twelve hours without a connection.
"""
import datetime
import pathlib
import re
import shutil
import subprocess
import sys
import time

S = pathlib.Path(__file__).resolve().parent
R = S.parent / 'records'
LINK = re.compile(r'^(ssh: connect to host \S+ port 22: (Connection timed out|No route to host|Network is unreachable)'
                  r'|client_loop: send disconnect: Connection reset by peer'
                  r'|Timeout, server \S+ not responding\.?)\s*$', re.M)
STOP = re.compile(r'REFUSED|Connection refused|Permission denied|Host key|closed by', re.I)


def classify(text):
    text = text.replace('\r', '')
    rc = re.findall(r'^\[ssh_log\] #\d+ host=\S+ rc=(\S+)$', text, re.M)
    if rc == ['0'] and '\n=== end' in text:
        return 'reached'
    if rc == ['255'] and LINK.search(text) and not STOP.search(text):
        return 'connection'
    return 'other'


def main():
    args = sys.argv[1:]
    if args[:1] == ['--classify']:
        for p in args[1:]:
            print(classify(pathlib.Path(p).read_text(encoding='utf-8', errors='replace')), pathlib.Path(p).name)
        for name, line in (('refused', 'ssh: connect to host h port 22: Connection refused'),
                           ('denied', 'thsxw@h: Permission denied (publickey).'),
                           ('closed', 'Connection closed by h port 22'), ('remote rc', 'x')):
            rc = '3' if name == 'remote rc' else '255'
            print(classify('[ssh_log] #1 host=h rc=%s\n%s\n' % (rc, line)), 'made-up', name)
        return 0
    bash = shutil.which('bash')
    if not bash or 'system32' in bash.lower() or 'windowsapps' in bash.lower():
        print('no Git bash')
        return 4
    last, seen = float(args[0]), args[1:]
    end, fails = time.time() + 12 * 3600, 0
    while time.time() < end:
        stamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
        name = 'CONNECTION_WAIT_%s_OUTPUT.txt' % stamp
        p = subprocess.run([bash, 'run_check2.sh', name, 'watch_w2b.py', '--once'] + seen, cwd=str(S),
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        text = p.stdout.decode('utf-8', 'replace')
        kind = classify(text)
        if kind != 'connection':
            print('%s after %d further failed attempts; %s' % (kind, fails, name))
            print(text, flush=True)
            return 0 if kind == 'reached' else 4
        fails += 1
        print('%s attempt %d: connection failure (%s)' % (stamp, fails, name), flush=True)
        if fails >= 3 and time.time() - last >= 3600:
            out = 'CONNECTION_RECONNECT_%s_OUTPUT.txt' % stamp
            subprocess.run([bash, 'run_check2.sh', out, 'reconnect_once.sh'], cwd=str(S), stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT)
            last = time.time()
            print('reconnect attempted (%s)' % out, flush=True)
        time.sleep(120)
    print('12 h without a connection', flush=True)
    return 5


if __name__ == '__main__':
    sys.exit(main())
