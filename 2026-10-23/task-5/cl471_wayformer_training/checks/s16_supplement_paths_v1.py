"""CL543 agent-review question: the paths of CL471 supplements 01-03, taken from this session's own record file.
Scope (rule 13 and its application note): exactly one named file, this session's transcript; only user-typed messages are looked at, and only
file names that match are printed.  No directory is listed or searched.
usage: python s16_supplement_paths_v1.py TRANSCRIPT_JSONL"""
import json
import pathlib
import re
import sys

seen = {}
pattern = re.compile(r'[A-Za-z]:\\[^\s`<>"]+?SUPPLEMENT[^\s`<>"]*?\.md')
with open(sys.argv[1], encoding='utf-8') as f:
    for n, raw in enumerate(f, 1):
        rec = json.loads(raw)
        if rec.get('type') != 'user' or rec.get('isMeta') or rec.get('isCompactSummary') or 'toolUseResult' in rec:
            continue
        c = (rec.get('message') or {}).get('content')
        texts = [c] if isinstance(c, str) else [x.get('text', '') for x in c or [] if x.get('type') == 'text']
        for t in texts:
            for p in pattern.findall(t):
                seen.setdefault(p, n)
for p, n in sorted(seen.items(), key=lambda kv: kv[1]):
    print('PATH transcript_line=%d exists=%s %s' % (n, pathlib.Path(p).is_file(), p))
print('SUPPLEMENT_PATHS %d' % len(seen))
