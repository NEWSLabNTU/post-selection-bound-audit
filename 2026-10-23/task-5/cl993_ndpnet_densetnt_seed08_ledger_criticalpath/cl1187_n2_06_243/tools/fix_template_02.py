"""template.md: section 5 takes its numbers from outputs/ESTIMATE_N2_06.txt after the basis of the subset was corrected."""
import re
from pathlib import Path
H = Path(__file__).resolve().parents[1]; p = H / 'template.md'; a = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
E = {m[1]: m for m in re.finditer(r'^SEED06 (\S+) one_process_118_hours ([\d.]+) hours ([\d.]+) to ([\d.]+) end (\d\d-\d\d) (\d\d) to (\d\d-\d\d) (\d\d)$', (H / 'outputs/ESTIMATE_N2_06.txt').read_text(), re.M)}
def when(m): return f'{m[5]} {int(m[6])} 时到 {int(m[8])} 时' if m[5] == m[7] else f'{m[5]} {int(m[6])} 时到 {m[7]} {int(m[8])} 时'
for name, zh, tag, strong in (('zero_N1', '零幅 N1，在跑', 'C45', 0), ('zero_N2', '零幅 N2，这个包', 'C46', 0), ('subset_01m', '0.1 m 读数子集', 'C47', 1)):
    m = E[name]; t = when(m); t = f'**{t}**' if strong else t; a, n = re.subn(rf'^\| {re.escape(zh)} \| .*\[{tag}\] \|$', f'| {zh} | {m[3]} 到 {m[4]} 小时 | {t} [{tag}] |', a, flags=re.M); assert n == 1, zh
for x, y in (('后两项按行数从 N1 外推 [N02]。', '后两项按行数从 N1 外推，N1 按每窗抽取次数加权 [N02]。'), ('- **06 的 0.1 m 子集单靠 243 要到 12-20 以后。**', f'- **118 上的折算有两种口径：** 按每秒 34.7 次前向，一颗零幅 N1 是 24.0 小时，CL1180 那张表用的就是它；按每窗抽取次数加权是 {E["zero_N1"][2]} 小时 [C45]。哪种更准，要等 118 上真跑；这里用长的那种 [N02]。\n- **06 的 0.1 m 子集单靠 243 要到 {E["subset_01m"][5]} 以后。**')):
    assert a.count(x) == 1, x; a = a.replace(x, y)
p.write_bytes(a.encode('utf-8')); print(a[a.index('## 5.'):a.index('## 6.')])
