"""CL1041: the two K31 English sentences of contract r3 draft 3 against the A04 originals.

Reads A04 frozen lines 244 and 248 and draft lines 140 and 141.  The draft block must hold the two sentences and
nothing else; each draft sentence must equal the A04 sentence after exactly one substitution (14L -> 31L in the
first, the square-root sign followed by 14 -> the square-root sign followed by 31 in the second).
Prints observed beside expected for every check.  Exit 0 only if every check passes.
"""
import hashlib
import sys

T5 = sys.argv[1]
A04 = T5 + r'\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md'
DRAFT = T5 + r'\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md'
OPEN, CLOSE = '<!-- [C211] --><pre>', '</pre><!-- [C212] -->'
QUOTE = '   > '
bad = 0


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def check(name, observed, expected):
    global bad
    ok = observed == expected
    bad += not ok
    print('%s %s | observed: %r | expected: %r' % ('OK  ' if ok else 'FAIL', name, observed, expected))


def lines(p):
    return open(p, encoding='utf-8', newline='').read().split('\n')


print('A04 sha256', sha(A04))
print('DRAFT sha256', sha(DRAFT))
a, d = lines(A04), lines(DRAFT)
a1, a2 = a[243].rstrip('\r'), a[247].rstrip('\r')
d1, d2 = d[139].rstrip('\r'), d[140].rstrip('\r')
check('A04 line 244 is a quoted line', a1.startswith(QUOTE), True)
check('A04 line 248 is a quoted line', a2.startswith(QUOTE), True)
check('draft line 140 opens the block', d1.startswith(OPEN), True)
check('draft line 141 closes the block', d2.endswith(CLOSE), True)
o1, o2 = a1[len(QUOTE):], a2[len(QUOTE):]
s1, s2 = d1[len(OPEN):], d2[:len(d2) - len(CLOSE)]
check('count of 14L in A04 sentence 1', o1.count('14L'), 1)
check('count of sqrt-14 in A04 sentence 2', o2.count('√14'), 1)
check('draft sentence 1', s1, o1.replace('14L', '31L'))
check('draft sentence 2', s2, o2.replace('√14', '√31'))
check('markup or tag characters inside the block', sum((s1 + s2).count(c) for c in '<>[C'.replace('C', '')) - (s1 + s2).count('[single-object / all-object]'), 0)
check('claim tag inside the block', '[C' in (s1 + s2), False)
check('quotation marks inside the block', sum((s1 + s2).count(c) for c in '"“”'), 0)
check('pre blocks in the draft', sum(x.count('<pre>') for x in d), 1)
print('FAIL count:', bad)
sys.exit(1 if bad else 0)
