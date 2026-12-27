"""PC only: two edits of my own draft replay243.py before its first run: listing functions moved to tree243.py; a card reading that fails is waited out."""
from pathlib import Path
p = Path(__file__).with_name('replay243.py'); s = p.read_text('utf-8')


def once(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:60]); s = s.replace(a, b)


i = s.index('def tree():'); j = s.index('def smi(*q):')
s = s[:i] + s[j:]
once("assert MODE in ('card', 'marker')", "sys.path.insert(0, str(D / 'code'))\nfrom tree243 import tree, changed  # noqa: E402\nassert MODE in ('card', 'marker')")
once("def card(): return int(smi('--query-gpu=memory.free')[0]), {int(x.split(',')[0]): int(x.split(',')[1]) for x in smi('--query-compute-apps=pid,used_memory')}",
     "def card():  # (free MiB, {pid: MiB}); (-1, {}) when the card cannot be read\n    try: return int(smi('--query-gpu=memory.free')[0]), {int(x.split(',')[0]): int(x.split(',')[1]) for x in smi('--query-compute-apps=pid,used_memory')}\n    except (OSError, ValueError, IndexError, subprocess.TimeoutExpired): return -1, {}")
once("before = tree();", "ROOTS = (J, E, S8, R); before = tree(ROOTS);")
once("c = changed(before, tree());", "c = changed(before, tree(ROOTS));")
p.write_text(s, 'utf-8', newline='\n') if False else p.open('w', encoding='utf-8', newline='\n').write(s)
print('edited')
