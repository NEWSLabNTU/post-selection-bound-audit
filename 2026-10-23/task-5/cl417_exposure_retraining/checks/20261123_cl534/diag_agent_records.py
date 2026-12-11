"""Note 02 B diagnostic for audit_review_agents.py's parse failure: the raw shape of each agent record's user messages.  Prints values only; no verdict.

usage: python -I -B diag_agent_records.py TRANSCRIPT_DIR"""
import json, os, re, sys

folder = sys.argv[1]
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
for name in sorted(os.listdir(folder)):
    print('NAME', name)
    if not re.fullmatch(r'agent-[0-9a-z-]+\.jsonl', name):
        continue
    with open(os.path.join(folder, name), encoding='utf-8', errors='replace') as f:
        for no, ln in enumerate(f, 1):
            if not ln.strip():
                continue
            r = json.loads(ln)
            c = (r.get('message') or {}).get('content')
            if r.get('type') != 'user':
                if no <= 4:
                    print('  line %d type=%s' % (no, r.get('type')))
                continue
            parts = [c] if isinstance(c, str) else [x.get('text', '') for x in c or [] if isinstance(x, dict) and x.get('type') == 'text']
            for k, t in enumerate(parts):
                print('  line %d user part=%d chars=%d marker_at=%d tools_at=%d meta=%s head=%r' % (
                    no, k, len(t), t.find('For you the named scope is EXACTLY'), t.find('- Tools allowed'), r.get('isMeta'), t[:420]))
