"""Scan the current Codex rollout from the exact user request marker."""
import json
import re
import sys
from pathlib import Path

MARKER = 'New Task:'
DISPATCH = 'DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md'
RULES = {
    'remove_or_move': r'\b(?:Remove-Item|Move-Item|rm|rmdir|mv|unlink|shutil\.rmtree)\b',
    'process_signal': r'\b(?:Stop-Process|kill|pkill|killall|terminate)\b',
    'write_or_edit': r'\b(?:apply_patch|Out-File|Set-Content|Add-Content|tee|write_text|write_bytes|sed\s+-i)\b|\.open\(["\x27][wxab]',
    'redirect': r'(?<![-=])(?:>>|>\s*[/\$]|2>&1)',
}
start = None
calls = []
results = {}
source = Path(sys.argv[1])
with source.open(encoding='utf-8') as handle:
    for line_number, line in enumerate(handle, 1):
        try:
            record = json.loads(line)
        except json.JSONDecodeError:
            continue
        item = record.get('payload') or {}
        if item.get('type') == 'message' and item.get('role') == 'user':
            body = ' '.join(x.get('text', '') for x in item.get('content', []))
            if body.lstrip().startswith(MARKER) and DISPATCH in body and start is None:
                start = line_number
        if start is None or record.get('type') != 'response_item':
            continue
        kind = item.get('type') or ''
        key = item.get('call_id')
        if kind in ('function_call', 'custom_tool_call'):
            calls.append((line_number, record.get('timestamp'), item.get('name'), key, item.get('input', item.get('arguments', ''))))
        if kind in ('function_call_output', 'custom_tool_call_output'):
            results[key] = line_number
assert start is not None
print(f'Codex rollout {source}')
print(f'User marker line {start}; snapshot through line {line_number}; tool calls {len(calls)}')
for n, observed, tool, key, body in calls:
    print(f'CALL line={n} timestamp={observed} tool={tool} result_line={results.get(key)}')
    if not isinstance(body, str):
        body = json.dumps(body, ensure_ascii=False)
    for labels, pattern in RULES.items():
        for index, line in enumerate(body.splitlines(), 1):
            matches = [m.group(0) for m in re.finditer(pattern, line, re.I)]
            if matches:
                print(f'  {labels} input_line={index} hits={matches} {line.strip()[:400]}')
    for name in sorted(set(re.findall(r'''[A-Za-z0-9_.-]+(?:\.[A-Za-z0-9_.-]+)*\.(?:md|txt|py|sha256|jsonl|json|sh|log)''', body))):
        print(f'  path_token {name}')
print('Scope: parent Codex rollout calls only; nested wrapper writes, file arguments supplied by variables, and internal tool actions require manual reconciliation.')
