"""List tool calls in the exact Supplement 03 execution interval."""

import json
import re
import sys
from pathlib import Path


MARKER = 'SUPPLEMENT_03_CL807_r4_SCOPE_AND_RESUME.md'
DIGEST = '43d48dd0a5c11eceb9f7cd39a775a4370c2d5bfcb6252f347d8aa3ece0831915'
RULES = {
    'remove_or_move': r'\b(?:Remove-Item|Move-Item|rm|rmdir|mv|unlink|shutil\.rmtree)\b',
    'process_change': r'\b(?:taskset|renice|Stop-Process|kill|pkill|killall|terminate)\b',
    'write_or_edit': r'\b(?:apply_patch|Out-File|Set-Content|Add-Content|tee|write_text|write_bytes|sed\s+-i)\b|\.open\(["\x27][wxab]',
    'redirect': r'(?<![-=])(?:>>|>\s*[/\$]|2>&1)',
    'retrieval': r'\brg\s+(?:--files|[^\r\n]*)|\bGet-ChildItem\b',
}


def scan(source, cutoff):
    start = through = None
    calls = []
    outputs = {}
    with source.open(encoding='utf-8') as handle:
        for n, line in enumerate(handle, 1):
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            item = event.get('payload') or {}
            kind = item.get('type')
            if kind == 'message' and item.get('role') == 'user':
                body = ' '.join(x.get('text', '') for x in item.get('content', []))
                if MARKER in body and DIGEST in body:
                    start = n
            if start is None or event.get('type') != 'response_item':
                continue
            key = item.get('call_id')
            if kind in ('function_call', 'custom_tool_call'):
                value = item.get('input', item.get('arguments', ''))
                if not isinstance(value, str):
                    value = json.dumps(value, ensure_ascii=False)
                calls.append((n, event.get('timestamp'), item.get('name'), key, value))
            elif kind in ('function_call_output', 'custom_tool_call_output'):
                outputs[key] = n
                ran = json.dumps(item.get('output', ''), ensure_ascii=False)
                if re.search(r'\[ssh_log\] #' + str(cutoff) + r' host=10\.2\.15\.142 rc=', ran):
                    through = n
                    break
    if start is None or through is None:
        raise ValueError(f'exact supplement and completed wrapper call expected, observed {start=} {through=}')
    print(f'Codex rollout {source}')
    print(f'Supplement 03 user line {start}; terminal wrapper #{cutoff} output line {through}; parent calls {len(calls)}')
    counts = {name: 0 for name in RULES}
    for n, stamp, tool, key, value in calls:
        print(f'CALL line={n} time={stamp} tool={tool} result_line={outputs.get(key)}')
        for i, line in enumerate(value.splitlines(), 1):
            for label, pattern in RULES.items():
                hits = [match.group(0) for match in re.finditer(pattern, line, re.I)]
                if hits:
                    counts[label] += len(hits)
                    print(f'  {label} input_line={i} hits={hits!r} {line.strip()[:840]}')
        paths = re.findall(r'[A-Za-z0-9_.-]+\.(?:md|txt|py|sha256|jsonl|json|sh|log|gz|sftp)\b', value)
        for name in sorted(set(paths)):
            print(f'  path_token {name}')
    print('Hits by lexical rule ' + json.dumps(counts, sort_keys=True))
    print('Scope: only parent tool calls in the exact Supplement 03 interval; nested scripts, paths held in variables, and false positives are reconciled against the wrapper receipts.')


if __name__ == '__main__':
    scan(Path(sys.argv[1]), int(sys.argv[2]))
