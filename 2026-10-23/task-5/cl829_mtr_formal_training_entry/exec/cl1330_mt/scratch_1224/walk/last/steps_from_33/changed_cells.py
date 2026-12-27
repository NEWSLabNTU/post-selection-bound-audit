"""Shows, for each changed line of the walk page, only the words that are new. Reads one named diff file; writes nothing."""
import difflib, re, sys
lines = open(sys.argv[1], encoding='utf-8').read().split('\n')
first, last = int(sys.argv[2]), int(sys.argv[3])
strip = lambda s: re.sub(r' ?\[[CN]\d+\]', '', s)
hunk = None
hunks = []
for x in lines:
    if re.match(r'^\d+(,\d+)?[acd]\d+(,\d+)?$', x):
        hunk = [x, [], []]; hunks.append(hunk)
    elif x.startswith('< '): hunk[1].append(strip(x[2:]))
    elif x.startswith('> '): hunk[2].append(strip(x[2:]))
for h, old, new in hunks:
    n = int(re.split('[acd]', h)[1].split(',')[0])
    if not first <= n <= last: continue
    print('=====', h)
    pairs = list(zip(old, new)) if len(old) == len(new) else [('\n'.join(old), '\n'.join(new))]
    for k, (a, b) in enumerate(pairs):
        if a == b: continue
        print('--- line', n + k, '|', b[:60])
        s = difflib.SequenceMatcher(None, a, b, autojunk=False)
        for tag, i, j, p, q in s.get_opcodes():
            if tag != 'equal' and (a[i:j].strip() or b[p:q].strip()):
                print('   %s: [%s] -> [%s]   after "%s"' % (tag, a[i:j], b[p:q], b[max(0, p - 14):p]))
