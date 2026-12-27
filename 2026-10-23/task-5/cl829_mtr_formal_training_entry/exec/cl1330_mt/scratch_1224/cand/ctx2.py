"""Own transcript: short pieces around the words that name lines 79 and 142 of the watch page."""
import re, sys
p = 'C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1.jsonl'
seen = set()
for i, line in enumerate(open(p, encoding='utf-8'), 1):
    if i < 66000:
        continue
    for m in re.finditer(r'(第 79 行|r2\.md:79|r2\.md:142|第 142 行|看守说明:79|WATCH:79|WATCH:142|看守说明第 79|79 和 142|:79 |:142 )', line):
        s = line[max(0, m.start() - 350):m.end() + 350]
        k = s[300:420]
        if k in seen:
            continue
        seen.add(k)
        print(i, '...', s.replace('\\n', ' / '), '\n')
    if len(seen) > 9:
        break
