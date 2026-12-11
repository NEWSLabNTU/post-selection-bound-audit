#!/usr/bin/env python3
"""CL447 watch v8: what must hold before every start and restart (review: ruling-2, -4, -8, critic-03).

  G1 the release record ends READY, and names exactly one line for each of the three released files
  G2 the list of that run is those three lines; the files have those bytes
  G3 the pins file is the one the release printed, and every pinned file has those bytes
  G4 no saved receipt check under records/watch_v8 said STOP
  G5 no watch of this directory is running
argv: <cl447 dir> <release output> <release.sha256> <pins .sha256>
exit 0 start, 8 refused
"""
import glob
import hashlib
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True
PRODUCTS = ('records/watch_0019/watch_ack_v4.txt', 'remote/watch_v3g_v8.sh', 'records/watch_0019/watch_v8.diff')


class Refused(Exception):
    pass


def need(ok, what):
    if not ok:
        raise Refused(what)


def read(p):
    with open(p, 'rb') as f:
        return f.read()


def sha(p):
    return hashlib.sha256(read(p)).hexdigest()


def lines(p):
    return [x for x in read(p).decode('utf-8', 'replace').replace('\r', '').split('\n') if x]


def running(b):
    ps = ("Get-CimInstance Win32_Process | Where-Object { $_.Name -eq 'bash.exe' } | "
          "ForEach-Object { '{0} {1}' -f $_.ProcessId, ($_.CommandLine -replace '\\s+', ' ') }")
    r = subprocess.run(['powershell.exe', '-NoProfile', '-NonInteractive', '-Command', ps], stdin=subprocess.DEVNULL,
                       capture_output=True)
    out = r.stdout.decode('utf-8', 'replace')
    need(r.returncode == 0 and out.strip(), 'the process list is unreadable')
    rx = re.compile(r'bash(?:\.exe)?"?\s+"?%s/remote/watch_v3g(?:_v\d+)?\.sh' % re.escape(b.lower()))
    return [x.split(' ', 1)[0] for x in out.splitlines() if rx.search(x.replace('\\', '/').lower())]


def main(argv):
    b, rel, lst, pins = (a.replace('\\', '/') for a in argv[1:5])
    need(os.path.isfile(rel) and os.path.isfile(lst) and os.path.isfile(pins), 'no release record')
    said = lines(rel)
    need(said and said[-1] == 'RELEASE READY_TO_START', 'the release is not READY')
    rows = []
    for p in PRODUCTS:
        hit = [x for x in said if re.fullmatch(r'[0-9a-f]{64} \*%s' % re.escape(p), x)]
        need(len(hit) == 1, 'the release does not name each file once')
        rows += hit
    need(lines(lst) == rows, 'the list is not the one the release printed')
    for x in rows:
        h, p = x.split(' *', 1)
        need(os.path.isfile('%s/%s' % (b, p)) and sha('%s/%s' % (b, p)) == h, 'bytes differ from the release: %s' % p)
    need(said.count('PINS %s' % sha(pins)) == 1, 'the pins file is not the one of the release')
    for x in lines(pins):
        h, p = x.split(None, 1)
        p = os.path.join(b, p.lstrip('*'))
        need(os.path.isfile(p) and sha(p) == h, 'a pinned file differs: %s' % p)
    stopped = [os.path.basename(p) for p in glob.glob(glob.escape(b + '/records/watch_v8') + '/receipts_*.txt')
               if 'RECEIPTS STOP' in lines(p)]
    need(not stopped, 'a receipt check said STOP: %s' % stopped)
    pids = running(b)
    need(not pids, 'a watch of this directory is already running: %s' % pids)
    print('START_GATE OK', flush=True)
    return 0


if __name__ == '__main__':
    try:
        code = main(sys.argv)
    except Refused as exc:
        print('START_REFUSED %s' % exc, flush=True)
        code = 8
    except Exception as exc:
        print('START_REFUSED %s: %s' % (type(exc).__name__, exc), flush=True)
        code = 8
    sys.exit(code)
