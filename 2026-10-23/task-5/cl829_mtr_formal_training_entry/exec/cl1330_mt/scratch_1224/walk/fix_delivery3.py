"""As fix_delivery.py, the third set."""
from pathlib import Path
p = Path(__file__).with_name('delivery_body.md')
t = p.read_text('utf-8')
R = [('4. **批示里带三句**：坐标系；24 日的预跑算不算“干跑”；正控用哪一份。', '4. **批示里带三句**（证据清单丙3、丙5、丙6）：确认用的是哪个坐标系，投影附加登记要放行记录写明；24 日的真账本预跑加造数整链，算不算登记要的“从头到尾干跑一次”；正控用哪一份结果。')]
assert all(t.count(a) == 1 for a, _ in R)
for a, b in R:
    t = t.replace(a, b)
p.write_text(t, 'utf-8')
