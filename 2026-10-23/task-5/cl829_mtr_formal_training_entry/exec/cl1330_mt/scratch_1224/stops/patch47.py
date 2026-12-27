import sys
from pathlib import Path
p = Path(sys.argv[1]); t = p.read_text('utf-8')
def one(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
one("def mark(m):\n    t = line(m)[:70].rstrip('\\\\ ')\n    n = sum(t in x for x in text[m.rsplit(':', 1)[0]])\n    k = 1 + sum(t in x for x in text[m.rsplit(':', 1)[0]][:int(m.rsplit(':', 1)[1]) - 1])\n    return m.rsplit(':', 1)[0], t, n, k\n", "")
one("        f, t, n, k = mark(e['members'][0])\n", "")
i = t.index("        tag = "); j = t.index("\n", i) + 1
t = t[:i] + t[j:]
one("'|%s|%s：%s。%s %s|%s|", "'|%s|%s：%s。%s|%s|")
one("e['meaning'], tag, e['source']", "e['meaning'], e['source']")
one("places(e['members']), '`'", "places(e['members'] or e['places']), '`'")
one("out.write_text('\\n'.join(say)", "out.write_text('# 开标签以后会停的检查，长表\\n\\n短表在交付的附表里，编号相同。条件照抄程序；磁盘、内存、进程和程序自查的行只在 STOPS_FINAL.tsv 里。\\n\\n' + '\\n'.join(say)")
p.write_text(t, 'utf-8', newline='\n')
