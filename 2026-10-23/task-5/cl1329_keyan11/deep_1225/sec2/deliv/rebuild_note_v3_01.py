"""Own tool (research 11, 2026-12-25 22:00): rebuild the note text I was sent (digest 7d7475b5) from this session's own
transcript, because the note file was rewritten in place at 21:47 (digest f5477f2b).  Looks for tool results that
contain the note's first line, strips cat -n / Read line prefixes, tries LF and CRLF, with and without a final newline,
and writes the candidate whose SHA-256 equals the target.  Writes nothing when no candidate matches.
usage: python -I -B rebuild_note_v3_01.py <transcript.jsonl> <out file>"""
import hashlib
import json
import os
import re
import sys

TARGET = '7d7475b55d0bf87f47b87bdf04c3b40b6867287cd0576c6ca7efb9b25b52949e'
HEAD = '# 给统筹转科研（11）：做深第一批已收'
PFX = re.compile(r'^ *(\d+)[\t→](.*)$')


def texts(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from texts(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from texts(v)


def candidates(t):
    i = t.find(HEAD)
    if i < 0:
        return
    lines = t.replace('\r\n', '\n').split('\n')
    # numbered form
    num = []
    for ln in lines:
        m = PFX.match(ln)
        if m:
            num.append((int(m.group(1)), m.group(2)))
    if num:
        start = [k for k, (n, s) in enumerate(num) if s.startswith(HEAD)]
        for s0 in start:
            seq, want = [], num[s0][0]
            for n, s in num[s0:]:
                if n != want:
                    break
                seq.append(s)
                want += 1
            yield 'numbered', seq
    # plain form (cat output)
    plain = t[i:].replace('\r\n', '\n').split('\n')
    yield 'plain', plain


def main(argv):
    src, out = argv
    seen = 0
    with open(src, encoding='utf-8') as f:
        for row in f:
            if HEAD not in row:
                continue
            try:
                obj = json.loads(row)
            except ValueError:
                continue
            for t in texts(obj):
                for kind, seq in candidates(t):
                    seen += 1
                    for cut in range(len(seq), max(0, len(seq) - 40), -1):
                        body = seq[:cut]
                        for nl in ('\n', '\r\n'):
                            for tail in ('', nl):
                                b = (nl.join(body) + tail).encode('utf-8')
                                if hashlib.sha256(b).hexdigest() == TARGET:
                                    if os.path.lexists(out):
                                        raise SystemExit('STOP output exists')
                                    with open(out, 'xb') as g:
                                        g.write(b)
                                    print('MATCH', kind, 'lines', cut, 'eol', repr(nl), 'tail', repr(tail),
                                          'bytes', len(b), TARGET)
                                    return 0
    print('NO_MATCH candidates', seen)
    return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
