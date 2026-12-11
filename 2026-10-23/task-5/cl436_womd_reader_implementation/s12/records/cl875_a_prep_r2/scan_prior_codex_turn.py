"""Scan the nominated Codex input records, with source line numbers and bounded output."""
import argparse
import hashlib
import json
from pathlib import Path
import re


def scan(path, first, last):
    counts = {'shell': 0, 'edit': 0, 'other': 0, 'possible_sensitive': 0}
    actions = re.compile(r'tools\.(exec_command|apply_patch|write_stdin|update_running_summary)\(')
    suspect = re.compile(r'(?i)(?<![\w.])(?:ssh(?:\.exe)?|scp|sftp|plink|rsync|Remove-Item|'
                         r'Clear-Content|Stop-Process|git\s+(?:push|reset|clean)|'
                         r'(?<![\w])(?:rm|rmdir)\s+-[rf])(?=\s|$)')
    locators = re.compile(r'(?:cl\d+[A-Za-z0-9_]+[\\/][A-Za-z0-9_./\\-]+'
                          r'|(?:\$\{[ap][a-z]?\}|\$p)[\\/][A-Za-z0-9_./\\-]+'
                          r'|C:/Users/12254/\.codex/skills/research-core/SKILL\.md)')
    picked = 0
    h = hashlib.sha256()
    with path.open('rb') as f:
        for no, raw in enumerate(f, 1):
            if not first <= no <= last:
                if no > last:
                    break
                continue
            h.update(raw)
            row = json.loads(raw)
            p = row.get('payload', {})
            if row.get('type') != 'response_item' or p.get('type') not in ('custom_tool_call', 'function_call'):
                continue
            picked += 1
            code = p.get('input', p.get('arguments', ''))
            calls = actions.findall(code)
            flags = sorted(set(t.group().lower() for t in suspect.finditer(code)))
            for call in calls:
                category = {'exec_command': 'shell', 'apply_patch': 'edit'}.get(call, 'other')
                counts[category] += 1
            counts['possible_sensitive'] += bool(flags)
            if not calls:
                counts['other'] += 1
            print(json.dumps({'line': no, 'tool': p.get('name'), 'calls': calls,
                              'candidate_command_tokens': flags, 'literal_path_hints': sorted(set(locators.findall(code)))},
                             ensure_ascii=True, sort_keys=True))
    print(json.dumps({'source': str(path), 'first_line': first, 'last_line': last, 'range_sha256': h.hexdigest(),
                      'tool_records': picked, 'calls': counts, 'parser': 'Codex rollout response tool calls'},
                     sort_keys=True))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('session', type=Path)
    p.add_argument('first', type=int)
    p.add_argument('last', type=int)
    a = p.parse_args()
    scan(a.session, a.first, a.last)
