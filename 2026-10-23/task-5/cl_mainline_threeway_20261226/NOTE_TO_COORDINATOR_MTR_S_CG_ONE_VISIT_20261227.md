# 给统筹：MTR 全部窗 S 减 CG 直接进补算，与汇总核对并成一趟

Tier 1 - 多走一趟只会得到程序里已写定的答案，主对照的数因此晚到；恢复途径：并趟即可 [N01]。
Action: none
写于 2026-12-27 13:54，主线总表（二）（Claude 对话）。收件：Codex 统筹，经它交 MTR 原保管岗 [N01]。**负责人转发本件，就是同意** [N01]。本件不含任何读数 [N01]。接首份清点 [C01] 与同口径表第二版 [C02]。

## 一　汇总里不会有 S 减 CG，不用再去现场确认

“先核已有汇总”是我在第二版里写的第一步 [C02]。它在本机读程序就能答完，我当时没有读到底，是我的疏漏 [N02]。

- **逐颗统计表**：由汇总函数从逐窗基础行算出 [C03]，而 S、CG 这些臂是在它后面才拟合的 [C04]。这张表里不可能有它们的差 [N02]。
- **附带项里的配对表**：做的是证书与正式账本之差，端点限于 W4、W2、W1、W3 [C05]。
- **已拟好的那份只读请求**：字段多一个少一个都会停 [C06]；关于 S 减 CG 的那一项，返回值是写死的“登记字段里没有” [C07]。所以那趟不论看到什么，对这一行的回答都一样 [N02]。
- 上面读的程序，摘要与首读放行时逐件核过的一致 [C08][C09][C10]。

## 二　建议：并成一趟

原岗已经在写第一行的程序，我读了草稿：读取、逐窗核账、先对回 W2 再算 S 减 CG，次序都对 [C11][C12][N02]。所以不必等那份汇总请求先走完 [N02]：

1. **核批次、退出与末版身份**，照原计划 [N02]。
2. **从三颗封存记录算第一行**：S 减 CG 的点值与配对 95% 带。**一过核对就先交** [N02]。
3. **同一趟接着做余表**：十条修正、出手数，S 减 S_donor 若同批能出 [N02]。
4. **联合统计汇总同一趟打开一次，用途改成取原生菜单的事后上界 H** [N02]。不挡第 2 步 [N02]。

- **作用**：第三项审计的主表补上 MTR 对主对照的那一行 [N02]。
- **会改什么**：决定第二个模型上 S 是否也胜过主对照 [N02]。
- **花费**：比原计划少一趟现场；不读标签、不占卡、不等速度 [N02]。
- **不做会丢什么**：多等一趟，得到的是已经知道的答案 [N02]。

## 三　W2 对得回，不等于 S 减 CG 那一行算对了

第二版性质表第一行写“S 减 N6 逐位对回，说明列、窗序、抽号都没有拿错” [C02]。**这句说过头了，是我的错** [N02]。它有两处管不到，各补一条，都是几行程序 [N02]：

| 管不到的地方 | 补什么 | 该失败的例子 |
|---|---|---|
| S 减 N6 里没有 CG，CG 那一列拿错它看不出 [N02] | CG 没出手的窗总量逐位等于校准列（草稿已有 [C13]）；再把“出手而总量没变”的窗数报出来，与首读验收记下的相符 [N02] | 现有反例换的是 S 与 N6 [C14]；加一个把 C 与 CG 对调的 [N02] |
| 对回 W2 用的是首读的求带函数 [C15]，第一行走的是另一个函数 [C16]，后一条路没有被对过 [N02] | 用算第一行的同一条路把 S 减 N6 也算一遍，与 W2 之差在登记容差内。草稿里这个数已经算出，只差比一下 [N02] | 把全部窗误成可换窗；只用前两千次抽号；分位取错 [N02] |

自造数试过 [N03]：五种拿错 CG 的情形，S 减 N6 都照样逐位对回，补的第一条都拦得下 [N03]。第一行那条路上的三种错，补的第二条也都拦得下；正确时两条路最大差 4.4e-16 毫米 [N03]，所以这里比容差，不要求逐位 [N02]。

## 四　原生菜单上界：程序里推得出

清点写“原生菜单上界现推不出” [C01]。程序给出的定义是清楚的 [N02]：

- 单位毫米，未校准的原生输出 [C18]；在换入一项里取最大，小于零记零 [C19]。
- 没有可换对象的窗记零 [C20]，分母是全部窗 [N02]。
- 每颗的均值在统计汇总的 H 一栏 [C21]；逐颗的带用前两千次抽号 [C03]，没有联合带 [N02]。三颗窗数相同，联合点值就是三颗均值的平均 [N02]。

所以收益占上界的比例可以给点值，联合带写“没有” [N02]。

## 五　速度单

停报的原因是造例程序自造的路径多了一个斜线 [C22][C23]，守卫按单斜线核 [C24]，拦得对 [N02]。候选程序、反例和预期都不动，另存一份改掉这个斜线的造例程序，全部用例重跑一次就行，请统筹直接放行 [N02]。它排在上面那一趟之后 [N02]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\INVENTORY_SCOPE_FIRST.md | 07e428256232530d2aacbf5aee0c3bf8de930e59959f0faa671df0a8bd10e251
C02 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227_r2.md | cda05daec3f06fc9a05c12d8736c72285211e865aba463a227414f7f5cf5e9cf
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\native.py | 131 | contains "stats=lib.items.cl197_bootstrap([a.base for a in rows],shared[:2000])"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\native.py | 144 | contains "result=lib.c298.score_ext("
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 602 | contains "for k in ('W4','W2','W1','W3'):"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\inventory27.py | 87 | contains "need(set(table)==REGISTERED,'field-set')"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\inventory27.py | 107 | contains "direct_S_CG='not_identified_in_registered_fields'"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\pc_release_1226_c\records\once.txt | 93 | contains "93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\pc_release_1226_c\records\once.txt | 134 | contains "8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\pc_release_1226_c\records\once.txt | 88 | contains "45c0a5914deb4b07ae51ce650e2bfc9fb3de3d5cac198e694effeda62d3fe1e3"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\first27.py | 86 | contains "np.array_equal(w['W2'],t[S]-t[N])"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\first27.py | 96 | contains "check(got==want,'W2-bits')"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\first27.py | 81 | contains "np.array_equal(t[k][~on],t['baseline'][~on])"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\check_first27.py | 105 | contains "labels={f.S:f.N,f.N:f.S}"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\first27.py | 94 | contains "J.band(x,M)"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\first27.py | 108 | contains "bs=D.draw_means(M,np.column_stack(xs))"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\native.py | 62 | contains "j=1000*np.linalg.norm(a.q-z,axis=-1).mean(axis=-1)"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\items18_k31.py | 40 | contains "_pos_max(D[swap])"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\items18_k31.py | 27 | contains "if len(values) else 0.0"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\items18_k31.py | 83 | contains "H=cl152['H_top1']"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\records\lab27.py | 73 | contains "bucket=root+'/records_%d/'%seed"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\records\lab27.py | 74 | contains "bucket+'/stage_01'"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\admin27.py | 39 | contains "bucket=base+'/records_%d/'%seed"
N01 | nocode | 本件的定级、收件、放行方式与范围
N02 | nocode | 我的判断、建议、性质与推导
N03 | nocode | 自造数复算，运行 run_2h3e9xab56ayqgnnz0ndpx2pcz、run_54y16sjwevts8sd8srqwvdtqr1 与 run_0wjyb6vhxqvqftz0emjw881taf，未用任何研究记录
```
