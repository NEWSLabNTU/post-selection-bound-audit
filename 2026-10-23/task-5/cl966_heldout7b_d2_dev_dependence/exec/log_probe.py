"""CL966 supplement 02 step 3: digest and entry-number structure of the dev truth access log, WITHOUT printing entry
text.  Prints sha256, bytes, line count, whether the file ends with a newline, and for heading lines (starting with
'#') and table rows (starting with '|') only counts plus a masked shape of the last three of each: every letter
becomes 'a', every other non-ASCII character becomes 'X', digits and punctuation are kept (so entry numbers and the
column layout are visible, words are not).
usage: python -I -B log_probe.py LOG_PATH
"""
import hashlib
import sys


def mask(s):
    out = []
    for ch in s:
        if ch.isascii() and ch.isalpha():
            out.append('a')
        elif not ch.isascii():
            out.append('X')
        else:
            out.append(ch)
    return ''.join(out)[:120]


def main(p):
    b = open(p, 'rb').read()
    print('sha256', hashlib.sha256(b).hexdigest())
    print('bytes', len(b), 'ends_with_newline', b.endswith(b'\n'), 'crlf', b'\r\n' in b)
    lines = b.decode('utf-8').replace('\r\n', '\n').split('\n')
    print('lines', len(lines))
    heads = [(i + 1, l) for i, l in enumerate(lines) if l.startswith('#')]
    rows = [(i + 1, l) for i, l in enumerate(lines) if l.startswith('|')]
    print('heading lines', len(heads), 'table rows', len(rows))
    for i, l in heads[-3:]:
        print('head', i, mask(l))
    for i, l in rows[-3:]:
        print('row ', i, mask(l))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
