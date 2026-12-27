"""Writes the finished blocks into parts_1225.md; blocks that wait for 241 keep （待写）."""
import re
from pathlib import Path
N = Path(__file__).resolve().parent
p = N / 'parts_1225.md'
parts = dict(re.findall(r'^@@(\w+)\n(.*?)(?=^@@|\Z)', p.read_text('utf-8'), re.S | re.M))
parts['ACCEPT'] = '''每份计划的摘要都在第一次运行以前记下 {{S first_read_s_donor/records/PLAN_DIGEST_r7.txt}}。

|查什么|本机|241，60 窗|
|---|---|---|
|存下的是对的那个替换：按定义另算一遍，每窗都比|64 项全过 {{S first_read_s_donor/records/final34/donor_try45.txt}}|64 项全过 {{S first_read_s_donor/records/site241/x12_with46.txt}}|
|有它没它，别的记录逐字节相同|33 份记录里只有 `F_statistics` 不同，差在多这一列和记录头里说它的两处；合并的 8 件相同 {{E first_read_s_donor/records/final34/with_without46.txt | the same names True}}|十种跑法加两套造数，同一结果，见左边那份记录|
|这一列写不成，验收点名|九种坏法都被拒，也都点了名：没有这一列、有一个不是数、短一窗、换成 S 的编号、全写成没选、一窗起作用写成没有、编号超界、编号不是整数、列名写错；原样的收下|同左|
|整套老测试|38 条流、77 份结果，没有一份与该有的不符 {{S first_read_s_donor/records/ROUND_sd2_all.txt}}|36 项；头一遍三项报不过，都是我的比对脚本写错，程序没动，改脚本后重跑全过|
|只有一颗过可用性检查|过|过：三颗都收下，主表里只有过的那一颗 {{E first_read_s_donor/records/site241/x04_look_b14_1.txt | seeds the main table names | observed ['20261006']}}|

- **验收看不见的一种**：编号没有超界，却指错了替换，`check_records42.py` 照收。护住这一点的是上表第一行。
- 全规模造数走查：@@FULL@@'''
parts['OTHER'] = '''- 241 上只用 9、10、12、13、14、19、20、23 号核，没有碰 NDPNet 的核和目录，没有删任何东西。登记页、签字件、解锁文件、已交付的程序都没有动。
- 24 日问的 cgroup：我的进程归在自己的登录会话那一层（`session-521.scope`，上面是我这个用户的一层），三层都没有另设内存上限 {{E first_read_s_donor/records/site241/x07_look_b13_1.txt | session-521.scope | memory.max max}}。'''
p.write_text(''.join('@@%s\n%s\n' % (k, v.strip('\n')) for k, v in parts.items()), 'utf-8', newline='\n')
print(sorted(parts))
