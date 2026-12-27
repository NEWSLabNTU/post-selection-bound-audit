# -*- coding: utf-8 -*-
"""Compare the ledger after a write with the snapshot before it and with the payload files.
Usage: verify_doc.py doc_after.json NAME=after_paragraph_number[,NAME=...]   (TAIL_n are checked at the end)"""
import json, sys
def paras(path):
    d = json.load(open(path, encoding='utf-8'))['content']
    out = []
    for el in d['tabs'][0]['documentTab']['body']['content']:
        if 'paragraph' in el:
            p = el['paragraph']
            out.append((''.join(e.get('textRun', {}).get('content', '') for e in p['elements']).rstrip('\n'),
                        p.get('paragraphStyle', {}).get('namedStyleType'), 'bullet' in p, el['startIndex'], el['endIndex']))
    return d['revisionId'], out
rev0, before = paras('doc_before.json'); rev1, after = paras(sys.argv[1])
print('revision before', rev0[:24], '| after', rev1[:24], '| paragraphs', len(before), '->', len(after))
ins = {}; tails = []
for a in sys.argv[2:]:
    n, _, k = a.partition('=')
    if k: ins[int(k)] = n
    else: tails.append(n)
def payload(n):
    t = open('payload/%s.txt' % n, encoding='utf-8').read()
    return t
expect = []
for i, (txt, st, bl, s, e) in enumerate(before, 1):
    expect.append(('old', i, txt))
    if i in ins:
        t = payload(ins[i]); assert t.startswith('\n') and not t.endswith('\n')
        for ln in t[1:].split('\n'): expect.append((ins[i], i, ln))
# tails: appended into the final empty paragraph
assert before[-1][0] == ''
for n in tails:
    t = payload(n); assert t.startswith('\n') and t.endswith('\n')
    for ln in t[1:-1].split('\n'): expect.append((n, 0, ln))
    expect.append((n, 0, ''))
ok = len(expect) == len(after); bad = 0
for j, (ex, got) in enumerate(zip(expect, after)):
    if ex[2] != got[0]:
        bad += 1
        if bad <= 8:
            a, b = ex[2], got[0]
            k = next((x for x in range(min(len(a), len(b))) if a[x] != b[x]), min(len(a), len(b)))
            print('MISMATCH para', j + 1, ex[0], 'at char', k, '| expected', repr(a[max(0, k - 20):k + 30]), '| got', repr(b[max(0, k - 20):k + 30]))
print('expected paragraphs', len(expect), 'actual', len(after), 'mismatches', bad)
new = [(j + 1, after[j]) for j, ex in enumerate(expect[:len(after)]) if ex[0] != 'old']
styles = {(g[1], g[2]) for _, g in new}
print('inserted paragraphs', len(new), 'styles of inserted paragraphs', styles)
heads = [(j, g[0][:40]) for j, g in new if g[0][:5] in ('2026-',)]
print('entry heads:'); [print('  ', j, h) for j, h in heads[:40]]
print('RESULT', 'PASS' if ok and bad == 0 else 'FAIL')
