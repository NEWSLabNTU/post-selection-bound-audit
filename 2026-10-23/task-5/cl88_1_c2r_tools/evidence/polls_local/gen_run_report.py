"""Local only: archive the session's local check scripts and poll outputs, then build the run report from the template and
poll_011.json (the appendix is copied by program, not by hand).  No SSH."""
import hashlib
import json
import shutil
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
TASKS = HERE.parent / 'tasks'
TOOLS = Path(r'D:\Codex\2026-10-23\task-5\cl88_1_c2r_tools')
OUT = TOOLS / 'evidence/polls_local'
OUT.mkdir(exist_ok=False)
for n in ('check_poll.py', 'check_poll_006.py', 'run_facts.py', 'qa_polls.py', 'qa_eta.py', 'qa_facts.py', 'whea_parse.py', 'whea_raw.txt', 'gen_run_report.py', 'run_report_template.md'):
    shutil.copyfile(HERE / n, OUT / n)
for task, name in (('bgu8orfph', 'call_1'), ('btcha8x01', 'call_2'), ('bncouhixr', 'call_3'), ('blcxo0ty2', 'call_4'), ('bguvzqj8g', 'call_5')):
    src = TASKS / (task + '.output')
    print(name, 'output', src.is_file(), src.stat().st_size if src.is_file() else None)
    if src.is_file():
        shutil.copyfile(src, OUT / ('poll_%s.output.txt' % name))
lines = ['%s  %s\n' % (hashlib.sha256(p.read_bytes()).hexdigest(), p.name) for p in sorted(OUT.iterdir()) if p.name != 'MANIFEST.sha256']
(OUT / 'MANIFEST.sha256').write_bytes(''.join(lines).encode('utf-8'))
manifest = (OUT / 'MANIFEST.sha256').read_bytes()
row = json.loads((TOOLS / 'evidence/polls/poll_011.json').read_bytes())
res = row['result']
text = (HERE / 'run_report_template.md').read_text(encoding='utf-8')
text = text.replace('{{MANIFEST_SIZE}}', '{:,}'.format(len(manifest))).replace('{{MANIFEST_SHA}}', hashlib.sha256(manifest).hexdigest())
assert '{{' not in text
text += '## 附录 A：`progress.jsonl` 第 16–19 行原文（`poll_011`）\n\n```json\n' + '\n'.join(res['new_lines']) + '\n```\n\n'
text += '## 附录 B：工具从 `receipt_path` 读出的回执字段（`poll_011`，键 0–3 对应第 16–19 行）\n\n```json\n' + json.dumps(res['receipts'], indent=1, ensure_ascii=False) + '\n```\n'
report = TOOLS / 'STAGE_C_RUN_REPORT.md'
report.write_bytes(text.encode('utf-8'))
print('report', len(text.encode('utf-8')), hashlib.sha256(report.read_bytes()).hexdigest())
print('manifest', len(manifest), hashlib.sha256(manifest).hexdigest())
print(manifest.decode('utf-8'))
print('pycache', [str(x) for x in TOOLS.rglob('__pycache__')])
print('polls', len(list((TOOLS / 'evidence/polls').glob('poll_*.json'))), 'launch', sorted(p.name for p in (TOOLS / 'evidence/launch').iterdir()))
