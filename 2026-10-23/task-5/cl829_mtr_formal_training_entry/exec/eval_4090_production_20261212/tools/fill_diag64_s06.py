"""Put the first group of the double-precision cause test into the (not yet gated) release request.  usage: python -B tools/fill_diag64_s06.py"""
from pathlib import Path

F = Path(__file__).resolve().parent.parent / 'DELIVERY_CL1017_21_S06_LEDGER_RELEASE_REQUEST_20261212.md'
t = F.read_text(encoding='utf-8')
a, rest = t.split('## 3 超线的原因：还没有查明\n', 1)
old, b = rest.split('## 4 06 的生产安排\n', 1)
new = '''## 3 超线的原因：批 128 对批 1 已查明，另外几组还没有

| 组 | 原因检验的结论 |
|---|---|
| K6 批 128 对 1（正式对证书） | **查明：单精度舍入，被折线选择放大** [C50] |
| K5、K6 批 128 对 64 | 同一检验正在 GPU1 上跑，约半小时 [N01] |
| K7 | 没有做原因检验 [N01] |

**机理：** MTR 解码时按距离挑一批地图折线。换批后距离有极小的舍入差，排在边上的折线会换，轨迹就跟着跳 [N01]。

**第一次检验没过。** 判据事先写定：每个超线动作都要有折线选择的变化 [C17]。三组都有例外，所以结论是“原因未查明” [C18][C19][C20]。
- 把两边的折线选择强制成一样，最大差从 32.2 mm 降到 0.1040 mm（批 128 对 1）[C21]、0.1421 mm（批 128 对 64）[C22]，从 2.67 mm 降到 0.1135 mm（打乱次序）[C23]。
- 剩下的略高于 0.1 mm 的调查线。我没有改判据，另写了第二次检验 [N01]。

**第二次检验：同样的动作用双精度重算，判据也事先写定 [C24]。批 128 对 1 这一组五条全过** [C51]：
- 测了 976 个动作，43 个超线动作都在内 [C52]。
- 两种打包的最大差，单精度 32.2 mm，双精度 1.63e-10 mm [C53]。
- 折线选择有变化的动作，单精度 57 个，双精度 0 个 [C54]。单精度下超 1 mm 的 22 个动作，全部伴随折线选择变化 [C55]。
- 五条判据各造了一个应当失败的例子，都被拒绝 [C56]。

**这件事对正式账本意味着什么：** 正式账本用单精度，折线选择踩在边上的动作，离双精度结果也可能差到厘米级。这组动作里两者距离的中位数是 0.0330 mm，最大 32.2 mm [C57]。这组动作特意收进了全部超线动作，不能当作整个账本的比例 [N01]。

**我为什么建议现在就放行：**
- 正式账本用的就是登记的批 128，重复前向逐位相同 [C06]。超线说的是“换一种批”时的差，正式账本里的数不会因此改变 [N01]。
- 登记的全量比较要有两份账本才做得了 [N01]。

'''
t = a + new + '## 4 06 的生产安排\n' + b
for x, y in (('- 放行到的时候第二次检验若还没跑完，我停掉它，先跑账本 [N01]。\n', '- 两件事不能同时占 GPU1。放行到时原因检验若没跑完，我先停掉自己的检验，账本优先 [N01]。\n'),
             ('换批会让个别动作的轨迹差到厘米级，首选和保留的六条都没变 [C01][C11][C12]。', '换批会让个别动作的轨迹差到厘米级，首选和保留的六条在 32 个窗口里都没变 [C01][C11][C12]。')):
    if t.count(x) != 1:
        raise SystemExit('expected once: ' + x)
    t = t.replace(x, y)
R = r'T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_read_11_out.txt'
o = lambda n, r, k=1: 'C%d | output | %s | regex %s | exactly %d\n' % (n, R, r, k)
add = (o(50, r'^VERDICT cause established: single-precision rounding, amplified by map selection$') + o(51, r'^PASS F[1-5] .+$', 5) + o(52, r'^FACT tested 976 listed 43$')
       + o(53, r'^FACT largest gap between the packings, mm: single 32\.2047 double 1\.63e-10$') + o(54, r'^FACT changed selections: single 57 actions, double 0 actions$')
       + o(55, r'^FACT above 1 mm in single: 22, of these with a changed selection 22$') + o(56, r'^SELFTEST 5/5$')
       + 'C57 | output | %s | regex ^FACT distance of single from double, mm, (largest: first packing 32\\.2068|median: 0\\.0330) .+$ | exactly 2\n' % R)
add = add.replace('32\\.2068|median', '32\\.2068\\|median')
t = t.replace('N01 | nocode', add + 'N01 | nocode')
F.write_bytes(t.encode('utf-8'))
