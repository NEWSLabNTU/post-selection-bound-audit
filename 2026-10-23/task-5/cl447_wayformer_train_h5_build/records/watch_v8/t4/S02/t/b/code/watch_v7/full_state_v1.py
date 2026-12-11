#!/usr/bin/env python3
"""CL447 watch v7: this round's complete remote stderr, from the wrapper's own log (ruling 512128de, section 2 item 1).

ssh_log.py passes on only the tail of stderr, and logs all of it in ssh_log/<n>_<host>/stderr.txt with a SHA in meta.json.
Nothing is judged here: the bytes are handed to the unchanged checks only if every one of these holds, else exit 2:

  L  this round's captured stdout has exactly one "[ssh_log] #n host=... rc=..." line, and its host is 243
  E  the log entry named by that line exists; its meta.json has the same n, host 243, and the same rc
  H  SHA-256 of stderr.txt (and of stdout.txt) equals meta.json's
  R  the entry is this round's: the captured stdout is that stdout.txt followed by that line, and the captured stderr is
     the end of that stderr.txt, both as the wrapper's text-mode writes render them (line ends aside)

argv: <phase_b dir> <captured stdout> <captured stderr> <full state out>
exit 0 written, 2 refused (nothing written)
"""
import hashlib
import json
import locale
import os
import re
import sys

sys.dont_write_bytecode = True
HOST = '10.4.42.243'
LINE = re.compile(r'^\[ssh_log\] #([1-9]\d*) host=(\S+) rc=(\S+)$')


class Refused(Exception):
    pass


def pipe_encoding():
    env = os.environ.get('PYTHONIOENCODING', '').split(':')[0]
    return env or locale.getpreferredencoding(False)


def norm(text):
    return text.replace('\r', '')


def need(ok, what):
    if not ok:
        raise Refused(what)


def full_state(phase_b, captured_out, captured_err):
    enc = pipe_encoding()
    out = norm(captured_out.decode(enc, 'replace'))
    marks = [x for x in out.split('\n') if x.startswith('[ssh_log]')]
    need(len(marks) == 1, 'L: %d "[ssh_log]" lines in this round\'s output, expected 1' % len(marks))
    m = LINE.match(marks[0])
    need(m, 'L: the "[ssh_log]" line is not as the wrapper writes it')
    n, host, rc = int(m.group(1)), m.group(2), m.group(3)
    need(host == HOST, 'L: the line names host %s, not 243' % host)
    entry = os.path.join(phase_b, 'ssh_log', '%04d_%s' % (n, HOST))
    need(os.path.isdir(entry), 'E: no log entry #%d for 243' % n)
    part = {}
    for name in ('meta.json', 'stderr.txt', 'stdout.txt'):
        path = os.path.join(entry, name)
        need(os.path.isfile(path), 'E: %s is absent from entry #%d' % (name, n))
        with open(path, 'rb') as f:
            part[name] = f.read()
    meta = json.loads(part['meta.json'].decode('utf-8'))
    need(meta.get('host') == HOST, 'E: meta.json host is %r, not 243' % meta.get('host'))
    need(meta.get('n') == n, 'E: meta.json n is %r, the line says %d' % (meta.get('n'), n))
    need(str(meta.get('rc')) == rc, 'E: meta.json rc is %r, the line says %s' % (meta.get('rc'), rc))
    for name in ('stderr', 'stdout'):
        got = hashlib.sha256(part[name + '.txt']).hexdigest()
        need(got == meta.get(name + '_sha256'), 'H: %s.txt SHA-256 differs from meta.json' % name)

    def rendered(raw):
        return norm(raw.decode('utf-8', 'replace').encode(enc, 'backslashreplace').decode(enc, 'replace'))

    need(out == rendered(part['stdout.txt']) + '\n' + marks[0] + '\n',
         'R: this round\'s stdout is not stdout.txt of entry #%d' % n)
    tail, whole = norm(captured_err.decode(enc, 'replace')), rendered(part['stderr.txt'])
    need(whole.endswith(tail) and (tail != '' or whole == ''),
         'R: this round\'s stderr is not the end of stderr.txt of entry #%d' % n)
    return n, rc, part['stderr.txt']


def main(argv):
    try:
        phase_b, out_path, err_path, dst = argv[1:5]
        with open(out_path, 'rb') as f:
            captured_out = f.read()
        with open(err_path, 'rb') as f:
            captured_err = f.read()
        n, rc, raw = full_state(phase_b, captured_out, captured_err)
        with open(dst, 'xb') as f:
            f.write(raw)
    except Refused as exc:
        print('REFUSED %s' % exc)
        return 2
    except Exception as exc:
        print('REFUSED %s: %s' % (type(exc).__name__, exc))
        return 2
    print('STATE_SOURCE ssh#%d host=%s rc=%s bytes=%d passed_on=%d sha256=%s'
          % (n, HOST, rc, len(raw), len(captured_err), hashlib.sha256(raw).hexdigest()))
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
