"""CL534: since when does nvidia-smi on 142 print "infoROM is corrupted" in this task's own saved outputs?
Scope (rule 13 note, item 3): this task's ssh wrapper log, remote/ssh142_log/<n>/{stdout,stderr}.txt, opened by name.  Nothing else.
Not covered: calls of other tasks, and calls whose script discarded nvidia-smi's output or used the query form (which may not print it)."""
import json
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
hits, scanned, tables = [], 0, []
for d in sorted((H / 'remote/ssh142_log').iterdir()):
    if not re.match(r'^\d{4}_', d.name) or not (d / 'meta.json').is_file():
        continue
    scanned += 1
    start = json.loads((d / 'meta.json').read_text(encoding='utf-8'))['start']
    text = ''.join((d / n).read_bytes().decode('utf-8', 'replace') for n in ('stdout.txt', 'stderr.txt') if (d / n).is_file())
    if '| NVIDIA-SMI ' in text:
        tables.append((d.name, start, 'infoROM is corrupted' in text))
    for line in text.splitlines():
        if 'infoROM is corrupted' in line:
            hits.append((d.name, start, line.strip()))
print('scanned=%d full_tables=%d hits=%d' % (scanned, len(tables), len(hits)))
for t in tables:
    print('TABLE %s %s warning=%s' % t)
for h in hits:
    print('HIT %s %s %s' % h)
