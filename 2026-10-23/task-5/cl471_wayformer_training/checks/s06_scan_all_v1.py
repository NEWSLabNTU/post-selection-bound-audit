"""CL471 supplement 06, rule-12 scan: the main transcript and every subagent transcript, with the unchanged scan_commands_v3.py.
usage: python s06_scan_all_v1.py MAIN.jsonl START_ISO_UTC OUT_PREFIX      (OUT_PREFIX.<tag>.detail.tsv; exclusive creates by the scanner)
Also prints, for the subagents, how many calls there were of each tool, so that 'read-only' is shown and not only asserted."""
import collections
import json
import pathlib
import subprocess
import sys

main, start, prefix = sys.argv[1:4]
main = pathlib.Path(main)
scanner = pathlib.Path(__file__).resolve().parent / 'scan_commands_v3.py'
jobs = [('main', main)] + [(p.stem, p) for p in sorted((main.parent / main.stem / 'subagents').rglob('agent-*.jsonl')) if p.suffix == '.jsonl' and '.meta' not in p.name]
failed = 0
for tag, path in jobs:
    print('##### %s' % tag, flush=True)
    p = subprocess.run([sys.executable, str(scanner), str(path), start, '%s.%s.detail.tsv' % (prefix, tag)], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(p.stdout + p.stderr, flush=True)
    failed += p.returncode != 0
    if tag == 'main':
        continue
    tools = collections.Counter()
    remote = 0
    for line in path.read_text(encoding='utf-8', errors='replace').splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        msg = row.get('message') if isinstance(row.get('message'), dict) else {}
        if row.get('type') != 'assistant' or (row.get('timestamp') or '') < start or not isinstance(msg.get('content'), list):
            continue
        for c in msg['content']:
            if isinstance(c, dict) and c.get('type') == 'tool_use':
                tools[c.get('name')] += 1
                cmd = (c.get('input') or {}).get('command') or ''
                if any(cmd.lstrip().startswith(x) or ('&& ' + x) in cmd or ('; ' + x) in cmd for x in ('ssh ', 'scp ', 'curl ', 'python remote/ssh142')):
                    remote += 1
    print('TOOLS %s %s remote_command_starts=%d' % (tag, sorted(tools.items()), remote), flush=True)
print('SCANNED transcripts=%d scanner_failures=%d' % (len(jobs), failed))
