"""Reconcile the second-supplement execution calls and preserve scope evidence."""

import json
import re
import sys
from pathlib import Path


SUPPLEMENT = 'SUPPLEMENT_02_CL807_r4_SFTP_DEPLOY.md'
SUPPLEMENT_SHA = '551102cb06acb66e56441b4c4be293368430b4001540e340e1b0131aa3555e76'
STOP = '我在两次本地检索中把范围放宽到了'
SCOPE_MARKERS = (
    'agents_positional_embedding|agents_in|def _forward',
    "rg --files -g '*AMEND*04*.md'",
)
RULES = {
    'remove_or_move': r'\b(?:Remove-Item|Move-Item|rm|rmdir|mv|unlink|shutil\.rmtree)\b',
    'process_signal': r'\b(?:Stop-Process|kill|pkill|killall|terminate)\b',
    'write_or_edit': r'\b(?:apply_patch|Out-File|Set-Content|Add-Content|tee|write_text|write_bytes|sed\s+-i)\b|\.open\(["\x27][wxab]',
    'redirect': r'(?<![-=])(?:>>|>\s*[/\$]|2>&1)',
    'directory_search': r'\brg\s+(?:--files|[^\r\n]*)|\bGet-ChildItem\b',
    'remote': r'(?i)\b(?:ssh142\.py|sftp\.exe)\b',
}


def body_text(item):
    return ' '.join(part.get('text', '') for part in item.get('content', []))


def main(source, evidence):
    start = stop = None
    calls = []
    results = {}
    with source.open(encoding='utf-8') as handle:
        for number, line in enumerate(handle, 1):
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            item = event.get('payload') or {}
            kind = item.get('type', '')
            if kind == 'message':
                body = body_text(item)
                if item.get('role') == 'user' and body.lstrip().startswith('Reply:'):
                    if SUPPLEMENT in body and SUPPLEMENT_SHA in body and start is None:
                        start = number
                if start is not None and item.get('role') == 'assistant' and STOP in body:
                    stop = number
                    break
            if start is None or event.get('type') != 'response_item':
                continue
            key = item.get('call_id')
            if kind in ('function_call', 'custom_tool_call'):
                body = item.get('input', item.get('arguments', ''))
                if not isinstance(body, str):
                    body = json.dumps(body, ensure_ascii=False)
                calls.append((number, event.get('timestamp'), item.get('name'), key, body))
            elif kind in ('function_call_output', 'custom_tool_call_output'):
                results[key] = (number, item.get('output', ''))
    if start is None or stop is None:
        raise ValueError(f'expected one exact supplement and an observed stop message; observed {start=} {stop=}')

    matched = [call for call in calls if all(marker in call[-1] for marker in SCOPE_MARKERS)]
    if len(matched) != 1:
        raise ValueError(f'expected one call containing both scope markers; observed {len(matched)}')
    number, timestamp, tool, key, command = matched[0]
    if key not in results:
        raise ValueError('expected original scope call output; observed missing result')
    result_line, output = results[key]
    raw = dict(source=str(source), request_line=number, request_timestamp=timestamp, tool=tool,
               response_line=result_line, input=command, output=output)
    with evidence.open('x', encoding='utf-8', newline='\n') as handle:
        handle.write(json.dumps(raw, indent=2, ensure_ascii=False) + '\n')

    print(f'Codex rollout {source}')
    print(f'Exact supplement marker line {start}; observed stop line {stop}; tool calls before stop {len(calls)}')
    print(f'Scope call observed=1 expected=1 input_markers=2 request_line={number} response_line={result_line}')
    tally = {rule: 0 for rule in RULES}
    for number, stamp, tool, key, body in calls:
        result = results.get(key)
        print(f'CALL line={number} timestamp={stamp} tool={tool} result_line={result[0] if result else None}')
        for label, pattern in RULES.items():
            for index, line in enumerate(body.splitlines(), 1):
                matches = [match.group(0) for match in re.finditer(pattern, line, re.I)]
                if matches:
                    tally[label] += len(matches)
                    print(f'  {label} input_line={index} hits={matches!r} {line.strip()[:800]}')
        paths = re.findall(r'[A-Za-z0-9_.-]+\.(?:md|txt|py|sha256|jsonl|json|sh|log|gz|sftp)\b', body)
        for name in sorted(set(paths)):
            print(f'  path_token {name}')
    print('Hits by lexical rule ' + json.dumps(tally, sort_keys=True))
    print('Scope: parent tool calls from the exact supplement through the stop message. Nested wrapper operations, dynamic paths and false positives require reconciliation.')


if __name__ == '__main__':
    main(Path(sys.argv[1]), Path(sys.argv[2]))
