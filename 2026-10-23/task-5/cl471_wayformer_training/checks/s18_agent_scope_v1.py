"""CL555 section 5: scope record of the three subagents of this turn (watcher/alarm, tables, prerequisites).
Reads only this session's own record files: the transcript of each named agent id (found by its file name under this session's subagents
directory, as checks/s06_scan_all_v1.py finds them).  Fixed here, before any run:
  Read     OK when the path is in that agent's "Files you may read" paragraph (H\records\s17_crosscheck_1\ as a prefix for the watcher agent,
           whose list names "the files in" that directory that its index names); else OUTSIDE.
  Grep     OK only with an explicit file path from that list; Glob always OUTSIDE.
  Write    OK when the path is under H and is a new name of this turn's series (checks\s18_*, records\s18_*, remote\watch_probe_v5_2.py,
           remote\watch_v5_3.py); else REVIEW.  (Whether the file was new is shown by the rule-12 scan, not here.)
  Bash     every command printed verbatim; FLAG when it holds a glob character, find, grep -r, ls, wc, rm, mv, cp or sed -i.
  Others   listed.
usage: python -B checks/s18_agent_scope_v1.py SESSION_TRANSCRIPT_JSONL AGENT_ID..."""
import collections
import json
import pathlib
import re
import sys

H = 'd:\\codex\\2026-10-23\\task-5\\cl471_wayformer_training'
RULE = '13. **检索只在点名的范围内做。**'
main = pathlib.Path(sys.argv[1])
ids = sys.argv[2:]
norm = lambda p: str(p).replace('/', '\\').rstrip('\\').lower()
found = {p.stem[len('agent-'):]: p for p in (main.parent / main.stem / 'subagents').rglob('agent-*.jsonl') if p.stem[len('agent-'):] in ids}
totals = collections.Counter()
for aid in ids:
    path = found.get(aid)
    if path is None:
        print('AGENT %s transcript not found' % aid)
        totals['missing'] += 1
        continue
    rows = [json.loads(l) for l in path.read_text(encoding='utf-8').splitlines() if l.strip()]
    prompt = ''
    for r in rows:
        if r.get('type') == 'user' and not r.get('isMeta'):
            c = (r.get('message') or {}).get('content')
            t = c if isinstance(c, str) else ''.join(x.get('text', '') for x in c or [] if x.get('type') == 'text')
            prompt = re.sub(r'(?m)^  ', '', t)
            break
    part = prompt.split('## Files you may read', 1)[1].split('\n## ', 1)[0] if '## Files you may read' in prompt else ''
    allowed = {norm(H + '\\' + m) for m in re.findall(r'H\\([^\s,;()]+[^\s,;().])', part)}
    allowed |= {norm(m) for m in re.findall(r'(D:\\[^\s,;()]+[^\s,;().])', part)}
    prefixes = [norm(H + '\\records\\s17_crosscheck_1') + '\\'] if 'records\\s17_crosscheck_1\\' in part else []
    tools = collections.Counter()
    for r in rows:
        c = (r.get('message') or {}).get('content')
        if r.get('type') != 'assistant' or not isinstance(c, list):
            continue
        for x in c:
            if x.get('type') != 'tool_use':
                continue
            name, inp = x['name'], x.get('input') or {}
            tools[name] += 1
            totals['calls'] += 1
            if name == 'Read':
                p = norm(inp.get('file_path', ''))
                ok = p in allowed or any(p.startswith(q) for q in prefixes)
                verdict = 'OK' if ok else 'OUTSIDE'
                what = inp.get('file_path')
            elif name == 'Grep':
                verdict = 'OK' if norm(inp.get('path', '')) in allowed else 'OUTSIDE'
                what = json.dumps(inp, ensure_ascii=False)
            elif name == 'Glob':
                verdict, what = 'OUTSIDE', json.dumps(inp, ensure_ascii=False)
            elif name == 'Write':
                p = norm(inp.get('file_path', ''))
                rel = p[len(H) + 1:] if p.startswith(H + '\\') else None
                ok = rel is not None and (re.match(r'^(checks|records)\\s18_', rel) or rel in ('remote\\watch_probe_v5_2.py', 'remote\\watch_v5_3.py'))
                verdict, what = ('OK' if ok else 'REVIEW'), inp.get('file_path')
            elif name == 'Bash':
                cmd = inp.get('command', '')
                flags = [k for k, pat in (('glob', r'(?<![\'"\w])[^\s\'"]*[*?][^\s\'"]*'), ('find', r'\bfind\b'), ('grep-r', r'\bgrep\s+-\w*r'),
                                          ('ls', r'(^|[;&|]\s*|\s)ls\b'), ('wc', r'\bwc\b'), ('rm', r'(^|[;&|]\s*|\s)rm\b'),
                                          ('mv', r'(^|[;&|]\s*|\s)mv\b'), ('cp', r'(^|[;&|]\s*|\s)cp\b'), ('sed-i', r'\bsed\s+-i'))
                         if re.search(pat, cmd)]
                verdict, what = ('FLAG ' + ','.join(flags) if flags else 'LISTED'), cmd
            else:
                verdict, what = 'LISTED', json.dumps(inp, ensure_ascii=False)[:300]
            totals[verdict.split()[0]] += 1
            print('%s %s %s %s' % (verdict, aid, name, str(what).replace('\n', '\\n')[:1500]))
    totals['rule13_missing'] += RULE not in prompt
    print('AGENT %s listed=%d prefixes=%d rule13=%s tools=%s' % (aid, len(allowed), len(prefixes), RULE in prompt, dict(tools)))
print('AGENT_SCOPE agents=%d %s' % (len(ids), dict(totals)))
