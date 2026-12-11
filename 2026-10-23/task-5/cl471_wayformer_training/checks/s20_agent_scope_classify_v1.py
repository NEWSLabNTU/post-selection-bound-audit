"""(s20 copy reading records/s20_agent_scope_1.txt)  Diagnostic of records/s19_agent_scope_1.txt: for each OUTSIDE or REVIEW line, is its path named in that agent's prompt or in a later message
of the dispatching session to it (both are user turns of its transcript), or written by that agent?  Raw classification; the audit's verdicts
stand as printed there.  usage: python -B checks/s19_agent_scope_classify_v1.py MAIN_TRANSCRIPT_JSONL"""
import json
import pathlib
import re
import sys

main = pathlib.Path(sys.argv[1])
H = 'd:\\codex\\2026-10-23\\task-5\\cl471_wayformer_training'


def norm(p):
    return str(p).replace('/', '\\').rstrip('\\').lower()


audit = (pathlib.Path(__file__).resolve().parent.parent / 'records/s20_agent_scope_1.txt').read_text(encoding='utf-8').splitlines()
cache = {}
for line in audit:
    m = re.match(r'^(OUTSIDE|REVIEW) (\S+) (Read|Grep|Write) (.*)$', line)
    if not m:
        continue
    verdict, aid, tool, rest = m.groups()
    if aid not in cache:
        path = next(p for p in (main.parent / main.stem / 'subagents').rglob('agent-%s.jsonl' % aid))
        rows = [json.loads(x) for x in path.read_text(encoding='utf-8').splitlines() if x.strip()]
        text, writes = '', []
        for r in rows:
            c = (r.get('message') or {}).get('content')
            if r.get('type') == 'user' and not r.get('isMeta'):
                text += '\n' + (c if isinstance(c, str) else ''.join(x.get('text', '') for x in c or [] if x.get('type') == 'text'))
            if r.get('type') == 'assistant' and isinstance(c, list):
                for x in c:
                    if x.get('type') == 'tool_use' and x['name'] == 'Write':
                        writes.append(norm(x['input'].get('file_path', '')))
        named = {norm(H + '\\' + q) for q in re.findall(r'(?<![\w\\])((?:checks|records|remote|entry)\\[^\s,;()`]+[^\s,;().`])', text)}
        named |= {norm(H + '\\' + q) for q in re.findall(r'H\\([^\s,;()`]+[^\s,;().`])', text)}
        named |= {norm(q) for q in re.findall(r'(D:\\[^\s,;()`]+[^\s,;().`])', text)}
        cache[aid] = (named, writes)
    named, writes = cache[aid]
    p = norm(json.loads(rest)['path'] if tool == 'Grep' else rest)
    kind = 'named_in_prompt_or_message' if p in named else ('written_by_this_agent' if p in writes else 'neither')
    print('CLASS %s %s %s %s %s' % (kind, verdict, aid, tool, p))
