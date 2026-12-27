"""Writes code/release41.py: the program text below with the six agreed paragraphs copied byte for byte from their two documents."""
import re
from pathlib import Path

Q = Path(__file__).resolve().parents[2]
T5 = Q.parents[3]
ruling = (T5 / 'cl1177_nine_excluded_windows_closed_and_mtr_read_release_text/RULING_CL1177_NINE_WINDOWS_CLOSED_AND_MTR_DUAL_SCORING_TEXT.md').read_text('utf-8').split('\n')
delivery = (Q.parent / 'first_read_fields/DELIVERY_FIRST_READ_SUPP02_REPLY03_SUPP04_SUPP05_SUPP06_MTR_20261223.md').read_text('utf-8').split('\n')
order = ruling[30]
assert order.startswith('> ')
order = order[2:]
five = [x for x in delivery[49:60] if re.match(r'[1-9]\. ', x)]
assert [x[:3] for x in five] == ['%d. ' % k for k in range(1, 6)]
assert not any("'" in x or '\\' in x or '\r' in x for x in five + [order])


def quoted(x, pad):
    """Cut into lines a person can read; the pieces join to the same text."""
    cut = [x[i:i + 70] for i in range(0, len(x), 70)]
    return ('\n' + pad).join("'%s'" % c for c in cut)


text = (Path(__file__).with_name('release41.txt')).read_text('utf-8')
text = text.replace('@ORDER@', quoted(order, ' ' * 17)).replace('@CONDITIONS@', (',\n' + ' ' * 14).join(quoted(x, ' ' * 14) for x in five))
assert '@' not in text
(Q / 'code/release41.py').write_text(text, 'utf-8', newline='\n')
print('written', len(text))
