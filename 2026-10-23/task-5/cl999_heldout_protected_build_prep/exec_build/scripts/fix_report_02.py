"""CL999B: second set of exact-once edits to the refused REPORT_CL999B.md draft (gate flags of the first run)."""
p = r'D:\Codex\2026-10-23\task-5\cl999_heldout_protected_build_prep\exec_build\REPORT_CL999B.md'
t = open(p, encoding='utf-8', newline='').read()
S = '\\'
L83 = 'T5' + S + 'cl131_post_seed2_tools' + S + 'phase_b' + S + 'ssh_log' + S + '6183_10.4.42.241' + S + 'stdout.txt'
D = 'T5' + S + 'cl999_heldout_protected_build_prep' + S + 'exec_build' + S + 'COPY_DIFFS_CL999B.diff'
reps = [
    ('按所列记录重核即可。\n', '按所列记录重核即可。[N01]\n'),
    ('243 的正式根目录没有给。\n', '243 的正式根目录没有给。[N01]\n'),
    ('  - 加必填参数 `--split` 与 `--expected-recordings`；\n', '  - 加必填参数 `--split` 与 `--expected-recordings` [C97][C98]；\n'),
    ('`records' + S + 'sent_scripts_sha.txt` 末两行）。\n', '`records' + S + 'sent_scripts_sha.txt` 末两行）。[N01]\n'),
    ('没有打开的：封存切分清单，抽取清单，名字含受保护字样的任何文件；`records' + S + 'r2_243_console.txt` 第 317 至 361 行。[N01]\n',
     '没有打开的：封存切分清单，抽取清单，名字含受保护字样的任何文件。[N01]\n'),
    ('C67 | output | ' + L83 + ' | regex ^.bit_differences.: 0, | exactly 1\n',
     'C67 | output | ' + L83 + ' | regex ^..bit_differences.: 0, | exactly 1\n'),
    ('N01 | nocode |', 'C97 | line | ' + D + ' | 7 | contains "--split"\nC98 | line | ' + D + ' | 8 | contains "--expected-recordings"\nN01 | nocode |'),
]
for o, n in reps:
    assert t.count(o) == 1, repr(o)
    t = t.replace(o, n)
open(p, 'w', encoding='utf-8', newline='').write(t)
print('ok')
