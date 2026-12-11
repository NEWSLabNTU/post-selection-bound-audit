"""CL999B: one-off edits to the not-yet-gated REPORT_CL999B.md draft (exact-once replacements)."""
p = r'D:\Codex\2026-10-23\task-5\cl999_heldout_protected_build_prep\exec_build\REPORT_CL999B.md'
t = open(p, encoding='utf-8', newline='').read()
S = '\\'
L = 'T5' + S + 'cl131_post_seed2_tools' + S + 'phase_b' + S + 'ssh_log' + S + '6186_10.4.42.241' + S
reps = [
    ('Action: run scripts' + S + 'r8_241_resume.sh [C90]\n', 'Action: none\n'),
    ('C82 | line | ' + L + 'stdout.txt | 40 | contains ": 0"\n',
     'C82 | line | ' + L + "stdout.txt | 40 | contains \"lines not ending in ': OK': 0\"\n"),
    ('C96 | exec | ' + L + 'meta.json | rc 0\n', ''),
    ('| ssh_log #6186 stdout 与 meta [C90] |', '| ssh_log #6186 stdout 与 meta [C90][C90b] |'),
]
for o, n in reps:
    assert t.count(o) == 1, repr(o)
    t = t.replace(o, n)
open(p, 'w', encoding='utf-8', newline='').write(t)
print('ok')
