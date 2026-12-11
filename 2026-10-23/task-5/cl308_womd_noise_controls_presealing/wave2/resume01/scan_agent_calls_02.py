"""Rules 12 and 13 over subagent transcripts, which scan_commands_since.py does not see (it reads the main transcript).

Supersedes scan_agent_calls.py, which is kept unchanged (note 02 r2 B, supplement 01 item 1).
Why, from diag_agent_scan.py's raw output, written before this runs: the stored prompt indents every line by two spaces
and stores a blank line as two spaces.  So (a) each listed path carried two leading spaces and matched no Read path;
(b) the list never ended at an empty line and took in the rest of the prompt.  Change: the list is the stripped lines
after the marker, up to the first line that is blank after stripping.  Every call is still compared, by the same rule;
no expected value changes; (b) makes the allowed set smaller.

usage: scan_agent_calls_02.py WORKFLOW_DIR   the directory the Workflow tool named; its agent-*.jsonl files, no recursion
Prints every tool call of every agent.  A call is OUTSIDE unless it is StructuredOutput, or Read of a file listed in
that agent's own prompt after "FILES YOU MAY READ:".  For an OUTSIDE call the result's length is printed, not its text.
Exit 1 if any call is OUTSIDE or no transcript is found.
"""
import collections
import hashlib
import itertools
import json
import pathlib
import re
import sys

if len(sys.argv) != 2:
    sys.exit('usage')
paths = sorted(pathlib.Path(sys.argv[1]).glob('agent-*.jsonl'))


def norm(p):
    return str(p).replace('/', '\\').lower()


count, outside = collections.Counter(), []
for path in paths:
    data = path.read_bytes()
    allowed, calls, results = None, [], {}
    for line in data.decode('utf-8', 'replace').splitlines():
        try:
            r = json.loads(line)
        except ValueError:
            continue
        c = (r.get('message') or {}).get('content')
        if isinstance(c, str):
            c = [{'type': 'text', 'text': c}]
        if not isinstance(c, list):
            continue
        for x in c:
            if not isinstance(x, dict):
                continue
            if x.get('type') == 'text' and allowed is None and 'FILES YOU MAY READ:' in x.get('text', ''):
                block = x['text'].split('FILES YOU MAY READ:\n', 1)[1].split('\n')
                allowed = {norm(n.strip()) for n in itertools.takewhile(lambda n: n.strip(), block)}
            elif x.get('type') == 'tool_use':
                calls.append((r.get('timestamp'), x['name'], x.get('input', {}), x['id']))
            elif x.get('type') == 'tool_result':
                results[x.get('tool_use_id')] = len(str(x.get('content')))
    print('#', path.name, hashlib.sha256(data).hexdigest(), 'allowed files', len(allowed or ()), 'calls', len(calls))
    for ts, name, args, uid in calls:
        ok = name == 'StructuredOutput' or (name == 'Read' and norm(args.get('file_path', '')) in (allowed or ()))
        count[name] += 1
        what = args.get('file_path', '') if name == 'Read' else ('' if ok else json.dumps(args, ensure_ascii=False)[:300])
        print('  ', 'listed ' if ok else 'OUTSIDE', ts, name, what, '' if ok else 'result length %s' % results.get(uid))
        if not ok:
            outside.append((path.name, ts, name))
print('transcripts', len(paths), 'calls', json.dumps(dict(sorted(count.items()))), 'outside', len(outside))
print('not covered: what an agent was shown inside its prompt; tool text an agent saw without a tool call')
sys.exit(1 if outside or not paths else 0)
