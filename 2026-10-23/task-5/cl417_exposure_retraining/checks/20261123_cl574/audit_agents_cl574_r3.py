"""CL574: scope record of every tool call made by the agents of one workflow, checked against that agent's own prompt (rule 13; ruling CL574
"the delivery carries the scope record of the agents' tool calls").  Written for the prompt format of today's two workflows
(wf_2bc8e7e1-dde, wf_370f7236-34b): a bullet list of absolute paths after "Open ONLY", a folder named by a trailing backslash, and line
ranges given as "READ ONLY lines a-b".  New file; checks\\20261123_cl534\\audit_review_agents_v3.py (another prompt format) stays.

In scope: Read of a named file (inside the stated line ranges, if the prompt gives any) or of a file in a named folder; Grep whose path is
a named file or a named folder; StructuredOutput.  Anything else is printed as OUT.  A Read or Grep of a range-limited file is printed with
its range verdict.  Every call is listed, one line each.

usage: python -I -B audit_agents_cl574.py TRANSCRIPT_DIR"""
import collections, json, os, re, sys

folder = sys.argv[1]
sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace', newline='\n')
norm = lambda p: os.path.normpath(str(p)).replace('\\', '/').lower()
totals = collections.Counter()
agents = unparsed = 0
for name in sorted(os.listdir(folder)):
    if not re.fullmatch(r'agent-[0-9a-z-]+\.jsonl', name):
        continue
    agents += 1
    with open(os.path.join(folder, name), 'rb') as f:
        records = [json.loads(ln) for ln in f.read().decode('utf-8', 'replace').split('\n') if ln.strip()]
    # r3 (records/agent_audit_01/diag_record_head.txt; r2 was a byte copy of r1 because my edit to it was refused, and ran unchanged):
    # the harness sends the relayed user request first and the computed task second, every line of it indented by two spaces; the
    # prompt is all user text before the first assistant record, dedented by two spaces.
    texts, calls, seen_assistant = [], [], False
    for r in records:
        c = (r.get('message') or {}).get('content')
        if r.get('type') == 'user' and not seen_assistant:
            texts.append(c if isinstance(c, str) else '\n'.join(x.get('text', '') for x in c or [] if isinstance(x, dict) and x.get('type') == 'text'))
        if r.get('type') == 'assistant':
            seen_assistant = True
            if isinstance(c, list):
                calls += [x for x in c if isinstance(x, dict) and x.get('type') == 'tool_use']
    prompt = '\n'.join(ln[2:] if ln.startswith('  ') else ln for ln in '\n'.join(texts).split('\n')) if texts else None
    if not prompt or 'Open ONLY' not in prompt:
        unparsed += 1
        print('AGENT %s UNPARSED prompt; %d calls' % (name, len(calls)))
        continue
    block = prompt.split('Open ONLY', 1)[1].split('\n- Never open', 1)[0]
    files, dirs, ranges = set(), set(), {}
    for ln in block.split('\n'):
        if not ln.startswith('  - '):
            continue
        for p in re.findall(r'[A-Za-z]:\\[^\s]+', ln):
            if p.endswith('\\'):
                dirs.add(norm(p))
            else:
                files.add(norm(p))
                rr = [(int(a), int(b)) for a, b in re.findall(r'lines (\d+)-(\d+)', ln)]
                if 'READ ONLY' in ln:
                    if 'after its last B64_EOF' in ln:
                        rr.append(('after_last_B64_EOF', None))
                    ranges[norm(p)] = rr
    label = re.search(r'Your (?:part|lens): (\S+)', prompt)
    print('AGENT %s named_files=%d named_dirs=%d ranged=%d calls=%d %s' % (name, len(files), len(dirs), len(ranges), len(calls),
                                                                         (label.group(0)[:40] if label else 'verifier')))
    for t in calls:
        tool, inp = t.get('name'), t.get('input') or {}
        verdict, detail = 'OUT', ''
        if tool == 'StructuredOutput':
            verdict = 'in'
        elif tool == 'Read':
            p = norm(inp.get('file_path', ''))
            inside_dir = any(p.startswith(d.rstrip('/') + '/') for d in dirs)
            if p in files or inside_dir:
                verdict = 'in'
                if p in ranges:
                    o = int(inp.get('offset') or 1)
                    lim = inp.get('limit')
                    end = o + int(lim) - 1 if lim else None
                    num = [x for x in ranges[p] if isinstance(x[0], int)]
                    ok = end is not None and any(a <= o and end <= b for a, b in num)
                    verdict = 'in' if ok else 'RANGE?'
                    detail = 'lines %d-%s of %s' % (o, end if end else 'end', ranges[p])
            detail = (detail + ' ' if detail else '') + inp.get('file_path', '')
        elif tool == 'Grep':
            p = norm(inp.get('path', ''))
            if p in files or p in {d.rstrip('/') for d in dirs}:
                verdict = 'RANGE?' if p in ranges else 'in'
            detail = 'pattern=%r path=%s mode=%s' % (inp.get('pattern', '')[:60], inp.get('path', ''), inp.get('output_mode', 'files_with_matches'))
        else:
            detail = json.dumps(inp)[:200]
        totals[verdict] += 1
        print('  %-6s %s %s' % (verdict, tool, detail))
print('AUDIT agents=%d unparsed=%d calls=%s' % (agents, unparsed, dict(totals)))
