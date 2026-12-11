"""Diagnostic for records/s17_agent_scope_1.txt: raw values only, no judgement.  Prints, per agent transcript, the record types of the first
lines and the shape and opening of every user record that holds the text "Files:".  Scope: that run's transcript directory, not recursive.
usage: python -B checks/s17_agent_scope_diag_v1.py WORKFLOW_TRANSCRIPT_DIR"""
import json
import pathlib
import sys

for path in sorted(pathlib.Path(sys.argv[1]).glob('agent-*.jsonl'))[:2]:
    print('FILE %s' % path.name)
    for n, line in enumerate(path.read_text(encoding='utf-8').splitlines()):
        r = json.loads(line)
        c = (r.get('message') or {}).get('content')
        if n < 4:
            print(' RECORD %d type=%s isMeta=%s keys=%s content=%s' % (n, r.get('type'), r.get('isMeta'), sorted(r)[:30], type(c).__name__))
        if r.get('type') != 'user':
            continue
        t = c if isinstance(c, str) else ''.join(x.get('text', '') for x in c or [] if x.get('type') == 'text')
        i = t.find('Files:')
        if i >= 0:
            print(' FILES_AT record=%d isMeta=%s offset=%d len=%d before=%r after=%r' % (n, r.get('isMeta'), i, len(t), t[max(i - 40, 0):i], t[i:i + 260]))
        elif n < 4 and t:
            print(' TEXT record=%d len=%d head=%r' % (n, len(t), t[:200]))
