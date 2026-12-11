"""Build checks/s21_make_final_package_v3b.py from v2 (reasons: checks/s21_make_final_package_v3.reason.txt, ..._v3b.reason.txt)."""
import difflib
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
src, dst = 'checks/s21_make_final_package_v2.py', 'checks/s21_make_final_package_v3b.py'
t = (H / src).read_text(encoding='utf-8')
before = t
pairs = [
    ('"""v2 (reason: checks/s21_make_final_package_v2.reason.txt).',
     '"""v3b (reasons: checks/s21_make_final_package_v2.reason.txt, _v3.reason.txt, _v3b.reason.txt; v3 was not run).'),
    ("       '生成于 %s，由 `checks\\\\s21_make_final_package_v1.py` 生成。", "       '生成于 %s，由 `checks\\\\%s` 生成。"),
    ("' % now.isoformat(timespec='seconds'), '',\n", "' % (now.isoformat(timespec='seconds'), pathlib.Path(__file__).name), '',\n"),
    ("       '本文件取代 `FINAL_PACKAGE_CL471_20261123T1433.md`（同一生成器 v1 的输出；那份 W0 的两条命令照抄了用法行里方括号的可选参数，含 --once）；生成器 v2 的原因：`checks\\\\s21_make_final_package_v2.reason.txt`。', '',\n",
     "       '本文件取代 `FINAL_PACKAGE_CL471_20261123T1433.md` 与 `FINAL_PACKAGE_CL471_20261123T143357.md`（生成器 v1、v2 的输出：v1 的 W0 两条命令照抄了用法行里方括号的可选参数，含 --once；"
     "v2 的文件头仍写由 v1 生成）；生成器 v3 没有运行（格式化写错，运行之前发现）。原因：`checks\\\\s21_make_final_package_v2.reason.txt`、`checks\\\\s21_make_final_package_v3.reason.txt`、"
     "`checks\\\\s21_make_final_package_v3b.reason.txt`。', '',\n"),
]
for a, b in pairs:
    assert t.count(a) == 1, a[:70]
    t = t.replace(a, b)
compile(t, dst, 'exec')
with open(H / dst, 'x', encoding='utf-8', newline='\n') as f:
    f.write(t)
with open(H / 'records/s21_make_final_package_v2_v3b.diff', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(difflib.unified_diff(before.splitlines(), t.splitlines(), src, dst, lineterm='', n=0)) + '\n')
print('GENERATED %s %s' % (hashlib.sha256(t.encode('utf-8')).hexdigest(), dst))
