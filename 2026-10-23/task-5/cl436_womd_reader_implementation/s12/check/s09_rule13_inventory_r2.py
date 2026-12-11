"""CL436, discipline v3 rule 13: (revision 2: s09_rule13_inventory.py stopped on a record without a timestamp; only that is changed) inventory of this session's searches and traversals, as candidates for classification.

Opens exactly two files, both named: this session's own transcript (rule 12 names its tool calls) and the ruling. It
searches and walks no directory. It prints commands, script paths and, for each output, its size and the file-like names
in it. It does not print the content of any output again, so that nothing is spread by this listing.

  A shell commands with a recursive search or a traversal
  B Grep, Glob and agent tools
  C script bodies written in this session with such a construct, and the commands that named the script afterwards
"""
import collections
import datetime
import hashlib
import json
import pathlib
import re

LOG = pathlib.Path(r'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\5fb93c94-6156-4b8b-95ec-a6e74bfd5adf.jsonl')
RULING = pathlib.Path(r'D:\Codex\2026-10-23\task-5\cl525_cl436_s12_item_j\RULING_CL436_S12_ITEM_J.md')
WANT = 'df5194e87c41c72fef6da29f9f4b5507759e958d90ca6ad3b8dfce026bde7fd5'
KINDS = [('grep_recursive', r'(?<![\w-])[ef]?grep\s(?:[^|;\n]*\s)?(-[A-Za-z]*[rR][A-Za-z]*|--recursive)(?=\s|$)'),
         ('rg', r'(?<![\w.-])rg\s+[-"\'\w]'),
         ('find', r'(?<![\w.-])find\s+["\'./~$\w]'),
         ('list_recursive', r'(?<![\w-])ls\s(?:[^|;\n]*\s)?-[A-Za-z]*R|(?<![\w-])tree\s+[./~$]|Get-ChildItem[^\n]*-Recurse'),
         ('disk_usage', r'(?<![\w-])du\s+-'),
         ('select_string', r'Select-String'),
         ('python_walk', r'\.rglob\(|os\.walk\(|glob\([^\n]*(\*\*|recursive\s*=\s*True)'),
         ('python_list', r'\.iterdir\(|os\.listdir\(|os\.scandir\('),
         ('shell_globstar', r'\*\*/')]
NAMES = re.compile(r'[\w./\\:-]*[\w-]+\.(?:py|sh|md|json|jsonl|txt|csv|npz|npy|h5|pkl|tfrecord|log|yaml|proto|tar|diff)\b')


def local(ts):
    if not ts:
        return 'no timestamp'
    t = datetime.datetime.strptime(ts[:19], '%Y-%m-%dT%H:%M:%S') + datetime.timedelta(hours=8)
    return t.strftime('%m-%d %H:%M:%S')


def kinds(line):
    return [k for k, rx in KINDS if re.search(rx, line)]


calls, results, unreadable = [], {}, 0
with open(str(LOG), encoding='utf-8') as f:
    for raw in f:
        try:
            r = json.loads(raw)
        except ValueError:
            unreadable += 1
            continue
        c = (r.get('message') or {}).get('content')
        if not isinstance(c, list):
            continue
        for x in c:
            if not isinstance(x, dict):
                continue
            if x.get('type') == 'tool_use':
                calls.append((r.get('timestamp') or '', x['name'], x.get('input', {}), x['id']))
            elif x.get('type') == 'tool_result':
                body = x.get('content')
                if isinstance(body, list):
                    body = '\n'.join(y.get('text', '') for y in body if isinstance(y, dict))
                results[x.get('tool_use_id')] = str(body)

print('ruling', 'same' if hashlib.sha256(RULING.read_bytes()).hexdigest() == WANT else 'DIFFERENT', WANT)
print('transcript calls', len(calls), '| from', local(calls[0][0]), 'to', local(calls[-1][0]), '| unreadable lines', unreadable)
count = collections.Counter()


def output(uid):
    body = results.get(uid, '')
    names = sorted(set(NAMES.findall(body)))
    kept = 'saved by the harness' if 'persisted-output' in body else 'returned'
    return 'output %d bytes, %d lines, %s; file-like names %d: %s' % (
        len(body.encode('utf-8')), body.count('\n') + 1, kept, len(names), ' '.join(x[-90:] for x in names[:14]))


print('## A shell commands')
shell = [c for c in calls if c[1] in ('Bash', 'PowerShell')]
for n, (ts, name, i, uid) in enumerate(shell):
    cmd = i.get('command', '')
    found = [(kinds(line), line.strip()) for line in cmd.split('\n')]
    found = [x for x in found if x[0]]
    if not found:
        continue
    count['A'] += 1
    start = re.search(r'\bcd\s+("[^"]+"|\S+)', cmd)
    print('A%03d %s call=%d cd=%s' % (count['A'], local(ts), n, start.group(1) if start else '-'))
    for ks, line in found:
        parts = [p.strip() for p in re.split(r';|&&', line) if kinds(p)] or [line]
        for p in parts:
            print('   ', '+'.join(kinds(p) or ks), '|', p[:420])
    print('   ', output(uid))

print('## B search and agent tools')
for ts, name, i, uid in calls:
    if name in ('Grep', 'Glob', 'Agent', 'Workflow', 'Task'):
        count['B'] += 1
        print('B%03d %s %s path=%s pattern=%r glob=%s' % (count['B'], local(ts), name, i.get('path'),
                                                          str(i.get('pattern', i.get('description', '')))[:160], i.get('glob')))
        print('   ', output(uid))

print('## C script bodies written here')
for ts, name, i, uid in calls:
    if name not in ('Write', 'Edit'):
        continue
    path = str(i.get('file_path', ''))
    if not re.search(r'\.(py|sh|ps1)$', path):
        continue
    body = i.get('content', i.get('new_string', ''))
    found = [(kinds(line), line.strip()) for line in body.split('\n')]
    found = [x for x in found if x[0]]
    if not found:
        continue
    count['C'] += 1
    base = re.split(r'[/\\]', path)[-1]
    later = [local(t) for t, n_, j, _ in shell if t >= ts and base in j.get('command', '')]
    print('C%03d %s %s | named in later commands %d %s' % (count['C'], local(ts), path, len(later), later[:3]))
    for ks, line in found:
        print('   ', '+'.join(ks), '|', line[:300])
print('## counts', json.dumps(dict(sorted(count.items()))))
