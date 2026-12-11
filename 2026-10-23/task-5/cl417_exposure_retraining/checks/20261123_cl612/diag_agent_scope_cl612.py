"""CL612, note 02 B diagnostic for agent_scope_cl612.py (run 01 flagged almost every call OUTSIDE; the prompts it read were 725 and 545
characters, far shorter than the prompts sent).  Prints, for one transcript, the raw shape of its first records: type, keys, message
role, content kind, and for each content item its type and length and its first 300 characters.  Read-only.

usage: python -I -B diag_agent_scope_cl612.py TRANSCRIPT.jsonl [N_RECORDS]"""
import json, sys

path = sys.argv[1]
n = int(sys.argv[2]) if len(sys.argv) > 2 else 6
for i, line in enumerate(open(path, encoding='utf-8')):
    if i >= n:
        break
    rec = json.loads(line)
    msg = rec.get('message') or {}
    content = msg.get('content')
    print('REC %d type=%s keys=%s role=%s content=%s' % (i, rec.get('type'), sorted(rec), msg.get('role'), type(content).__name__))
    items = [content] if isinstance(content, str) else (content or [])
    for j, c in enumerate(items):
        if isinstance(c, str):
            print('  ITEM %d str len=%d head=%r' % (j, len(c), c[:300]))
        else:
            text = c.get('text') or json.dumps(c.get('input') or c.get('content') or '', ensure_ascii=False)
            print('  ITEM %d type=%s len=%d head=%r' % (j, c.get('type'), len(text), text[:300]))
