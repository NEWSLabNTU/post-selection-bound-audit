from pathlib import Path
S = Path(__file__).resolve().parents[1]
d = S / 'report/DRAFT_r1.md'
t = d.read_text(encoding='utf-8')
a = '**第三次是我的脚本自动起的，违反了“不要第三次照原样跑”。** 旧脚本遇到出错最多自动重跑三次，09:24:45 起第三次时没有人拦 [C82]。'
assert t.count(a) == 1
t = t.replace(a, '**第三次照原样跑了，和负责人的要求不符。** 旧脚本遇到出错最多自动重跑三次，09:24:45 自己起了第三次 [C82]。负责人的要求到时，它已经在跑。规定的发送工具不发终止命令，我没有绕过，写了停止脚本并请示，没等到答复它就算完了；停止脚本没有发 [N07]。')
d.write_bytes(t.encode())
p = S / 'report/build_supp01.py'
s = p.read_text(encoding='utf-8')
a = "不是当时的读数')"
assert s.count(a) == 1
s = s.replace(a, a + ", ('N07', '本会话里发生的先后次序，由我说明')")
p.write_bytes(s.encode())
