"""Claims for the lines the gate of t3 refused; and three sentences made exact."""
from pathlib import Path
N = Path(__file__).resolve().parent
def edit(name, pairs):
    p = N / name; t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:60])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
STAGE = "{{L seed41.py | x = self.wait('stage_failed', ('stage', 'end') if self.truth.scanned is not None}}"
SEAL = "{{L staged_r11.py | keep(out,private,'F_product',lambda:product_record(out,draws))}}"
edit('sec2_r2.md', [
    ('|1|写 `ACCESS`，扫 5,858 个场景文件|', "|1|写 `ACCESS` {{L seed41.py | put(r.path('ACCESS', self.seed), wire(dict(}}，扫 5,858 个场景文件|"),
    ('|5|封存 `F_product`，就是这一颗的主结果|', '|5|封存 `F_product` ' + SEAL + '，就是这一颗的主结果|'),
    ('- **乙**：程序停住，给 `stage` 和 `end`。', '- **乙**：程序停住，给 `stage` 和 `end` ' + STAGE + '。'),
    ('负责人写两次 `accept`（记录没齐一次，验收拒一次）才交接。', "负责人写两次 `accept`（记录没齐一次，验收拒一次 {{L seed41.py | x = self.wait('acceptance_refused',}}）才交接。"),
    ('**每颗，`F_product` 封存以前。**', '**每颗，`F_product` 封存 ' + SEAL + ' 以前。**'),
    ('D-16 是例外，它在 `staged_r11.py` 里，', "D-16 是例外，它在 `staged_r11.py` 里 {{L staged_r11.py | item_12a={'|'.join(k):fields31.ratio(}}，"),
    ('改 `seed41.py` 一处。这个改法还没有试过。', '改 `seed41.py` 一处。这个改法还没有试过 {{N 打算，没有写代码}}。'),
    ('|`projection39.py:147`，g−B', "|{{L projection39.py | raise ArithmeticError('remainder bound failure')}}，g−B"),
    ('|`projection39.py:149`，误差', "|{{L projection39.py | raise ArithmeticError('gain-side 1 mm check failed')}}，误差"),
    ('|`projection39.py:204`，供体', "|{{L projection39.py | raise C.Stop('donor_sequence_mismatch', 'item 12a and this analysis')}}，供体"),
    ('两处验收（`check_records42.py:441`、`check_extra42.py:138`）', "两处验收 {{L check_records42.py | if set(h['item_12a']) != RATIOS or not all(}} {{L check_extra42.py | bad += ['item 12a, %s of %s: %d windows and no value'}}"),
])
edit('parts_1225.md', [
    ('`check_records42.py` 照收。', "`check_records42.py` 照收 {{L check_records42.py | j, most = t['Sdonor_choice'], max(}}。"),
    ('|乙、丙|同甲，但进程留着等人，没有回 `end` 以前还没有花掉|', '|乙、丙|同甲，但进程留着等人，没有回 `end` 以前还没有花掉 {{N 出处在第二节第 1 条}}|'),
])
print('ok')
