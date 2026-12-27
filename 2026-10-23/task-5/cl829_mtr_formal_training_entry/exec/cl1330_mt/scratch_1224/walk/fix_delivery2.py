"""As fix_delivery.py, the second set."""
from pathlib import Path
p = Path(__file__).with_name('delivery_body.md')
t = p.read_text('utf-8')
R = [
 ('S_donor 选中了供体场景的哪一个替换。读完就补不回来。', 'S_donor 选中了供体场景的哪一个替换 {{L staged_r11.py | S_choice=z.fit.s_choice)}}。读完就补不回来。'),
 ('13，单缺 `F_decision` 时没有机会补；', '13，单缺 `F_decision` 时没有机会补 {{L staged_r11.py | def unfinished(out):}}；'),
 ('标签已读全、主结果还没封存，这时按现在的程序，这一颗就没了。', '标签已读全、主结果还没封存，这时按现在的程序，这一颗就没了 {{L seed41.py | (\'stage\', \'end\') if self.truth.scanned is not None else (\'end\',)}}。'),
 ('“没有印例外”能不能当作零，要看 F 收没收，已写清', '“没有印例外”能不能当作零，要先看过没过检查、F 收没收，已写清（丁3）'),
]
bad = [a[:40] for a, _ in R if t.count(a) != 1]
print('wrong', bad)
if not bad:
    for a, b in R:
        t = t.replace(a, b)
    p.write_text(t, 'utf-8')
    print('written')
