from pathlib import Path
N = Path(__file__).resolve().parent
def edit(p, pairs):
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (p.name, t.count(a), a[:60])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
WF = 'cl1315_wf_first/native_provider.py'
edit(N / 'sec2_r2.md', [
    ('一是不会触发：除标注以外，每一行都在真账本上看过或走过。', '一是不会触发：除标注那一类和 G-07 以外，每一行都在真账本上看过或走过。'),
    ('这等于同一套规则在真文件上走通过。\n   - **请统筹核一句：Wayformer 首读是不是已经把标注读完。** 不是的话，', '这等于同一套规则在真文件上走通过。\n   - **请统筹核一句：Wayformer 首读有没有一颗把场景文件和标注都读完、没有停。** 场景文件那一半管的是下面第 6 条第 1 点。标注没有读完的话，'),
    ('旁证是有的：Wayformer 首读 06', '真值不分颗，三颗是同一批窗、同一批场景文件。Wayformer 的程序对每一窗都要求三十帧全有效，有一窗不满就停 {{E ' + WF + " | need(valid.all())}}；它只要有一颗扫完了，这一条对 MTR 三颗就都成立。已经看到的：它 06"),
    ('。07、08 两份我没有看。', '。'),
])
edit(N / 'parts_1225.md', [('同一结果，见左边那份记录|', '结果相同 {{E first_read_s_donor/records/site241/x12_with46.txt | the same names True}}|')])
edit(N.parents[1] / 'first_read_s_donor/records/stops47/short47.py', [
    ('不能。旁证：Wayformer 首读 06 的资格回执在，窗数 5,858，它的程序也要求每窗三十帧都有效', '不能。旁证：真值不分颗；Wayformer 的程序对每一窗也要求三十帧全有效，它有一颗扫完就够，见第二节第 6 条')])
print('ok')
