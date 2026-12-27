"""Every path below my scratch folder that a review report, a refutation or a delivered text names: is it there, what is it. Also the json files in review folders that are no part of a run."""
import json, os, re, sys
from collections import Counter
from pathlib import Path
S = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad'); C = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1')
M = Path(__file__).resolve().parent.parent
src = sorted((C / 'workflows').glob('*.json')) + sorted((C / 'subagents/workflows').glob('*/journal.jsonl')) + [p for p in (S / 'w').rglob('*.md') if 'review' in p.name] + [p for p in (S / 'w').glob('review41*/*.txt')]
src += [p for d in ('first_read_final', 'first_read_parent', 'first_read_fields') for p in (M / d).glob('*.md')] + [p for d in ('first_read_final', 'first_read_parent') for p in (M / d / 'records').rglob('*.txt')]
pat = re.compile(r'424216203035[/\\]+scratchpad((?:[/\\]+[A-Za-z0-9_.,=+%~-]+)+)')
named = Counter()
for p in src:
    for x in pat.findall(p.read_text('utf-8', 'replace')):
        named[re.sub(r'[/\\]+', '/', x).strip('/').rstrip('.,')] += 1
print('sources', len(src), 'paths named', len(named))
f, d, no = [], [], []
for k in named:
    q = S / k
    (f if q.is_file() else d if q.is_dir() else no).append(k)
print('files', len(f), 'folders', len(d), 'not there (or cut)', len(no))
print('files by kind', Counter(os.path.splitext(k)[1].lower() for k in f).most_common(12), 'MB %.1f' % (sum((S / k).stat().st_size for k in f) / 1e6))
big = [(round((S / k).stat().st_size / 1e6, 1), k) for k in f if (S / k).stat().st_size > 1e6]
print('files above 1 MB', sorted(big, reverse=True)[:20])
print('not there', no[:40])
(M / 'scratch_1224/named_files.txt').write_text('\n'.join(sorted(f)) + '\n', 'utf-8')
js = []
for r in [p for p in (S / 'w').iterdir() if re.search(r'review|_rev\d', p.name) and p.is_dir()]:
    for a, _, fs in os.walk(r):
        if re.search(r'[/\\](root|issue|admin|records|orders|inputs|labels|ledgers|tables|index|set|private|joint|store|spare|code|fit29)([/\\]|$)', a[len(str(r)):]): continue
        js += [(os.path.join(a, x), os.path.getsize(os.path.join(a, x))) for x in fs if x.endswith(('.json', '.jsonl'))]
print('json outside of runs in review folders', len(js), 'MB %.1f' % (sum(b for _, b in js) / 1e6), Counter(os.path.basename(p) for p, _ in js).most_common(25))
for p in sorted((C / 'subagents').glob('agent-*.meta.json')):
    print(p.name, p.with_name(p.name.replace('.meta.json', '.jsonl')).stat().st_size, p.read_text('utf-8')[:200])
