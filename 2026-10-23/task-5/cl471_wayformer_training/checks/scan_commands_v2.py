"""CL471 rule-12 scan: tool calls of this session transcript since a start time, listing deletions, moves, overwrites, process stops and
file-tool writes.  Textual: a redirect under `set -o noclobber` is marked; text inside a heredoc is scanned too (may over-report).
Not covered: what background programs write by themselves (listed separately in the report).
usage: python scan_commands_v1.py TRANSCRIPT.jsonl START_ISO_UTC OUT_DETAIL"""
import collections, json, re, sys
src, start, detail = sys.argv[1:4]
P = [('delete', r'(?<![\w.-])(rm|rmdir)\s+-?\S|Remove-Item|shutil\.rmtree|os\.remove|\.unlink\('),
     ('move', r'(?<![\w.-])mv\s+\S|Move-Item|os\.replace\(|os\.rename\('),
     ('inplace', r'sed\s+(-\w+\s+)*-i|write_text\(|open\([^)\n]*[\'"]w[b]?[\'"]'),
     ('process_stop', r'(?<![\w-])(kill\s+-|pkill|killall)|Stop-Process'),
     ('copy', r'(?<![\w.-])cp\s+(?!-n\b)\S|shutil\.copy'),
     ('redirect_truncate', r'(?<![>=\-&<])\b?\s[12]?>(?![>&=])\s*(?!/dev/null)[\w./$"\'{~]|\|\s*tee\s+(?!-a)\S')]
hits, seen, calls = [], set(), 0
for line in open(src, encoding='utf-8', errors='replace'):
    try:
        row = json.loads(line)
    except ValueError:
        continue
    ts = row.get('timestamp') or ''
    content = (row.get('message') or {}).get('content') if isinstance(row.get('message'), dict) else None
    if row.get('type') != 'assistant' or ts < start or not isinstance(content, list):
        continue
    for c in content:
        if not isinstance(c, dict) or c.get('type') != 'tool_use' or c.get('id') in seen:
            continue
        seen.add(c.get('id'))
        calls += 1
        name, inp = c.get('name', ''), c.get('input') or {}
        if name in ('Write', 'Edit'):
            hits.append((ts, 'file_tool_write', False, '%s %s' % (name, inp.get('file_path'))))
        elif name == 'TaskStop':
            hits.append((ts, 'process_stop', False, 'TaskStop %s' % inp.get('task_id')))
        elif name in ('Bash', 'PowerShell'):
            cmd = inp.get('command') or ''
            nc = 'noclobber' in cmd
            for kind, pat in P:
                for m in re.finditer(pat, cmd):
                    a = cmd.rfind('\n', 0, m.start()) + 1
                    s = max(a, m.start() - 70)
                    hits.append((ts, kind, nc, cmd[s:m.end() + 90].split('\n')[0]))
with open(detail, 'x', encoding='utf-8') as out:
    for ts, kind, nc, text in hits:
        out.write('%s\t%s\t%s\t%s\n' % (ts, kind, 'noclobber' if nc else '-', text))
print('transcript', src)
print('from', start, 'tool calls scanned', calls, 'hits', len(hits))
for (kind, nc), n in sorted(collections.Counter((h[1], h[2]) for h in hits).items()):
    print('  ', kind, 'noclobber' if nc else 'unprotected', n)
for ts, kind, nc, text in hits:
    if kind in ('delete', 'move', 'process_stop', 'inplace', 'file_tool_write') or (kind in ('copy', 'redirect_truncate') and not nc):
        print(ts[5:19], kind, '|', text[:175])
