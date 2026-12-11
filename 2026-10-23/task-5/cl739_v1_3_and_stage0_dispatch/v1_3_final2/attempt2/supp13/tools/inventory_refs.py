"""CL739 supp 13 own tool (inventory, not a check): list every `file.py:N` / `:N` reference in a record, with the
record line, and every colon-number occurrence outside backticks (to be looked at by hand).
usage: python -I -B inventory_refs.py RECORD"""
import re
import sys

REF = re.compile(r'`((?:[\w./-]+\.py)?):(\d+)`')
ANY = re.compile(r'(?<![\d:])(?:[\w./-]+\.py)?:(\d+)')
sys.stdout.reconfigure(encoding='utf-8')

text = open(sys.argv[1], encoding='utf-8').read().split('\n')
n = 0
for i, line in enumerate(text, 1):
    spans = []
    for m in REF.finditer(line):
        n += 1
        spans.append(m.span())
        lo = max(0, m.start() - 30)
        print('REF\tL%d\tc%d\t%s\t%s\t...%s' % (i, m.start(), m.group(1) or '-', m.group(2), line[lo:m.start()].replace('\t', ' ')))
    for m in ANY.finditer(line):
        if not any(a <= m.start() < b for a, b in spans):
            print('OTHER\tL%d\tc%d\t%r\t...%s' % (i, m.start(), m.group(0), line[max(0, m.start() - 20):m.end() + 10]))
print('refs=%d' % n)
