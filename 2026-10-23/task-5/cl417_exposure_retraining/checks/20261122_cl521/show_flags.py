"""After delivery: for each agent shell command the audit flags, print the token that matched, with its surroundings.

usage: python -I -B show_flags.py"""
import glob, json, os, re, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
ROOT = 'C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/8b03a9f6-435a-4847-995f-d13142dfcada'
BAD = re.compile(r"\bssh\b(?!_log)|python[0-9.]*\s|\bsed\s+(-\w+\s+)*-i|\brm\b|\bmv\b|\bcp\b|\btee\b|\bkill\b|\bTaskStop\b|(?<![0-9&<-])>(?![>&=])\s*(?!/dev/null)[\w\"'$/.]|>>|-delete\b|-exec\b|\bxargs\b")
for p in sorted(glob.glob(os.path.join(glob.escape(ROOT), '**', 'agent-*.jsonl'), recursive=True)):
    for no, line in enumerate(open(p, 'rb').read().decode('utf-8', 'replace').split('\n'), 1):
        try:
            rec = json.loads(line)
        except ValueError:
            continue
        content = (rec.get('message') or {}).get('content') if isinstance(rec, dict) else None
        for c in content if isinstance(content, list) else ():
            if isinstance(c, dict) and c.get('type') == 'tool_use' and c.get('name') in ('Bash', 'PowerShell'):
                bare = re.sub(r"'[^']*'|\"[^\"]*\"", 'Q', (c.get('input') or {}).get('command', ''))
                for m in BAD.finditer(bare):
                    print('%s L%d token=%r | ...%s...' % (os.path.basename(p)[6:14], no, m.group(0), ' '.join(bare[max(0, m.start() - 50):m.end() + 30].split())))
print('flags_end')
