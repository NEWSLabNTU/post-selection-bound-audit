"""The delivery drafts brought to what is known on 12-25 at 18:36. Every old text exactly once."""
from pathlib import Path
D = Path(__file__).resolve().parents[1] / 'cand/r6'


def edit(name, *pairs):
    t = (D / name).read_text('utf-8')
    for old, new in pairs:
        assert t.count(old) == 1, (name, t.count(old), old[:80])
        t = t.replace(old, new)
    (D / name).write_text(t, 'utf-8', newline='\n')


Z = 'first_read_two_kept/records/site/z10_1.txt'
edit('fill_r5.py', ("scratch_1224/cand/r5'", "scratch_1224/cand/r6'"))
edit('sec_cost.md', ('|27.5 秒 {{E first_read_two_kept/records/site/cost_full.txt | F_pick 27.5 s}}|', '|27.5 秒 {{E first_read_two_kept/records/site/cost_full.txt | F_pick 27.5 s}}，第二次量是 29.5 秒 {{E first_read_two_kept/records/site/z06_1.txt | F_pick 29.5 s}}|'),
     ('上按全规模的菜单量了一次', '上按全规模的菜单量了两次'))
edit('sec_tests.md',
     ('- **独立复核做了四轮**，找到的大多改了，最后一轮看的就是现在这一版。@REV4@', '- **独立复核做了四轮**，找到的大多改了，最后一轮看的就是现在这一版。@REV4@\n- '),
     ('- **60 窗**：@SITE60@', '''- **60 窗**：18 分钟。该过的都过，该拒的都拒，只有一个新场景先没过，@SITE60@'''),
     ('- **全规模造数走查（5,858 窗，落盘并验收一颗，三颗只过一颗的合并）**：@FULL@',
      '- **全规模造数走查（5,858 窗，落盘并验收一颗，三颗只过一颗的合并）**：定版的程序 16:58 起，18:30 完，92 分钟，检查全过 {{E ' + Z + ' | run rc 0 checks failed=0 []}}。和 13:24 那一版的同一次走查逐份比：共有的 27 份记录、合并的 8 个文件字节全同，多出来的 6 份就是三颗各两份新记录 {{E ' + Z + ' | only here [\'F_gain\', \'F_pick\'] | gone [] | other bytes [] | joint files 8 other []}}。'))
edit('body.md', ('## 十、放行件候选', '''## 十、次序那两问（统筹 18:29 转来的 {{S cl_mainline_mtr_nuplan_dev_20261225/JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md}} 第一节第 4 条）

1. **没有“换周围对象次序须过 1 毫米线才放行”这一条，不挡首读。** 四处都对过：
   - 首读入口关于次序只核一段文字，就是负责人 12-13 定的“顺序对照按双算处理” {{L release41.py | need(same(d['order_control'], ORDER_CONTROL), 'order_control')}}；
   - 免标签那一遍设了线的，是两套独立计算之间的差 {{L prelabel41.py | need(worst <= tol[1] and unequal == 0, 'second_context')}}；S0 在正式账和证书账之间的位移只记录，不设线，那是分批的差 {{L prelabel41.py | S0_F_to_C_mm=shift.document()}}；
   - 两份顺序对照账的验收核送进模型的次序、分批、键和字段，不比预测移动了多少 {{S first_read_two_kept/../tail08/ocert07_r4/verify_order.py}}；
   - WOMD 登记只要求报告顺序对照 {{E cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 6. 顺序对照（CL197 第 3 节 A）。}}。开标签以后也只算平均收益、平均绝对收益、每窗最大值的平均，没有门槛 {{L fit29/items18_k31.py | order_max=float(oj.max()) if n_occ else None}}。
2. **所以真账本上没有结果可报**：超线次数、最大差、首选换了几次，都没有量过。WOMD 上有没有等距地图折线的并列，也没有查过。
3. 要量，不需要标签：顺序对照账里每个周围对象都有一条“移到最后一个槽位、内容不变”的预测，和 S0 相比就得到。它和 nuPlan 的打乱次序不是同一种换法，数字不能直接对比。不用改首读程序，可以和模型响应表一起出，标签读过以后也能补。主线要的话说一声。

## 十一、放行件候选'''))
print('done')
