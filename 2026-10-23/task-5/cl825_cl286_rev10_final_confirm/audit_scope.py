"""Print outer calls, including the complete nested tool expressions, for this review only."""
import json
import re
import sys
from pathlib import Path
session = Path.home() / '.codex/sessions/2026/12/01/rollout-2026-12-01T00-42-53-01a22d56-7ee3-70c3-a717-26d786fe1f63.jsonl'
start = None
calls = 0
print('source', session)
for line, raw in enumerate(session.open(encoding='utf-8'), 1):
    event = json.loads(raw)
    item = event.get('payload', {})
    if not start and item.get('role') == 'user' and 'New Review:' in str(item.get('content')) and 'DISPATCH_CODEX_CONFIRM_REVIEW_REV10.md' in str(item.get('content')):
        start = line
    if not start or item.get('type') not in ('function_call', 'custom_tool_call'):
        continue
    calls += 1
    args = item.get('arguments', item.get('input', ''))
    print(line, item.get('name'), args)
    hits = re.findall(r'(?i)\b(?:rm|rmdir|remove-item|unlink|move-item|ssh|scp|rsync|git reset|sudo|start-process)\b', str(args))
    if hits:
        print('lexical hits', line, hits)
print('from user record', start, 'through record', line, 'outer calls', calls)
assert start and calls
print('Scope: serialized call inputs including nested shell/patch source. Not OS-level tracing or evidence about other processes.')
