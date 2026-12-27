"""Split the step-0 inventory output (research 11, 2026-12-25).
Writes a copy in which every SIG / ARR line of a DT_ label is dropped (those lines carry DenseTNT per-field counts,
e.g. the non-null count of S_action, i.e. DenseTNT's S acting count; DenseTNT values go only to the main-line board).
In their place one line per DT_ label: 'DTHIDDEN <label> lines=<n>'.  All other lines are copied unchanged.
Prints nothing taken from a dropped line.
usage: python -I -B inv_split_dt_01.py <raw inventory> <output copy>"""
import sys

src, dst = sys.argv[1], sys.argv[2]
lines = open(src, encoding='utf-8', errors='strict').read().split('\n')
out, hidden, order = [], {}, []
for l in lines:
    p = l.split(' ', 2)
    if len(p) >= 2 and p[0] in ('SIG', 'ARR') and p[1].startswith('DT_'):
        if p[1] not in hidden:
            hidden[p[1]] = 0
            order.append(p[1])
            out.append('DTHIDDEN %s lines=@%s@' % (p[1], p[1]))
        hidden[p[1]] += 1
        continue
    out.append(l)
text = '\n'.join(out)
for lab in order:
    text = text.replace('lines=@%s@' % lab, 'lines=%d' % hidden[lab])
with open(dst, 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print('KEPT %d DROPPED %d LABELS %s' % (len(out) - len(order), sum(hidden.values()), ' '.join(order)))
