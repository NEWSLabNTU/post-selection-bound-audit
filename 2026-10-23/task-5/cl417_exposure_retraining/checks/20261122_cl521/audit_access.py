"""Access audit for the CL521 report: what did this session and its agents read or search that the limits protect?

Reads tool calls from the session records only; opens no searched file and lists no protected directory.
Protected-looking names are redacted in the output.
Scope: the main session after the Write of report_31b_body.md; every agent record of this session.
  READ_PROTECTED_NAME   Read of a file whose path has a protected-looking word
  SHELL_PROTECTED_NAME  a display command whose command text has such a word
  BROAD_SEARCH          recursive content or name search rooted outside the named code, record and task folders
  RESULT_PROTECTED_NAME a tool result that printed a path with such a word (count only)
A hit is not proof of exposure, and no hit is not proof of none: a recursive search can open files it does not print.

usage: python -I -B audit_access.py"""
import collections, glob, json, os, re, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
P = 'C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/8b03a9f6-435a-4847-995f-d13142dfcada'
WORD = re.compile(r'[A-Za-z0-9_.-]*(?:truth|label|scor(?:e|ing)|confirm|sealed|oracle|blind|heldout|answer)[A-Za-z0-9_.-]*', re.I)
NARROW = re.compile(r'cl117_port_entry|cl417_exposure_retraining|cl128_seed2_launch_241|cl98_server_test_d0_tools|cl123_seed2_139_prep|cl514_|cl520_|cl521_|cl509_|projects/D--Codex', re.I)
redact = lambda s: WORD.sub('<protected-name>', ' '.join(s.replace('\\', '/').split()))


def calls(path):
    out, res, seen = [], {}, set()
    with open(path, 'rb') as f:
        lines = f.read().decode('utf-8', 'replace').split('\n')
    for no, line in enumerate(lines, 1):
        try:
            rec = json.loads(line)
        except ValueError:
            continue
        content = (rec.get('message') or {}).get('content') if isinstance(rec, dict) else None
        for c in content if isinstance(content, list) else ():
            if not isinstance(c, dict):
                continue
            if c.get('type') == 'tool_use' and c['id'] not in seen:
                seen.add(c['id'])
                out.append((no, rec.get('timestamp'), c['name'], c['id'], c.get('input') or {}))
            elif c.get('type') == 'tool_result':
                body = c.get('content')
                res[c.get('tool_use_id')] = body if isinstance(body, str) else json.dumps(body, ensure_ascii=False)
    return out, res


main, main_res = calls(P + '.jsonl')
at = max(i for i, c in enumerate(main) if c[2] == 'Write' and str(c[4].get('file_path', '')).replace('\\', '/').endswith('/report_31b_body.md'))
sources = [('main', main[at + 1:], main_res)]
for p in sorted(glob.glob(os.path.join(glob.escape(P), '**', 'agent-*.jsonl'), recursive=True)):
    c, r = calls(p)
    sources.append((os.path.basename(os.path.dirname(p))[:14] + '/' + os.path.basename(p)[6:14], c, r))

count = collections.Counter()
for who, cs, res in sources:
    here = collections.Counter()
    for no, ts, name, cid, inp in cs:
        kind = None
        if name == 'Read':
            shown = str(inp.get('file_path', ''))
            if WORD.search(shown):
                kind = 'READ_PROTECTED_NAME'
        elif name in ('Grep', 'Glob'):
            root = str(inp.get('path') or '<cwd>')
            shown = '%s pattern=%s path=%s glob=%s' % (name, str(inp.get('pattern'))[:70], root, inp.get('glob'))
            if not NARROW.search(root.replace('\\', '/') + ' ' + (str(inp.get('pattern')) if name == 'Glob' else '')):
                kind = 'BROAD_SEARCH'
        elif name in ('Bash', 'PowerShell'):
            shown = inp.get('command', '')
            recursive = re.search(r'\bgrep\s+(?:[^|;\n]*\s)?-[A-Za-z]*[rR]|\bfind\s|\brg\s|\bls\s+-[A-Za-z]*R', shown)
            if recursive and (not NARROW.search(shown.replace('\\', '/')) or re.search(r'for d in \$\(ls', shown)):
                kind = 'BROAD_SEARCH'
            elif WORD.search(shown) and re.search(r'\b(cat|sed|head|tail|grep|cut)\b', shown):
                kind = 'SHELL_PROTECTED_NAME'
        else:
            continue
        here['calls'] += 1
        if kind:
            here[kind] += 1
            if who == 'main' or kind in ('READ_PROTECTED_NAME', 'BROAD_SEARCH'):
                print('%s %s L%d %s %s | %s' % (kind, who, no, ts, name, redact(shown)[:210]))
        printed = [w for w in re.findall(r'[A-Za-z]:?[\\/][^\s"\'<>|]+|cl\d+[A-Za-z0-9_]*[\\/][^\s"\'<>|]+', res.get(cid, '')) if WORD.search(w)]
        if printed:
            here['RESULT_PROTECTED_NAME'] += 1
    count.update(here)
    print('== %s %s' % (who, dict(sorted(here.items()))))
print('totals sources=%d %s' % (len(sources), dict(sorted(count.items()))))
print('not seen: files a recursive search opened without printing; what a called program read; calls of a workflow agent after this audit')
print('audit_end')
