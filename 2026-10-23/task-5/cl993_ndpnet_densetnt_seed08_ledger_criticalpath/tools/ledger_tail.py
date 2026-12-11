"""Print the last N lines of the ledger text saved by the Drive read tool (JSON with a fileContent field).

Usage: python -B ledger_tail.py <saved.json> [N]
Read-only; prints to stdout with backslashreplace so a GBK console cannot crash it.
"""
import json
import sys

path = sys.argv[1]
n = int(sys.argv[2]) if len(sys.argv) > 2 else 15
with open(path, encoding='utf-8') as stream:
    text = json.load(stream)['fileContent']
lines = text.splitlines()
out = open(sys.stdout.fileno(), 'w', encoding='utf-8', errors='backslashreplace', closefd=False)
out.write(f'total_lines {len(lines)}\n')
for i, line in enumerate(lines[-n:], start=len(lines) - min(n, len(lines)) + 1):
    out.write(f'{i}: {line}\n')
out.flush()
