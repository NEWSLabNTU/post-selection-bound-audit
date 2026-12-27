"""finish.sh with the sorted comparison, and the text on the review with its numbers."""
from pathlib import Path
K = Path(__file__).resolve().parent
p = K / 'r4mine/finish.sh'
t = p.read_text('utf-8')
old = "wait\n$PY prog/compare_live.py A"
assert t.count(old) == 1
t = t.replace(old, "$PY prog/sort_B.py two.jsonl $R/full/base_W.jsonl two_W.jsonl > $O/closing_with_the_two_sorted.txt 2>&1 &\nwait\n$PY prog/compare_live.py A")
p.write_text(t, 'utf-8', newline='\n')
p = K / 'ed_rev.py'
t = p.read_text('utf-8')
for old, new in (
    ("for n in ('closing_two_versions', 'closing_with_the_two', 'live_two_versions', 'live_with_the_two'):", "for n in ('closing_two_versions', 'live_two_versions', 'live_with_the_two'):"),
    ("E = lambda n:", """s = (O / 'closing_with_the_two_sorted.txt').read_text('utf-8').splitlines()
nat, hand = (tuple(map(int, re.match(r'.*: compared (\\d+), the same (\\d+), different (\\d+)$', x).groups())) for x in s[:2])
kinds = [x.split('|') for x in s if re.match(r' *\\d+  natural \\|', x) and not x.endswith('| the same')]
print('natural', nat, 'by hand', hand, kinds)
assert s[2] == 'not there 0' and all(x[1].strip() == 'names in unlogged' for x in kinds)
E = lambda n:"""),
    ("给这两份新记录加上各种毛病，补交接 %s 种、活着 %s 种，问不问人、放行哪一份都不变 %s%s。用的是造的小记录，验收由替身回答。", "再给这两份新记录加上各种毛病：活着 %s 种，全不变 %s；补交接 %s 种，问不问人、放行哪一段都不变，其中 %s 种的问句里多点了一份登记要的记录没有日志行，点得对 %s。只有把别处的同名文件手工拷进来，才会改变结果；看守说明里写了不许拷。用的是造的小记录，验收由替身回答。"),
    ("c('closing_with_the_two'), c('live_with_the_two'), E('closing_with_the_two'), E('live_with_the_two'))", "c('live_with_the_two'), E('live_with_the_two'), format(nat[0], ','), nat[2], '{{E first_read_two_kept/records/review4/closing_with_the_two_sorted.txt | %s}}' % s[0])"),
):
    assert t.count(old) == 1, (t.count(old), old[:60])
    t = t.replace(old, new)
p.write_text(t, 'utf-8', newline='\n')
b = K.parent / 'cand/watch_r5_body.md'
t = b.read_text('utf-8')
old = '也不把别的文件夹里的同名记录拷过来。'
assert t.count(old) == 1
b.write_text(t.replace(old, '也不把别的文件夹里的同名记录拷过来（拷了，收尾会说 `records_changed`，或者换一段交接）。'), 'utf-8', newline='\n')
