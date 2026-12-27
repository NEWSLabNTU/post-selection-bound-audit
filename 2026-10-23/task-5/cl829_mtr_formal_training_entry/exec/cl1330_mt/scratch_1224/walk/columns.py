"""Every table of a page: do all its rows have the same number of cells as its header line."""
import sys
bad = 0
for name in sys.argv[1:]:
    head, tables, inside = None, 0, False
    for k, line in enumerate(open(name, encoding='utf-8'), 1):
        if line.startswith('```'):
            inside = not inside
        if inside or not line.startswith('|'):
            head = None
            continue
        n = line.count('|')
        if head is None:
            head, tables = n, tables + 1
        elif n != head:
            bad += 1
            print('WRONG', name, 'line', k, 'observed', n, 'expected', head, line[:60].rstrip())
    print(name, 'tables', tables)
print('RESULT', 'bad %d' % bad)
sys.exit(bad > 0)
