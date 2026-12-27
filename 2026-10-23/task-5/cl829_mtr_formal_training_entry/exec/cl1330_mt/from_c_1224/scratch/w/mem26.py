from pathlib import Path
M = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory')
f = M / 'mtr-womd-codex-seat-takeover-20261222.md'
t = f.read_text('utf-8')
f.write_text(t.rstrip('\n') + """

## STATE 12-23 19:25 PC (CURRENT, read this block)
- **First-read parent DELIVERED**: Q\\DELIVERY_FIRST_READ_PARENT_MTR_20261223.md, SHA-256 0a77d4b877db5189d150716184c9e606d1c7c34e26da450a4d1336838791f1dd, gate v6 PASS (receipt beside it). Q = T5\\cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_parent. Never rewrite it; a correction is a new file.
- Program version = edit25 (seed41 9649eb5c, parent41 09ced09b); release draft 70be379a (60 open fields; signed page 6d87b6c7 is only in the draft, never in a program).
- Both O_CERT CLOSED (07 9a610549, 08 af55266b); nothing more to look at on 139. Trial a03 on 241: 1 h 58 min, one process 5.6 GB peak. Never repeat it without need.
- Waiting for rulings (section 6 of the delivery): cv_rule, annotation_absent (no_label_rows needs a one-line change in fit29/main.py), tolerances; accept; validity only until 06 opens; 07/08 ledgers 139 to 241 (about 230 GB); one read-only look at receipts on 241/139; C stop-and-ask. Missing from others: scene list path, label source, science-lock file, access-log writer.
- After the rulings: install the chosen changes, retest, new draft, then a 60-window made-up run of the final version on 241 (under 20 min estimated). No first read, no labels, science lock stays.
""", 'utf-8', newline='\n')
i = M / 'MEMORY.md'
t = i.read_text('utf-8')
lines = t.split('\n')
n = [k for k, x in enumerate(lines) if x.startswith('- [MTR WOMD executor seat, back from Codex')]
assert len(n) == 1, n
lines[n[0]] = '- [MTR WOMD executor seat, back from Codex 12-22 17:03](mtr-womd-codex-seat-takeover-20261222.md) — CURRENT 12-23 19:25, read the LAST block: first-read parent delivered (0a77d4b8), both O_CERT closed, 241 trial done; waiting for the owner\'s rulings; science lock stays'
i.write_text('\n'.join(lines), 'utf-8', newline='\n')
print(lines[n[0]])
