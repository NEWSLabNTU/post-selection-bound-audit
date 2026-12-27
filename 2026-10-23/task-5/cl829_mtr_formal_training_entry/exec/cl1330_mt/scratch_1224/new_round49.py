"""Makes first_read_two_kept from first_read_s_donor: programs, tests, scripts; no deliveries, no outputs. Refuses if it is there. Then compares every copied file with its source."""
import hashlib
import shutil
import sys
from pathlib import Path
M = Path(__file__).resolve().parents[1]
V, W = M / 'first_read_s_donor', M / 'first_read_two_kept'
W.mkdir()
skip = shutil.ignore_patterns('__pycache__')
for d in ('code', 'rehearsal', 'dress', 'watch'):
    shutil.copytree(V / d, W / d, ignore=skip)
for d in ('records', 'site241'):
    (W / d).mkdir()
    for p in (V / d).iterdir():
        if p.is_file() and p.suffix in ('.py', '.sh', '.part'):
            shutil.copy2(p, W / d / p.name)
for p in V.glob('*.py'):
    shutil.copy2(p, W / p.name)
h = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
files = [p for p in W.rglob('*') if p.is_file()]
bad = [str(p) for p in files if h(p) != h(V / p.relative_to(W))]
print('files', len(files), 'code', sum('code' in p.relative_to(W).parts[:1] for p in files), 'different from their source', bad)
(W / 'records' / 'RULING_20261225_JOINT_AND_TWO.txt').write_text(
    '负责人 2026-12-25 约 14:50 转来（对话原话）：\n'
    '这是主线总表（二）对你 13:24 交付的答复：合并那一处改，每颗那一段不改。同一次换版里多留两样，我已同意。照件办；第三节要的三件事实、新程序清单摘要和重测用时随交付报。\n'
    r'D:\Codex\2026-10-23\task-5\cl_mainline_round_20261225_pm\NOTE_TO_MTR_SESSION_JOINT_AND_TWO_RETAINED_20261225.md' '\n'
    'f00ae4eb3fa21f9764ec9fc3604513b16b91534a3576cf46ca9623be554b8d31\n', 'utf-8', newline='\n')
sys.exit(bool(bad))
