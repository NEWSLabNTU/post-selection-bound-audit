#!/usr/bin/env python3
"""CL447: destructive-command scan v6 from v5 (kept), written before it runs.

Why changed: this delivery used a workflow, and rule 12 covers every tool call of the session, so the tool calls in the
session's subagent transcripts after the marker are scanned as well; also code/watch_v7 and the last delivery's SHA list
are added, and the header says so.  The patterns and the exit rules are unchanged.
argv: <v5> <v6 out>
"""
import sys

sys.dont_write_bytecode = True
src, dst = sys.argv[1:3]
s = open(src, encoding='utf-8').read()


def put(old, new):
    global s
    if s.count(old) != 1:
        sys.exit('not exactly once: ' + old[:70])
    s = s.replace(old, new)


put('import collections\n', 'import collections\nimport glob\n')
put('"""CL447 discipline v2, rule 12: scan every tool call of this session since the previous delivery.\n',
    '"""CL447 discipline v2, rule 12: scan every tool call of this session since the previous delivery.\n\n'
    'v6 (by code/watch_v7/make_scan_v6.py): the tool calls of this session\'s subagents are included.\n')
put('for d in docs[start + 1:]:\n',
    'agent_docs, agent_files = [], collections.Counter()\n'
    'since = docs[start].get(\'timestamp\', \'\')\n'
    'for p in sorted(glob.glob(os.path.join(glob.escape(TRANSCRIPT[:-len(\'.jsonl\')]), \'subagents\', \'**\', \'*.jsonl\'),\n'
    '                          recursive=True)):\n'
    '    for line in open(p, encoding=\'utf-8\'):\n'
    '        try:\n'
    '            d = json.loads(line)\n'
    '        except ValueError:\n'
    '            continue\n'
    '        if d.get(\'timestamp\', \'\') and d[\'timestamp\'] > since:\n'
    '            agent_docs.append(d)\n'
    '            agent_files[os.path.basename(p)] += sum(x.get(\'type\') == \'tool_use\' for x in blocks(d))\n'
    'for d in docs[start + 1:] + agent_docs:\n')
put("for d in ('code/s14', 'code/s15', 'code/watch_0013', 'code/watch_v6', 'code/watch_v6_stop'):",
    "for d in ('code/s14', 'code/s15', 'code/watch_0013', 'code/watch_v6', 'code/watch_v6_stop', 'code/watch_v7'):")
put("'SHA256SUMS_WATCH_V6_20261122_2047.txt'):  #",
    "'SHA256SUMS_WATCH_V6_20261122_2047.txt', 'SHA256SUMS_WATCH_V6_STOP_20261122_2132.txt'):  #")
put("    f.write('script files scanned:",
    "    f.write('subagent transcripts with entries after the marker: %d; their tool calls: %s\\n'\n"
    "            % (len(agent_files), dict(sorted(agent_files.items()))))\n"
    "    f.write('script files scanned:")
with open(dst, 'x', encoding='utf-8', newline='\n') as f:
    f.write(s)
print('WRITTEN', dst)
