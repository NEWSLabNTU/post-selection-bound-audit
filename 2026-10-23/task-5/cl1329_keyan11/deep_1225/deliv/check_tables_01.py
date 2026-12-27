"""Own tool (research 11, 2026-12-25): every Markdown table in a file has the same cell count on all its rows.
usage: python -I -B check_tables_01.py <file.md>"""
import sys
lines = open(sys.argv[1], encoding='utf-8').read().split('\n')
bad, tables, cur = 0, 0, []
for i, l in enumerate(lines + [''], 1):
    if l.startswith('|'):
        cur.append((i, l.count('|') - 1))
        continue
    if cur:
        tables += 1
        n = cur[0][1]
        for j, c in cur:
            if c != n:
                bad += 1
                print('BAD line %d cells %d header %d' % (j, c, n))
        cur = []
print('TABLES %d BAD_ROWS %d' % (tables, bad))
sys.exit(1 if bad else 0)
