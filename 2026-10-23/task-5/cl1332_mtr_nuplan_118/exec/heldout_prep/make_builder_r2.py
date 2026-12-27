"""build_walk_heldout.py -> build_walk_heldout_r2.py: the join claims point to revision 2, new claims are added.  Every replacement hits once."""
from pathlib import Path
H = Path(__file__).parent
t = (H / 'build_walk_heldout.py').read_text(encoding='utf-8')
R = [
 ("H, J = E / 'mtr_heldout_prep_20261212', E / 'mtr_label_join_20261212/r1/code'", "H, J = E / 'mtr_heldout_prep_20261212', X / 'heldout_chain/join_r2/code'\nJUD = T5 / 'cl_mainline_mtr_nuplan_dev_20261225/JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md'\nCH, KY = (X / 'total_1225/records' / n for n in ('chain.log', 'keys.log'))\nD20 = E / 'mtr_apply_20261212/DELIVERY_CL1017_20_PREP_ITEMS_20261212.md'"),
 ("'native_winner_ade_mm', 'calibrated_top1_ade_mm')\")", "'native_winner_ade_mm', 'calibrated_top1_ade_mm', 'top1_endpoint_3s_mm')\")"),
 ("\"if packing == 'formal':\", at=238)", "\"if packing == 'formal':\", at=245)"),
 ("c.line('C36', J / 'ho7b_join_reader.py'", "c.line('C36', E / 'mtr_label_join_20261212/r1/code/ho7b_join_reader.py'"),
 ("c.line('C39', J / 'postlabel_analysis_mtr.py'", "c.line('C39', E / 'mtr_label_join_20261212/r1/code/postlabel_analysis_mtr.py'"),
 ("c.line('C61', E / 'eval_4090_production_20261212/DELIVERY_CL1017_21_S06_LEDGER_RELEASE_REQUEST_20261212.md', '**留出施加程序：**')", "c.line('C61', D20, '## 3 另外补的一样：留出施加')"),
 ("TEXT = open(Path(__file__).with_name('DRAFT_WALK_HELDOUT.md'), encoding='utf-8').read()\n", """c.sha('C80', X / 'WALK_MTR_NUPLAN_HELDOUT_20261225.md', 'd39c6ebd')
c.out('C81', CH, r'^RESULT: PASS$')
c.out('C82', KY, r'^KEYS_TEST PASS')
c.line('C83', J / 'join_mtr.py', "out[5, i] = endpoint(Y, y)")
c.out('C84', CH, r'^ *[0-9]+ PASS J1 ')
c.line('C85', JUD, '改为：同一份单窗程序和绑定包（按摘要）')
c.line('C86', J / 'join_mtr.py', "ends = {name: endpoint(value, y)")
c.line('C87', JUD, '**留出账本的严格数值界：做。**')
c.line('C88', JUD, 'MTR 保持现有运算次序并写明与 Wayformer 的差只在舍入')
c.sha('C89', X / 'heldout_keys/pkg/compare_keys_mtr.py', '4b8aac59')
c.line('C90', JUD, '**留出证书账用 118 两张卡：科学上可以，三个条件。**')
c.line('C91', JUD, '**登录 241 重跑第 2 版构建程序、写施加程序和比较器：科学上无异议。**')
c.out('C92', R / 's08_checks_read_05.txt', r'^PASS K4[fc] equal 18832 of 18832$', 2)
c.line('C93', E / 'mtr_apply_20261212/r3/code/mtr_apply.py', "a.update(x_P_diff=act['P_diff']")
import json  # noqa: E402
TEXT = open(Path(__file__).with_name('DRAFT_WALK_HELDOUT_r2.md'), encoding='utf-8').read()
for k, v in json.loads((X / 'total_1225/FILL.json').read_text(encoding='utf-8')).items():
    TEXT = TEXT.replace('{%s}' % k, v) if isinstance(v, str) else TEXT
"""),
]
for a, b in R:
    if t.count(a) != 1:
        raise SystemExit('hits %d: %s' % (t.count(a), a[:90]))
    t = t.replace(a, b)
(H / 'build_walk_heldout_r2.py').write_bytes(t.encode('utf-8'))
p = H / 'patch_walk_r2.py'
s = p.read_text(encoding='utf-8')
old = "'|N6 出手标志、三个决策量、F0、难度分数|{PACK_FIELDS}|都不碰标签，由施加程序在开标签前写进动作包 [N04]|0|'"
new = "'|N6 出手标志、三个决策量、F0、难度分数|除 F0 外都在动作包里，直接读，或由存下的轨迹算 [C93]|F0 在施加程序里加一个数组，不碰标签 [N04]|0|'"
assert s.count(old) == 1
p.write_bytes(s.replace(old, new).encode('utf-8'))
print('ok')
