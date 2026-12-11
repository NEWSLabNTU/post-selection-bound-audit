"""Build checks/s21_make_final_package_v2.py from v1 (reason: checks/s21_make_final_package_v2.reason.txt) by asserted replacements."""
import difflib
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
src, dst = 'checks/s21_make_final_package_v1.py', 'checks/s21_make_final_package_v2.py'
t = (H / src).read_text(encoding='utf-8')
before = t
pairs = [
    ('"""CL583 section 4: write FINAL_PACKAGE_CL471_<time>.md',
     '"""v2 (reason: checks/s21_make_final_package_v2.reason.txt).  CL583 section 4: write FINAL_PACKAGE_CL471_<time>.md'),
    ("        ('remote/watch_v5_4.py', usage('remote/watch_v5_4.py', 'python -B -u remote/watch_v5_4.py').replace('<approved sha256>', probe), '本机起动（后台任务）'),\n"
     "        ('remote/watch_probe_v5_3.py', '不手动发送：观察每轮核对摘要后把它送进 142 的 python 标准输入', '由观察发往 142（只读）'),\n"
     "        ('checks/s19_watch_alarm_v3_1.py', usage('checks/s19_watch_alarm_v3_1.py', 'usage: ')[len('usage: '):], '本机起动（后台任务）'),\n",
     "        ('remote/watch_v5_4.py', re.sub(r'\\s*\\[[^\\]]*\\]', '', usage('remote/watch_v5_4.py', 'python -B -u remote/watch_v5_4.py')).replace('<approved sha256>', probe),\n"
     "         '本机起动（后台任务）；用法行里方括号的可选参数开训时都不用，尤其不用 --once'),\n"
     "        ('remote/watch_probe_v5_3.py', '无（由观察发送）', '观察每轮核对摘要后把它送进 142 的 python 标准输入（只读）'),\n"
     "        ('checks/s19_watch_alarm_v3_1.py', re.sub(r'\\s*\\[[^\\]]*\\]', '', usage('checks/s19_watch_alarm_v3_1.py', 'usage: ')[len('usage: '):]),\n"
     "         '本机起动（后台任务）；--log 与观察的相同；方括号的可选参数开训时不用（--after 用默认 0）'),\n"),
    ("name = 'FINAL_PACKAGE_CL471_%s.md' % now.strftime('%Y%m%dT%H%M')\n", "name = 'FINAL_PACKAGE_CL471_%s.md' % now.strftime('%Y%m%dT%H%M%S')\n"),
    ("       '没有发送任何东西，没有起动任何东西，没有用代理，没有重跑演练。' % now.isoformat(timespec='seconds'), '',\n",
     "       '没有发送任何东西，没有起动任何东西，没有用代理，没有重跑演练。' % now.isoformat(timespec='seconds'), '',\n"
     "       '本文件取代 `FINAL_PACKAGE_CL471_20261123T1433.md`（同一生成器 v1 的输出；那份 W0 的两条命令照抄了用法行里方括号的可选参数，含 --once）；生成器 v2 的原因：`checks\\\\s21_make_final_package_v2.reason.txt`。', '',\n"),
]
for a, b in pairs:
    assert t.count(a) == 1, a[:70]
    t = t.replace(a, b)
compile(t, dst, 'exec')
with open(H / dst, 'x', encoding='utf-8', newline='\n') as f:
    f.write(t)
with open(H / 'records/s21_make_final_package_v1_v2.diff', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(difflib.unified_diff(before.splitlines(), t.splitlines(), src, dst, lineterm='', n=0)) + '\n')
print('GENERATED %s %s' % (hashlib.sha256(t.encode('utf-8')).hexdigest(), dst))
