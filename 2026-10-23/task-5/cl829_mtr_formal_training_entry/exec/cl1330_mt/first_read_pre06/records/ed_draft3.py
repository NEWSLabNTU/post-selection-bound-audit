from pathlib import Path
X = Path(__file__).resolve().parents[1]
d = (X / 'draft_pre06.md').read_text('utf-8')
for a, b in [
    ('{{RULING}}', '''没有新的事要裁。接着要的是两样：

1. 主线总表（二）判这一份够不够起 06。
2. 首读批示，带上签字记录里的那 13 句 [C21]。'''),
    ('{{KEPT}}', '''{{KEPT}}

- “逐个另算”是另写的一段，照定义从造数真值和账本的行直接算每一个替换的收益，不用首读的任何函数。
- 核对程序是 read54.py [C35]，核哪几样写在验收计划 r2 [C34]，两份都在看到任何结果以前定下。'''),
]:
    assert d.count(a) == 1, a
    d = d.replace(a, b)
(X / 'draft_pre06.md').write_text(d, 'utf-8', newline='\n')
print('ok')
