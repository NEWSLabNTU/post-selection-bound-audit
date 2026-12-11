"""After delivery: confirm the report's sentence that the agents had no ssh and made no writes, from their own records.

Prints every tool name they used, and every shell command that is not made only of the display commands they were allowed.

usage: python -I -B audit_agent_calls.py"""
import collections, glob, json, os, re, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
ROOT = 'C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/8b03a9f6-435a-4847-995f-d13142dfcada'
READ_ONLY = {'cat', 'sed', 'head', 'tail', 'grep', 'ls', 'cut', 'cd', 'wc', 'echo', 'for', 'do', 'done', 'sort', 'uniq', 'tr', 'printf', 'true', 'stat', ''}
BAD = re.compile(r"\bssh\b(?!_log)|python[0-9.]*\s|\bsed\s+(-\w+\s+)*-i|\brm\b|\bmv\b|\bcp\b|\btee\b|\bkill\b|\bTaskStop\b|(?<![0-9&<-])>(?![>&=])\s*(?!/dev/null)[\w\"'$/.]|>>|-delete\b|-exec\b|\bxargs\b")

names = collections.Counter()
shell = flagged = other = 0
paths = sorted(glob.glob(os.path.join(glob.escape(ROOT), '**', 'agent-*.jsonl'), recursive=True))
for p in paths:
    for line in open(p, 'rb').read().decode('utf-8', 'replace').split('\n'):
        try:
            rec = json.loads(line)
        except ValueError:
            continue
        content = (rec.get('message') or {}).get('content') if isinstance(rec, dict) else None
        for c in content if isinstance(content, list) else ():
            if not isinstance(c, dict) or c.get('type') != 'tool_use':
                continue
            names[c['name']] += 1
            if c['name'] not in ('Bash', 'PowerShell'):
                continue
            shell += 1
            cmd = (c.get('input') or {}).get('command', '')
            bare = re.sub(r"'[^']*'|\"[^\"]*\"", "Q", cmd)  # patterns inside quotes are search strings
            if BAD.search(bare):
                flagged += 1
                print('FLAG %s | %s' % (os.path.basename(p), ' '.join(cmd.split())[:300]))
                continue
            first = {seg.strip().split(' ')[0] for seg in re.split(r'\|\||&&|[|;\n]', bare) if seg.strip()}
            odd = {w for w in first if w not in READ_ONLY and '=' not in w}
            if odd:
                other += 1
                print('OTHER %s %s | %s' % (os.path.basename(p), sorted(odd), ' '.join(cmd.split())[:220]))
print('agent_records=%d tool_uses=%s shell_commands=%d flagged=%d other_command_words=%d' % (len(paths), dict(sorted(names.items())), shell, flagged, other))
