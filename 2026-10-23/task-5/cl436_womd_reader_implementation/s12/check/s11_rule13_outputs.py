"""CL436, discipline v3 rule 13: what the outputs of the content searches held, where s10 showed too little to say.

Opens the one named transcript only. Every digit is masked, lines are cut short, and a line shape is printed once.
"""
import json
import pathlib
import re

LOG = pathlib.Path(r'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\5fb93c94-6156-4b8b-95ec-a6e74bfd5adf.jsonl')
SHELL = {106: 'A014', 107: 'A015', 148: 'A022', 251: 'A034', 546: 'A054', 552: 'A056', 718: 'A068', 745: 'A074', 1411: 'A102'}
AFTER = ('s_44_real_partition.sh', 's_40_rehearsal_survey.sh', 's_42_train_probe.sh', 's_50_cl308_real_survey.sh',
         'r02_disks_training_side.sh', 'r07_sources_for_J.sh', 'r09_unit_statement.sh')
BODY = ('f2_release.py', 'tail_new.py')

calls, results = [], {}
with open(str(LOG), encoding='utf-8') as f:
    for raw in f:
        try:
            r = json.loads(raw)
        except ValueError:
            continue
        c = (r.get('message') or {}).get('content')
        for x in c if isinstance(c, list) else ():
            if not isinstance(x, dict):
                continue
            if x.get('type') == 'tool_use':
                calls.append((r.get('timestamp') or '', x['name'], x.get('input', {}), x['id']))
            elif x.get('type') == 'tool_result':
                body = x.get('content')
                if isinstance(body, list):
                    body = '\n'.join(y.get('text', '') for y in body if isinstance(y, dict))
                results[x.get('tool_use_id')] = str(body)


def show(uid):
    seen = {}
    for line in results.get(uid, '').split('\n'):
        key = re.sub(r'\d+', '#', re.sub(r'\b[0-9a-f]{16,64}\b', '<hex>', line))[:120]
        seen[key] = seen.get(key, 0) + 1
    for key, n in list(seen.items())[:75]:
        print('  %3d x %s' % (n, key))
    if len(seen) > 75:
        print('  ... %d further shapes' % (len(seen) - 75))


shell = [c for c in calls if c[1] in ('Bash', 'PowerShell')]
for n, label in sorted(SHELL.items()):
    print('##', label)
    if label == 'A034':
        print('  cmd |', shell[n][2].get('command'))
    show(shell[n][3])
for name in AFTER:
    hit = [c for c in shell if re.search(r'ssh_log\.py[^\n]*--script \S*' + re.escape(name), c[2].get('command', ''))]
    print('## remote', name, 'sending commands', len({c[3] for c in hit}))
    if hit:
        show(hit[0][3])
for name in BODY:
    for c in calls:
        if c[1] == 'Write' and str(c[2].get('file_path', '')).endswith(name):
            print('## body', name)
            for line in c[2].get('content', '').split('\n'):
                if re.search(r'\b(entry|pkg_root)\b', line):
                    print('  ', line[:200])
            break
