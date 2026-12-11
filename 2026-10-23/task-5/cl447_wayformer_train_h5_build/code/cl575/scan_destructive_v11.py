#!/usr/bin/env python3
"""CL447 discipline v3, rule 12: scan every tool call of this session since the previous delivery.

v11 (ruling CL575 item 5; v10 kept): each call is timed from its first timed copy anywhere in the transcript, so an
untimed 'api-request-blob' copy after the start no longer gives an empty time that sorts first; such calls are still
scanned (over-scan only) and are listed by count and time.  The SHA lists of CL551, 0017, 0018, 0019 RELEASE, BUILD_END,
CL556 and FINAL20 join the built-in re-hash list, and code/cl556, code/final20 and code/cl575 join the scanned folders.
The patterns are unchanged.

v6 (by code/watch_v7/make_scan_v6.py): the tool calls of this session's subagents are included.

v2, supersedes code/s14/scan_destructive_v1.py (kept). Why changed: the delivery of supplement 14 is now an earlier one,
so its SHA list is re-hashed too, and code/s15 is scanned with code/s14. The patterns are unchanged.

Scanned: the input text of each tool call after the marker message (the previous delivery), and the present text of the
script files those calls ran or sent and of this supplement's script files.
Listed as they stand, without judging: removals, moves, signals, overwriting forms, appends, every Edit, every Write
(with whether it created or replaced the file), redirections outside noclobber, calls with no recorded result.
A pattern in quoted text or in a comment is listed too.  Also re-hashed: every file of the earlier deliveries' SHA lists.
argv: <transcript .jsonl> <marker text> <cl447 dir> <out .txt>
exit 0 scan written (hits are not failures), 1 an earlier delivered file changed or is absent, 2 marker not found
"""
import collections
import glob
import hashlib
import json
import os
import re
import sys

sys.dont_write_bytecode = True
TRANSCRIPT, MARKER, B, OUT = sys.argv[1:5]
S = r'(?:^|[\s;&|(`"\'])'
LINE_RULES = [
    ('REMOVE', re.compile(S + r'(?:r[m]|rmdi[r]|unlin[k]|shre[d]|truncat[e]|Remove-Ite[m])\s+\S')),
    ('REMOVE', re.compile(r'os\.(?:remov[e]|unlin[k]|rmdi[r])\(|rmtre[e]\(|git\s+clea[n]')),
    ('MOVE', re.compile(S + r'(?:m[v]|Move-Ite[m])\s+\S|os\.(?:renam[e]|replac[e])\(|shutil\.mov[e]\(')),
    ('SIGNAL', re.compile(S + r'(?:kil[l]|pkil[l]|killal[l]|Stop-Proces[s])\s+\S|os\.kil[l]\(')),
    ('OVERWRITE_FORM', re.compile(S + r'se[d]\s+-i|>\|\s|set\s\+C|Set-Conten[t]|Out-Fil[e]|' + S + r'dd\s+.*of=')),
    ('OVERWRITE_FORM', re.compile(r'open\([^)\n]*,\s*[\'"]w[b+]?[\'"]')),
    ('OVERWRITE_FORM', re.compile(r'open\([^)\n]*,\s*[\'"]r[bt]?\+|\.truncat[e]\(')),
    ('COPY', re.compile(S + r'c[p]\s+\S')),
    ('APPEND', re.compile(r'(?<![<>])>>(?![<>])\s*["\'$./A-Za-z]|open\([^)\n]*,\s*[\'"]a[b+]?[\'"]')),
]
NOCLOBBER = re.compile(r'^\s*set\s+-(?:C|[a-z]+\s+-C)', re.M)
REDIRECT = re.compile(r'(?<![>&<=\-])\d?>(?![>&=])\s*(?!/dev/null)["\'$./A-Za-z]')


def hits(text, shell):
    out = []
    protected = False
    for i, line in enumerate(text.split('\n'), 1):
        protected = protected or bool(NOCLOBBER.search(line))
        for name, rx in LINE_RULES:
            if rx.search(line):
                out.append((name, i, line))
        if shell and not protected and REDIRECT.search(line):
            out.append(('REDIRECT_WITHOUT_NOCLOBBER', i, line))
    return out


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def blocks(doc):
    c = (doc.get('message') or {}).get('content')
    if isinstance(c, str):
        return [{'type': 'text', 'text': c}]
    return [x for x in (c or []) if isinstance(x, dict)]


docs = []
for line in open(TRANSCRIPT, encoding='utf-8'):
    try:
        docs.append(json.loads(line))
    except ValueError:
        pass
start = None
for i, d in enumerate(docs):
    if MARKER.startswith('since:'):
        if d.get('timestamp') and d['timestamp'] <= MARKER[6:]:
            start = i
    elif d.get('type') == 'assistant' and any(x.get('type') == 'text' and MARKER in x.get('text', '') for x in blocks(d)):
        start = i
if start is None:
    print('marker not found')
    sys.exit(2)
calls, results = collections.OrderedDict(), {}
agent_docs, agent_files = [], collections.Counter()
since = docs[start].get('timestamp', '')
for p in sorted(glob.glob(os.path.join(glob.escape(TRANSCRIPT[:-len('.jsonl')]), 'subagents', '**', '*.jsonl'),
                          recursive=True)):
    for line in open(p, encoding='utf-8'):
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get('timestamp', '') and d['timestamp'] > since:
            agent_docs.append(d)
            agent_files[os.path.basename(p)] += sum(x.get('type') == 'tool_use' for x in blocks(d))
first_ts = {}  # v11: the time of each call's first timed copy, anywhere in the transcript or its subagents
for d in docs + agent_docs:
    if d.get('timestamp'):
        for x in blocks(d):
            if x.get('type') == 'tool_use':
                first_ts.setdefault(x['id'], d['timestamp'])
untimed_first = set()
for d in docs[start + 1:] + agent_docs:
    for x in blocks(d):
        if x.get('type') == 'tool_use':
            if x['id'] not in calls and not d.get('timestamp'):
                untimed_first.add(x['id'])
            calls.setdefault(x['id'], (d.get('timestamp', '') or first_ts.get(x['id'], ''), x['name'], x.get('input') or {}))
        elif x.get('type') == 'tool_result':
            c = x.get('content')
            results[x.get('tool_use_id')] = c if isinstance(c, str) else json.dumps(c, ensure_ascii=False)

rows, counts = [], collections.Counter()
scripts = set()


def add(kind, where, line):
    counts[kind] += 1
    rows.append('%-27s %s | %s' % (kind, where, line.strip()[:220]))


for n, (cid, (ts, name, inp)) in enumerate(calls.items(), 1):
    where = 'call %d %s %s' % (n, ts, name)
    result = results.get(cid)
    if result is None or 'outcome is unknown' in result:
        add('NO_RESULT_RECORDED', where, json.dumps(inp, ensure_ascii=False)[:200])
    if name == 'TaskStop':
        add('SIGNAL', where, json.dumps(inp))
    elif name == 'Edit':
        add('EDIT_IN_PLACE', where, inp.get('file_path', ''))
        for kind, i, line in hits(inp.get('new_string', ''), False):
            add(kind, '%s new text:%d' % (where, i), line)
    elif name == 'Write':
        made = 'WRITE_NEW_FILE' if 'created successfully' in (result or '') else 'WRITE_REPLACED_OR_UNKNOWN'
        add(made, where, inp.get('file_path', ''))
        for kind, i, line in hits(inp.get('content', ''), inp.get('file_path', '').endswith('.sh')):
            add(kind, '%s content:%d' % (where, i), line)
    elif name in ('Bash', 'PowerShell'):
        cmd = inp.get('command', '')
        for kind, i, line in hits(cmd, name == 'Bash'):
            add(kind, '%s line:%d' % (where, i), line)
        for m in re.finditer(r'(?:code|remote)/[A-Za-z0-9_./]+\.(?:sh|py)', cmd):
            scripts.add(m.group(0))
    else:
        for kind, i, line in hits(json.dumps(inp, ensure_ascii=False), False):
            add(kind, where, line)
for d in ('code/s14', 'code/s15', 'code/watch_0013', 'code/watch_v6', 'code/watch_v6_stop', 'code/watch_v7', 'code/watch_0016', 'code/watch_v8',
          'code/cl556', 'code/final20', 'code/cl575'):  # v11: the last three added
    for f in sorted(os.listdir(os.path.join(B, d))):
        if f.endswith(('.py', '.sh')):
            scripts.add(d + '/' + f)
scanned, absent = 0, []
for rel in sorted(scripts):
    p = os.path.join(B, rel)
    if not os.path.isfile(p):
        absent.append(rel)
        continue
    scanned += 1
    for kind, i, line in hits(open(p, 'rb').read().decode('utf-8', 'replace').replace('\r\n', '\n'), rel.endswith('.sh')):
        add(kind, 'script %s:%d' % (rel, i), line)

changed, checked = [], 0
for name in ('SHA256SUMS_SUPPLEMENTS_10_11.txt', 'SHA256SUMS_SUPPLEMENT_12_PREDELETE.txt', 'SHA256SUMS_SUPPLEMENT_12.txt',
             'SHA256SUMS_SUPPLEMENT_13.txt', 'SHA256SUMS_SUPPLEMENT_12A.txt', 'SHA256SUMS_SUPPLEMENT_14.txt', 'SHA256SUMS_SUPPLEMENT_15.txt', 'SHA256SUMS_WATCH_20261122_2017.txt', 'SHA256SUMS_WATCH_V6_20261122_2047.txt', 'SHA256SUMS_WATCH_V6_STOP_20261122_2132.txt', 'SHA256SUMS_WATCH_V7_20261122.txt', 'SHA256SUMS_0016_PASS_20261122_2353.txt', 'SHA256SUMS_0015_PASS_WATCH_V8_READY_20261123_0126.txt', 'SHA256SUMS_CL545_SECOND_ATTEMPT_TESTED_20261123_0214.txt',
             'SHA256SUMS_CL551_PINS_V3_ENABLED_20261123_0233.txt', 'SHA256SUMS_0017_PASS_20261123_0457.txt',
             'SHA256SUMS_0018_PASS_20261123_0556.txt', 'SHA256SUMS_0019_RELEASE_20261123_0806.txt',
             'SHA256SUMS_BUILD_END_20261123_0902.txt', 'SHA256SUMS_CL556_20261123_0958.txt',
             'SHA256SUMS_FINAL20_20261123_1255.txt'):  # v5: the v6 delivery and code/watch_v6_stop added to v4; v11: the last seven
    for line in open(os.path.join(B, name), encoding='utf-8'):
        m = re.match(r'^([0-9a-f]{64})\s+\*?(.+?)\s*$', line)
        if not m:
            continue
        checked += 1
        p = os.path.join(B, m.group(2))
        if not os.path.isfile(p) or sha(p) != m.group(1):
            changed.append('%s: %s' % (name, m.group(2)))

with open(OUT, 'x', encoding='utf-8', newline='\n') as f:
    f.write('CL447 destructive-command scan (discipline v3, rule 12)\n')
    f.write('script_sha256 %s\n' % sha(os.path.abspath(__file__)))
    f.write('scope: tool calls after the previous delivery (start given as %r, first record used %s)\n' % (MARKER, docs[start].get('timestamp')))
    times = sorted(v[0] for v in calls.values() if v[0])  # v10: earliest .. latest; v11: over timed values only
    f.write('tool calls scanned: %d, %s .. %s\n' % (len(calls), times[0] if times else '', times[-1] if times else ''))
    before = sorted(calls[c][0] for c in untimed_first if calls[c][0] and calls[c][0] < since)
    f.write('v11: calls first met in an untimed copy after the start: %d; timed before the start (scanned anyway): %d %s;'
            ' with no timed copy: %d\n' % (len(untimed_first), len(before), before,
                                           sum(not calls[c][0] for c in untimed_first)))
    f.write('by tool: %s\n' % dict(collections.Counter(v[1] for v in calls.values())))
    f.write('subagent transcripts with entries after the marker: %d; their tool calls: %s\n'
            % (len(agent_files), dict(sorted(agent_files.items()))))
    f.write('script files scanned: %d; named in a call but absent locally: %s\n' % (scanned, absent))
    f.write('hits: %s\n' % dict(sorted(counts.items())))
    for k in ('REMOVE', 'MOVE', 'SIGNAL'):
        f.write('%s: %d\n' % (k, counts[k]))
    f.write('earlier delivered files re-hashed: %d; changed or absent: %d %s\n' % (checked, len(changed), changed))
    f.write('\n'.join(rows) + '\n')
print('SCAN calls=%d scripts=%d hits=%s delivered_checked=%d changed=%d'
      % (len(calls), scanned, dict(sorted(counts.items())), checked, len(changed)))
sys.exit(1 if changed else 0)
