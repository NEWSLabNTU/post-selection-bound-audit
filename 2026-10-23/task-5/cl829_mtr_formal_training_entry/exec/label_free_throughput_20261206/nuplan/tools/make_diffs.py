"""Unified diffs of the derived throughput files against C04 entry.py and C05 mtr_adapter.py."""
import difflib
import sys
from pathlib import Path

T5 = Path(r'D:\Codex\2026-10-23\task-5')
N = Path(__file__).resolve().parents[1]
W = T5 / 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work'
pairs = [(W / 'entry.py', N / 'derived/entry_tp.py', 'DIFF_C04_entry_vs_entry_tp'),
         (W / 'mtr_adapter.py', N / 'derived/mtr_adapter_tp.py', 'DIFF_C05_mtr_adapter_vs_mtr_adapter_tp')]
for old, new, name in pairs:
    a = old.read_text(encoding='utf-8').splitlines(keepends=True)
    b = new.read_text(encoding='utf-8').splitlines(keepends=True)
    d = ''.join(difflib.unified_diff(a, b, str(old), str(new)))
    out = N / 'records' / (name + '_' + sys.argv[1] + '.diff')
    out.write_text(d, encoding='utf-8')
    plus = sum(1 for l in d.splitlines() if l.startswith('+') and not l.startswith('+++'))
    minus = sum(1 for l in d.splitlines() if l.startswith('-') and not l.startswith('---'))
    print(name, 'added', plus, 'removed', minus, 'file', out.name)
