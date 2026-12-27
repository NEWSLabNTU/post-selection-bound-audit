from pathlib import Path
V = Path(__file__).resolve().parents[2] / 'first_read_s_donor'
t = (V / 'ACCEPTANCE_PLAN_r4.md').read_text('utf-8')
for a, b in [
    ('验收计划 r4\n', '验收计划 r5\n'),
    ('代替 r3（留着）。r3 跑过一遍，本机没有不过的；三位独立读者指出：记录头没有说明这一列怎么数，照字面读会算出偏小的界；几处测试只印不核。所以改了说明文字，换了更严的测试，全部从头再跑。写于第二次改动以后、第一次运行之前。',
     '代替 r4（留着）。r4 在同一版程序上跑完：本机全过；241 上三处报不过，都出在我的测试程序，程序的字节没有改。**T1 到 T5 的这几处改法写在它们跑过以后，不是事先写的；T6 还没有跑，它那一行没有变。** 三处是：'
     '一，`with_without44.py` 只认 `F_statistics` 这个名字，写第三次才写成的那份叫 `F_statistics_3`，被算成多出来的不同，改为各按自己的名字比；二，它比的是旧版本没有跑完的一次，改和 b08 比，那里是同一版旧程序、同一份数据，跑完了；'
     '三，`donor_try44.py` 要求至少有一窗能拿 S 的下标来比，241 这批数据里没有这样的窗，改为每一个起作用的窗，菜单里其余的替换全都要对不上，比原来严。'),
    ('`donor_try44.py` meaning', '`donor_try45.py` meaning'),
    ('下标错一位：每一个起作用的窗都对不上；换成 S 那一列：凡有增益可比的都对不上', '菜单里其余每一个替换（轨迹不同的）：在每一个起作用的窗都对不上；S 那一列指着别的替换时，同样对不上'),
    ('same 和 `with_without44.py`', 'same 和 `with_without46.py`'),
]:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
with open(V / 'ACCEPTANCE_PLAN_r5.md', 'x', encoding='utf-8', newline='\n') as f:
    f.write(t)
