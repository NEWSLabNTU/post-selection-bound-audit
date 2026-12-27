import csv
import json
import sys
from collections import Counter
from pathlib import Path

B = Path(sys.argv[1])
TSV = B / 'first_read_s_donor/records/stops47/STOPS_WITH_TRACE.tsv'
OUT = B / 'scratch_1224/stops/rows/D.json'
FILES = ('fit29/joint.py fit29/dual.py fit29/fitted24.py fit29/gain20.py fit29/tables21.py fit29/executed29.py mtr_parent29.py mtr_sink40.py '
         'paper23.py paper24.py paper29.py paper_routes23.py fields31.py').split()
R3 = 'D:/Codex/2026-10-23/task-5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md'
LOCK = 'D:/Codex/2026-10-23/task-5/cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md'
E = []


def m(f, *lines):
    return ['%s:%d' % (f, k) for k in lines]


def add(members, **k):
    k.setdefault('ties', False)
    k.setdefault('note', '')
    E.append(dict(id='D-%02d' % (len(E) + 1), members=members, **k))


SEED_LOST = '没人接住：staged_r11.py:437 不在 try 里，seed41.py:262 接住后记 HOLD stage_failed，只许 stage 或 end。stage 再来一次用同样的字节，同样停；end 则这颗标签用掉、没有 HANDED，后面的种子和联合步都不开始'
JOINT_STOP = '没人接住：staged_r11.combined 直接抛出，joint41.py:56 记 stopped、退出 10，主表和其余七个成员都不写。联合步不用标签，可再起，但同样的输入同样停，要改程序并重新批准；三颗封存的记录还在'
SUPP = '接住：mtr_parent29.py:88，状态 5，主表已在 joint/aNN 里，补充表整张没有。check_extra42.py:101-102 因此判拒，joint41 退出 1；联合步没有 accept，再起会同样判拒，由人认定'
MADE = '造数整段读取（25 窗）里走到联合步的各次都执行过这里、没有停；自写随机数检查 tmp_D/algebra_d.py（5,858 行，九种情形，含每窗增益量级 100 米、S 或 N6 从不出手、两颗或一颗通过）都不停。真账本 5,858 窗上的联合步：预跑不含它，CONTEXT.md 第 25 行说今天正在跑，我没有看到结果'
PRE = '真账本免标签预跑（12-24，三颗各 5,858 窗，替身真值）整段走过未停；造数各次也走过'

# ---------------------------------------------------------------- 一颗之内：dual.one
add(m('fit29/dual.py', 10, 13, 22, 23, 29), reached='after_open', kind='LABEL',
    condition='vector: a.shape==(n,) and np.isfinite(a).all()；用于 baseline、external、N6、S 总量，W1..W4，第二套的 C、W1..W4',
    meaning='八列主表用到的每条逐窗向量都要有全部窗，而且每个数有限。',
    source='程序自设；dual.py:1-3 "Supply only already aligned, eligible rows."',
    stops='这一颗的主结果', main_state='没封存', main_depends='依赖：主表八列就由这些向量相减得到', way_on=SEED_LOST,
    label_free='能：前面 native.finite、independent.compare_fold:216、check_train:256 已逐条要求有限且形状相同，走到这里不会再停',
    checked=PRE, note='第 10、13 行是公用函数，联合步的 dual.summarize 也用它们（见 dual.py:72 那一条）。')
add(m('fit29/dual.py', 16, 26), reached='after_open', kind='LABEL',
    condition='same(x,y,eps)，八个恒等式：W3=external，W4=N6-b，W2=S-N6，W1=S-b，W1=W4+W2，b+W4=N6，b+W1=S，b+W4+W2=S；eps=1e-7',
    meaning='八列之间的加减关系逐窗成立，差不超过 1e-7 毫米。',
    source='%s:58 "W1=W4+W2 for paired point estimates and each common bootstrap draw"；容差 %s:49 "第一格对每个量按它存的单位生效"' % (R3, LOCK),
    stops='这一颗的主结果', main_state='没封存', main_depends='依赖：这是主表各列自身的加减关系', way_on=SEED_LOST,
    label_free='能：W1..W4 就是同一批总量相减（native.py:148-149），差只有舍入；要单窗增益到约 1e9 毫米（上千公里）舍入才到 1e-7',
    checked=PRE + '；随机数检查里增益量级 100 米不停，量级 10 公里、尾部上千公里才停在第 26 行', note='main.py:54 在前面已用同一容差查过其中两个。')
add(m('fit29/dual.py', 31), reached='after_open', kind='LABEL',
    condition='same(main,independent,eps)，第二套的八列是 (c, ct, ninc, c+ninc, extra, sinc, c+sinc, c-ct)',
    meaning='两套独立拟合算出的八列逐窗相差不超过 1e-7 毫米，其中 N6、S 总量和 C 减 W3 三列比的是两项之和或差。',
    source='%s:56 "比的时候标签已经打开，F 还没有封存；超了容差，那一颗的读取多半就丢了"；容差 %s:49' % (LOCK, LOCK),
    stops='这一颗的主结果', main_state='没封存', main_depends='依赖：它是八列的第二次计算', way_on=SEED_LOST,
    label_free='部分：差多大取决于真标签下拟合的数值条件；替身真值上量过最大 1.5e-11，离 1e-7 有数千倍',
    checked=PRE + '（两套最大差 1.5e-11，容差 1e-7）；随机数检查证实 C 与 W4 各差 0.9e-7 且同向时停在这里',
    note='比 independent.compare_fold:216 严：那里 C、W4、W1 各自不超过 eps 就过，这里还比它们的和，最坏可到两倍 eps。并列或相同预报若使两套选得不同，先在 compare_fold:203、211 就停，走不到这里。')

# ---------------------------------------------------------------- 联合步：主表依赖的
add(m('fit29/dual.py', 37, 55, 63), reached='joint', kind='SELF',
    condition='M.ndim==2 and M.shape[1]==n and M.dtype.kind in "iu" and 0<=M<n；passed==通过闸的种子；x.shape==ref.shape==(n,8)',
    meaning='联合步第二遍算带宽时，抽样矩阵、通过的种子名单和八列的形状都要对得上。',
    source='%s:60 "Scene-equal paired resampling, common rows across arms and seeds"' % R3,
    stops='主表的写出', main_state='主表没写出', main_depends='依赖：八列的带宽用这同一份抽样', way_on=JOINT_STOP,
    label_free='能：抽样由 common41.registered 用固定种子生成，compare_indices 在前面逐块比过；形状来自验过摘要的封存记录', checked=MADE)
add(m('fit29/dual.py', 72, 73), reached='joint', kind='LABEL',
    condition='arr=vector(r,3)；same(arr,guard[col],eps)，eps 取通过各颗里最大的',
    meaning='八列每一列的点值和上下界，用第二套拟合、另一种求和与分位数写法重算，相差不超过 1e-7 毫米（每颗和合并都比）。',
    source='程序自设；dual.py:35 "Same scenario indices. Count multiplicities instead of indexing the main gain vectors."',
    stops='主表的写出', main_state='主表没写出', main_depends='依赖：比的就是主表要写的那 24 个数', way_on=JOINT_STOP,
    label_free='能：各颗 dual.one 过了，逐窗差不超过 eps，均值和分位数的差也就不超过 eps，只剩舍入', checked=MADE,
    note='只有某颗的两套差本来就贴着 1e-7 时舍入才可能把它推过去；实测差约 1e-11。')
add(m('fit29/joint.py', 6, 32, 34, 35), reached='joint', kind='SELF',
    condition='products、ordered、errors 的键都是三颗；n==len(set(ids)) and n>4 且三颗名单相同；M.shape==(20000,n)，整数，0<=M<n',
    meaning='三颗种子齐全、窗名单唯一且相同、抽样矩阵是登记的 20000 行。',
    source='%s:62 "the joint consumer requires three completed seed status records"；%s:60 "PCG64 seed 20261115, first 2000 rows for base quantities followed by 18000"' % (R3, R3),
    stops='主表的写出', main_state='主表没写出', main_depends='依赖：点值和带宽都在这份名单与抽样上算', way_on=JOINT_STOP,
    label_free='能：名单取自输入文件，combined 把同一份名单交给三颗；抽样种子固定', checked=MADE, note='第 6 行是公用的 need。')
add(m('fit29/joint.py', 37), reached='joint', kind='LABEL',
    condition='len(errors[s])==n and np.isfinite(errors[s]).all() for s in passed',
    meaning='每颗通过的种子，每个窗的 S0 误差都有，而且有限。', source='%s:61 "Delta_W = 1%% of passing seeds\' mean all-final native Top-1 ADE in mm"' % R3,
    stops='主表的写出', main_state='主表没写出', main_depends='依赖：Delta 和 m 由这些误差求均值', way_on=JOINT_STOP,
    label_free='能：三颗各自读取时 three_r3.py:37、41 已要求有限和个数，封存时 staged_r11.py:434 又与 F 日志逐位比过', checked=MADE)
add(m('fit29/joint.py', 8), reached='joint', kind='LABEL',
    condition='band: x.shape==(M.shape[1],) and np.isfinite(x).all()',
    meaning='求点值和带宽的每条逐窗向量要完整且有限。', source='%s:60 "Scene-equal paired resampling, common rows across arms and seeds"' % R3,
    stops='主表的写出', main_state='主表没写出', main_depends='依赖：W1..W4 和八列的带宽都由它算', way_on=JOINT_STOP,
    label_free='能：dual.one 已对同一批向量要求过', checked=MADE,
    note='合同第 61 行写的是 "nonfinite dependencies NA"，即非有限时记 NA、别的终点照出；程序是整步停。因为前面都已保证有限，实际不会遇到。同一函数也给 paired() 的 C 对 F 用，那里每颗各自接住（staged_r11.py:570），只丢 C 的表。')
add(m('fit29/joint.py', 12), reached='joint', kind='LABEL',
    condition='all(map(isfinite,(g,l,u,d))) and u>=l and d>0',
    meaning='给 A 到 E 状态时，点值、上下界和 Delta 都有限，上界不低于下界，Delta 大于零。',
    source='%s:61 "take the first matching state in A–E order ... nonfinite dependencies NA"' % R3,
    stops='主表的写出', main_state='主表没写出', main_depends='依赖：状态列写在主表里', way_on=JOINT_STOP,
    label_free='能：Delta 是平均误差的百分之一，只要不是每个窗都零误差就大于零；上下界来自同一次分位数', checked=MADE + '；增益全为零时得 D，不停')
add(m('fit29/joint.py', 46), reached='joint', kind='SELF',
    condition="if any(a is None ...): need(name=='W3')", meaning='四个终点里只有 W3 允许整列没有。',
    source='%s:58 "W3 is pending without its table"' % R3, stops='主表的写出', main_state='主表没写出', main_depends='依赖：缺的是主表的列', way_on=JOINT_STOP,
    label_free='能：训练侧校正表必须在（main.py:37 need(train is not None)），四列都不会是 None，这一行走不到', checked='没有走到过；读码可知走不到',
    note='若真有 W3 为 None，dual.one:22 会更早停。')

# ---------------------------------------------------------------- 主表不依赖、却能拦住主表：联合步
B0 = '不依赖：只有补充表的四个非负总量（h_S、h_N、p、q）用它，主表的 W2 点值带宽另有出处'
SRC0 = '程序自设；gain20.py:3 "A defect in an existing arm, support, or point is not an optional missing statistic."（来自 CL1320、CL1321，不在所列文件内）'
NOTE0 = '补充表的规则，却排在主表写出之前（staged_r11.py:522 在 combined 里）。mtr_parent29.py:12-13 自己写的本意是补充表出错时主表照交，这一步做不到。'
add(m('fit29/gain20.py', 17, 20, 24, 40), reached='joint', kind='LABEL',
    condition='number: 实数、非布尔、有限；same(x-y,d,eps)：逐窗 |W1-W4-W2|<=eps',
    meaning='补充表逐窗核 W1 减 W4 等于 W2，差不超过 1e-7 毫米，且每个数有限。', source=SRC0,
    stops='主表的写出 / 补充表', main_state='主表没写出', main_depends=B0, way_on=JOINT_STOP,
    label_free='能：dual.one:26 对同一批数、同一容差查过 W1=W4+W2，只差加减次序的舍入', checked=MADE, note=NOTE0 + ' 第 17、20、24 行是公用函数。')
add(m('fit29/gain20.py', 50) + m('fit29/fitted24.py', 34), reached='joint', kind='LABEL',
    condition='same(u,v,eps)：fsum(w*x) 对 joint.band 的点值；g.same(d, 各颗 W2 点值的均值, eps)：对合并的 W2 点值',
    meaning='补充表自己加出的 W1、W4、W2 均值要等于主表的点值，各颗 W2 的均值要等于合并的点值。', source=SRC0,
    stops='主表的写出 / 补充表', main_state='主表没写出', main_depends=B0, way_on=JOINT_STOP,
    label_free='能：同一批数的两种求和，差是舍入，约 1e-11 以下', checked=MADE, note=NOTE0)
add(m('fit29/gain20.py', 34, 35, 36, 48) + m('fit29/fitted24.py', 26), reached='joint', kind='SELF',
    condition='number(eps)>=0 and len(weight)==len(triples)>0；w>0 且有限；|sum(w)-1|<=1e-12；len(points)==3；三条向量都是 (n,)',
    meaning='补充表的等权重合计为 1，条数和向量长度对得上。', source=SRC0,
    stops='主表的写出 / 补充表', main_state='主表没写出', main_depends=B0, way_on=JOINT_STOP,
    label_free='能：只由窗数决定；5,858 个 1/5858 精确求和已试过', checked=MADE, note=NOTE0)
add(m('fit29/gain20.py', 72, 73, 75) + m('fit29/tables21.py', 11, 12, 13, 15, 16, 24, 25), reached='joint', kind='SELF',
    condition='行名、种子次序、键集合、单元格恰为 h_S/h_N/p/q 四个有限数',
    meaning='补充表排版时，种子名单、键和四个总量的样子要对。', source='程序自设；tables21.py:1-2 "Restricted table projection only."',
    stops='主表的写出 / 补充表', main_state='主表没写出', main_depends=B0, way_on=JOINT_STOP,
    label_free='能：键和名单都由同一段程序现做；两颗或一颗通过的样子也试过', checked=MADE, note=NOTE0)
add(m('fit29/tables21.py', 26), reached='joint', kind='LABEL', condition='all(v>=0 for v in clean[str(s)].values())',
    meaning='四个总量 h_S、h_N、p、q 都不为负。', source='程序自设', stops='主表的写出 / 补充表', main_state='主表没写出', main_depends=B0, way_on=JOINT_STOP,
    label_free='能：四个量是 max(.,0) 的加权和，不可能为负', checked=MADE,
    note=NOTE0 + ' 第 24-26 行只在单元格不是 None 时才查；gain20.py:57 差得多时返回 None，不停，但补充表那几格空着，check_extra42.py:155 判拒。')

# ---------------------------------------------------------------- 主表不依赖、却能拦住 F_product 封存：一颗之内
add(m('fit29/joint.py', 16), reached='after_open', kind='LABEL',
    condition='len(a)==n and np.isfinite(b).all() and not np.isinf(a).any()',
    meaning='第 12a 项（真残差安慰剂）的分母每窗都有限，分子不得是无穷（没有供体的窗可以缺）。',
    source='%s:63 "zero denominator NA; no donor availability shrinkage of unrelated primary outcomes"' % R3,
    stops='这一颗的主结果', main_state='没封存', main_depends='不依赖：W1..W4 和八列不用 12a，但 12a 的结果写在 F_product 的头里（staged_r11.py:184），算不出就封不了',
    way_on='接住：staged_r11.keep():164 试两次都同样失败；seed41 再自动 finish 两次，仍失败则 HOLD records_open，因为 F_product 没封存，只许 finish 或 end（seed41.py:293），没有 accept。重复同样失败',
    label_free='能：分母是非负增益的最大值，供体只取误差大于零的（cl240_core.py:113），分子有限', checked=PRE + '；联合步里收到的是零占位（staged_r11.py:354），不会停',
    note='它不停的那一支也要知道：真增益均值恰为零时 point=None（第 20 行），合同第 63 行正是 "zero denominator NA"，但 check_records42.py:441 与联合验收 check_extra42.py:138-139 都会判拒；后一处没有 accept 可用。')
add(m('fields31.py', 26, 37), reached='after_open', kind='SELF',
    condition="if k in out: raise ValueError('two keys with one name')；raise TypeError(type(x).__name__)",
    meaning='写进记录头的表里不得有两个同名的键，也不得有 JSON 写不了的类型。', source='程序自设；fields31.py:18 "JSON values only. Tuples become lists, keys become text."',
    stops='这一颗的主结果 / 只这一项分析 / 验收', main_state='没封存',
    main_depends='不依赖：转写的是闸、原生 Top-1 合计、出手份额、12a 和整张统计表',
    way_on='在 product_record 里停：keep() 两次、finish 两次都同样失败，HOLD records_open 只许 finish 或 end。在 statistics_record 里停：只少 F_statistics，可 accept。在联合步 fields31.record 里停：mtr_sink40.py:129 接住，主表已写出，统计成员缺，联合验收判拒',
    label_free='能：键名是固定文字，值只有数、布尔、None 和文字；非有限数写成 nonfinite，不停', checked=PRE + '；第 37 行从未走到',
    note='同一条规则有三处后果，机器清单只有这两行，所以合成一条。')

# ---------------------------------------------------------------- 执行份额：一颗之内，被接住
CA = '接住：main.py:31 记 absent 和原因，F_product 随后照常封存，种子照走。check_records42.py:447 只列 HELD；联合补充表这一颗和均值的 14 个附加格空着，check_extra42 列 HELD，不判拒'
DX = '不依赖：只有 D_A、T_off 等附加列用它'
add(m('fit29/executed29.py', 31, 35, 48, 54, 55, 71, 73, 75, 76, 77, 78, 89, 111, 116, 120, 192, 196), reached='after_open', kind='SELF',
    condition='类型、长度、有限、权重合计为 1（1e-12）、菜单大小非负',
    meaning='出手份额用到的标志、选择序号、菜单大小和各向量要类型正确、长度一致、数值有限。',
    source='程序自设；executed29.py:39-41 "Booleans only, checked before any conversion."（来自 CL1329，不在所列文件内）',
    stops='只这一项分析', main_state='没封存', main_depends=DX, way_on=CA, label_free='能：长度和类型由同一段程序给出，数值前面已要求有限', checked=PRE,
    note='停的那一刻 F_product 还没写，但拒绝被接住，不拦封存。第 31、35 行是公用函数，联合步 close() 也用。')
add(m('fit29/executed29.py', 74, 80, 85, 90, 195), reached='after_open', kind='LABEL',
    condition='a==act；sum(a)==count；ai or abs(xi)<=tol；空菜单不得出手；j 为整数且 j>=-1',
    meaning='S 的出手标志、选中的序号、出手数和增益要互相吻合：不出手时对 C 的增益为零，空菜单不出手。',
    source='程序自设；executed29.py:84 "An abstaining S keeps the calibrated output, so its gain against C is zero."',
    stops='只这一项分析', main_state='没封存', main_depends=DX, way_on=CA,
    label_free='能：main.py:68、72 先要求了同样的对应且不被接住；不出手时总量就是 baseline 的原样复制（cl245_core.py:63），差恰为零', checked=PRE,
    note='main.py 那两行若停，才是整颗停。')
add(m('fit29/executed29.py', 83, 103, 105, 106, 108), reached='after_open', kind='LABEL',
    condition='|x-y-d|<=tol；|on+off-total|<=tol；|n_a-(first-on)|<=tol；|t_off-(u+v)|<=tol 等；全不出手时 on==0 且 n_a==0',
    meaning='出手窗与不出手窗两部分加起来要等于全体，差不超过 1e-7 毫米。', source='程序自设；executed29.py:12 "D_A = sum w A D (signed) and T_off = sum w (1-A) |D| (non-negative)"',
    stops='只这一项分析', main_state='没封存', main_depends=DX, way_on=CA, label_free='能：全是同一批数的加减恒等式', checked=PRE + '；全不出手的情形随机数试过')
add(m('fit29/executed29.py', 112, 117, 121), reached='after_open', kind='LABEL',
    condition='用第二套的 W2、W4、W1 重加，差 <=tol；不出手的窗第二套 W1 也为零',
    meaning='同样的份额用第二套拟合重算要一致。', source='程序自设；executed29.py:64 "optional mapping with independently recomputed W1, W4, W2 vectors"',
    stops='只这一项分析', main_state='没封存', main_depends=DX, way_on=CA,
    label_free='能：compare_fold 已逐窗要求差不超过同一容差且出手逐位相同，加权和不会差得更多', checked=PRE)

# ---------------------------------------------------------------- 执行份额：联合步，被接住
add(m('fit29/executed29.py', 132, 133, 134, 137, 138, 140, 142, 143), reached='joint', kind='LABEL',
    condition='W1、W2 直接和等于原点值；T_off>=0，|D_off|<=T_off+2tol；T_off<=min(2(p-a)+D_off, 2q-D_off)+4tol',
    meaning='各颗的 D_A、T_off 要与主表点值和补充表的总量相容。', source='程序自设；executed29.py:127-129 "Bind the direct sums to the original unrounded points."',
    stops='补充表 / 验收', main_state='主表没写出', main_depends=DX,
    way_on='接住：executed29.attach():224，主表照写；补充表这一颗和均值的附加格空。但封存的记录没有说缺，check_extra42.py:155 判拒，联合步退出 1，没有 accept，再起同样',
    label_free='能：都是代数恒等式或不等式，只有舍入', checked=MADE, note='停的那一刻主表还没写，但被接住，主表随后写出。')
add(m('fit29/executed29.py', 153), reached='joint', kind='SELF', condition='种子次序正确 and set(per)<=set(passing)',
    meaning='附加列排版时种子名单要对。', source='程序自设；executed29.py:203-205 "A defect here empties the affected seed (and the mean) only."',
    stops='补充表 / 验收', main_state='主表没写出', main_depends=DX,
    way_on='接住：executed29.attach():229，整块附加列空，主表照写；check_extra42 判拒，没有 accept', label_free='能：名单由同一段程序给出', checked=MADE)

# ---------------------------------------------------------------- 写出
add(m('mtr_parent29.py', 25, 30, 32, 40, 44, 52), reached='joint', kind='SELF',
    condition='八列不重名；per 的键等于通过的种子；每行恰八列、每格三个数；两颗以上时有合并行',
    meaning='主表排版：八列、每颗一行、每格点值加上下界，两颗以上还要有合并行。', source='程序自设；mtr_parent29.py:6-8 "the eight registered columns of dual.COLUMNS, point and band"',
    stops='主表的写出', main_state='主表没写出', main_depends='依赖：就是主表本身',
    way_on='接住：mtr_sink40.py:108，状态 6，主表和补充表都没有，其余成员照写；check_extra42 判拒，退出 1。再起同样停，要改程序',
    label_free='能：都由 dual.summarize 现做；三颗、两颗、一颗通过都试过', checked=MADE, note='没有一颗通过时不走这里：按设计只归档，状态 3。')
add(m('mtr_sink40.py', 40, 64), reached='joint', kind='ENV', condition="need(pin == sha(data), 'stored bytes differ')",
    meaning='写到磁盘的摘要要等于要写的内容的摘要。', source='程序自设；mtr_sink40.py:52-53 "A table counts as received only after the authenticated origin has bound the bytes that were read back"',
    stops='主表的写出 / 补充表 / 验收', main_state='主表没写出', main_depends='依赖：主表也从这里写',
    way_on='接住：写主表时 mtr_sink40.py:108（状态 6），写补充表时 mtr_parent29.py:88（状态 5），其余成员各自接住。修好磁盘后联合步可再起，写到新文件夹 aNN',
    label_free='能：与标签无关', checked=MADE, note='store41.put 返回的就是同一份内容的摘要，这一行本身不会不等；真的磁盘故障从 store41 抛出。')
add(m('mtr_sink40.py', 71, 73), reached='joint', kind='SELF', condition="key not in self.offered；type(text) is str and text != ''",
    meaning='主表和补充表各只交一次，且不得为空。', source='程序自设；mtr_sink40.py:24 "Each name is created at most once."',
    stops='主表的写出 / 补充表', main_state='主表没写出', main_depends='依赖：主表也从这里交', way_on='接住方同上一条；再起同样停', label_free='能：与标签无关', checked=MADE)
add(m('mtr_sink40.py', 87, 97), reached='joint', kind='SELF', condition="isinstance(got, dict)；not set(got) - set(offered)",
    meaning='C 的状态表只能提到交过 C 的种子。', source='程序自设；mtr_sink40.py:11-13 "A missing or failed C never changes the status of F"（主线 12-19 裁定 4.3，不在所列文件内）',
    stops='验收', main_state='主表已写出', main_depends='不依赖：只写 C 的状态',
    way_on='接住：mtr_sink40.py:117，只少 C 状态文件；check_extra42.py:177 判拒，没有 accept', label_free='能：joint41 总是把三颗都报为交过', checked=MADE)
add(m('mtr_sink40.py', 147, 148), reached='joint', kind='ENV', condition="pin == sha(data)；bind_aggregate_member(exit) is True",
    meaning='最后的退出记录要写对并登记上。', source='程序自设；mtr_sink40.py:23-24 "The exit record is written last in every case"',
    stops='验收', main_state='主表已写出', main_depends='不依赖：主表已在盘上',
    way_on='没人接住：joint41.py:56 退出 10，没有 JOINT_step 收据，也不跑联合验收。主表留在 joint/aNN；联合步可再起，写到下一个文件夹', label_free='能：与标签无关', checked=MADE,
    note='此时盘上会有一份没有收据的主表。')
add(m('mtr_sink40.py', 150), reached='joint', kind='ENV', condition='if pending is not None: raise pending',
    meaning='写表途中若被中断信号打断，先把能写的写完，再把中断抛出。', source='程序自设；mtr_sink40.py:121-122 "also when no seed passed and after an interrupt"',
    stops='主表的写出 / 验收', main_state='主表没写出', main_depends='依赖：打断可能落在写主表时', way_on='joint41 不接这类中断，进程结束；联合步可再起', label_free='能：与标签无关', checked='没有触发过；读码可知只有非 Exception 的中断走到',
    note='打断若落在主表写完之后，主表已写出。')

# ---------------------------------------------------------------- 补充表：主表已写出
DS = '不依赖：只排补充表'
add(m('paper23.py', 14, 16, 43, 45, 52) + m('paper24.py', 21, 28), reached='joint', kind='LABEL',
    condition='close: |x-y|<=1e-9；h_S、h_N、p、q>=0，两项代价>=-1e-9；均值行空与否要与各颗一致；五个附加均值>=-1e-9',
    meaning='补充表各列之间的加减关系成立到 1e-9 毫米，该非负的不为负。', source='程序自设；paper23.py:18 "Never replace its point or interval."',
    stops='补充表 / 验收', main_state='主表已写出', main_depends=DS, way_on=SUPP,
    label_free='能：同一批数的恒等式；1e-9 是绝对容差，比前面的 1e-7 严，但增益量级 100 米时仍不停', checked=MADE,
    note='paper23.py:38、46-47、53 和 paper24.py:15、25、29-30 的 close 都经第 16 行。')
add(m('paper23.py', 22, 24, 28, 36, 37, 41) + m('paper24.py', 12, 16, 37) + m('paper29.py', 59, 70), reached='joint', kind='SELF',
    condition='行数、行名、列数、表头、种子次序；一行要么全空要么全有',
    meaning='补充表的行、列、表头和名字要对得上。', source='程序自设；paper24.py:17 "Retain primary in the absence of the four supplemental means."',
    stops='补充表 / 验收', main_state='主表已写出', main_depends=DS, way_on=SUPP, label_free='能：由同一段程序现排', checked=MADE,
    note='paper29.py:59、70 在 safe() 里先被接住一次，第二次 join 用同一张表，仍停，所以整张没有。paper23.py:41 从未走到。')
add(m('paper29.py', 31, 32, 33, 38, 40, 45, 47, 50, 63, 76), reached='joint', kind='LABEL',
    condition='0<=acted<=windows；|off|<=t_off+1e-6；acted==0 时 on==0 且 borrowed==0；t_off 不超上界；两部分相加成立；附加行都对得上名字',
    meaning='D_A、T_off 等附加列与原有各列要相容，差不超过 1e-6 毫米。', source='程序自设；paper29.py:36-37 "The seed-level checks ran with the reader\'s own tolerance."',
    stops='补充表 / 验收', main_state='主表已写出', main_depends=DX,
    way_on='接住：paper29.safe():86，附加列全部留空、原 18 列照写，主表不动；check_extra42.py:155 判拒，联合步退出 1，没有 accept，再起同样',
    label_free='能：代数关系；S 从不出手时 W1 恰为零，第 40 行成立', checked=MADE + '；S 从不出手的情形也试过', note='一颗不合，各颗和均值的附加列一起空。')

# ---------------------------------------------------------------- 开标签后走不到的函数
N0 = dict(reached='not_after_open', stops='只这一项分析', main_state='没封存', main_depends='不依赖：不在 MTR 首读的路上', way_on='无', label_free='能：不会执行', checked='造数各次都没有走到')
add(m('fit29/joint.py', 66, 68, 69, 71, 72, 78), kind='SELF', condition='planted_and_broken() 里的六处 need', meaning='只给另行批准的合成数据检查用。',
    source='程序自设；joint.py:65 "The signed experiment supplies the relation and exact row permutation."', note='首读各步没有一处调用 planted_and_broken。', **N0)
add(m('fit29/gain20.py', 63, 64, 86, 94, 99, 100, 102, 103, 106, 110, 113, 117, 118, 122, 123, 124, 135, 136, 137, 139, 143, 144, 146, 147) + m('fit29/tables21.py', 55, 61),
    kind='SELF', condition='collect、plan_weights、heldout、wf、t1，以及 tables21.mtr_f、plan 里的 require', meaning='给 AutoBot、Wayformer、NDPNet、DenseTNT 和 nuPlan 用的入口。',
    source='程序自设；gain20.py:93 "AutoBot only."', note='MTR 首读只用 gain20.single、report 和 tables21.layout。', **N0)
add(m('paper23.py', 69, 74, 76, 78, 79, 83) + m('paper_routes23.py', 13, 14, 24, 29, 41, 42, 44, 45, 51), kind='SELF',
    condition='T1Receiver 的各处 require；paper_routes23 的 wf、plan、ndp_finish、t1_table', meaning='给 NDPNet、DenseTNT、Wayformer 和 nuPlan 的表用。',
    source='程序自设；paper23.py:65 "Sixth argument from Dense link18.read or NDPNet PaperSummary.side21."', note='MTR 首读只用 paper_routes23.mtr_f，那里没有自己的规则。', **N0)

rows = [r for r in csv.DictReader(TSV.open(encoding='utf-8', newline=''), delimiter='\t') if r['file'] in FILES]
want = ['%s:%s' % (r['file'], r['line']) for r in rows]
have = Counter(x for e in E for x in e['members'])
print('entries', len(E), 'rows', len(rows), 'distinct file:line', len(set(want)))
print('missing', sorted(set(want) - set(have)))
print('not in the list', sorted(set(have) - set(want)))
print('twice', [k for k, v in have.items() if v > 1])
print('covered rows', sum(x in have for x in want))
KEYS = {'id', 'members', 'reached', 'kind', 'condition', 'meaning', 'source', 'stops', 'main_state', 'main_depends', 'way_on', 'label_free', 'checked', 'ties', 'note'}
print('wrong keys', [e['id'] for e in E if set(e) != KEYS])
print('wrong words', [e['id'] for e in E if e['reached'] not in ('after_open', 'joint', 'acceptance', 'not_after_open') or e['kind'] not in ('LABEL', 'LEDGER', 'BOTH', 'ENV', 'SELF')
                      or e['main_state'] not in ('已封存', '没封存', '主表已写出', '主表没写出')
                      or not set(e['stops'].split(' / ')) <= {'只这一项分析', '这一颗的主结果', '这一颗的交接', '合并', '主表的写出', '补充表', '验收'}])
OUT.write_text(json.dumps(E, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(OUT, OUT.stat().st_size)
for e in E:
    print(e['id'], e['reached'], e['kind'], e['stops'], e['main_state'], e['members'][0], len(e['members']))
