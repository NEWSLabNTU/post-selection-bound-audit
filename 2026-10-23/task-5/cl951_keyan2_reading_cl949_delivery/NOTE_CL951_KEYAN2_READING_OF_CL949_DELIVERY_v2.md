# 阅读记录 CL951：统筹对 CL949 交付的逐项核对（给把关方「模态翻转做强」）

级别 1 - 脚本与演练可重做；本件若有错，代价是把关方按错的发现让执行方多改一轮。本件不放行 7b、任何标签读取或冻结。
Action: none
写于 2026-12-05 02:24，统筹会话「科研（2）」。本件是统筹的阅读记录，不是把关结论：CL949 交付的把关归审查会话「模态翻转做强」，是否采纳下列各条、怎样发回执行方，由把关方定。所读交付为执行方报告 [C01]、验收计划 [C02]、接口说明 [C03] 与四个生产文件 [C04][C05][C06][C07]。[N01]

## 1 结论

- 须改一处：第 7 项核对在登记写明的故障下仍报通过（第 2 节）。按 CL949 的 P3，这正是该性质写明的应失败情形 [C08]。[N01]
- 两个被检出情形没有经过生产代码（第 3 节）。两条性质本身，我读生产代码后判断成立，所以不要求重做，把关方可只记为已知弱点。[N01]
- 一条建议，属于派发没有列出的性质（第 4 节）：α 与三级结构不一致时没有任何一步会报错。是否加，由把关方定。[N01]
- 其余各项逐条对过，成立（第 6 节的表）。R1 的期望值我对过执行方原报告的两行 [C09][C10]。[N01]

## 2 第 7 项核对：故障放进生产路径时报通过

登记的写法：V″ 等于 G″ 对 x 的贡献减 σ″ 乘 C_x，应失败的情形是把 σ′ 用到了 V″ 上 [C11]。[N01]

交付的实现：`check_closure` 的期望值所用的份额，取自被核对的那一项自己携带的 `sigma` [C12][C13]。同一个份额既用来算逐窗量，又用来算期望值，所以份额用错时两边一起错，核对报通过。[N01]

演练里的被检出情形没有碰到这一点：它在生产路径之外手算了一个错的 V″，经 `v_override` 传给核对函数 [C14][C15]；生产路径里的 V″ 始终是对的。[N01]

我用执行方的替身数据做了一次探针 [C16]，把故障放进生产路径（成员取 G″，份额取 σ′）：[N01]

- 替身上 σ′ 与 σ″ 不同 [C17]；正确时 V″ 为 1.712528770139 mm，核对通过 [C18]。[N01]
- 故障时 V″ 变为 2.708450423518 mm，核对的期望值也是 2.708450423518 mm，核对报通过 [C19]。[N01]

V′ 那一式不受此影响：它的期望值用的是全集上 x′ 的点值，x′ 在出手集合之外不为零时两边不等，核对会失败。有问题的是 V″ 与 V 两式，它们的期望值与观察值出自同一批数。[N01]

要守的性质（实现由执行方定）：第 7 项期望值所用的份额与组成员，取自接入标签之后读回的封存件，不取自被核对的量自己携带的字段；被检出情形把故障放在生产路径里（G″ 的成员配 σ′），再过核对，核对须失败。[N02]

改动会换 `postlabel.py` 的摘要 [C06]。R1 的对账数不经过 `check_closure`；R2 需按新摘要重跑。[N01]

## 3 两个没有经过生产代码的被检出情形

1. P2 的“等于分点的窗口归入较高组”：演练里是对一个写死的五元素数组数个数 [C20]，没有调用生产代码。性质本身成立：生产代码用严格大于取组 [C21]，探针里分点恰落在数据值上时该窗不入组 [C22]。另外，dev 上出手窗的位移在分点处若没有并列值，R1 本来就检不出这个故障。[N01]
2. P4 的边界反例：事后脚本检查的是一个手写的字典 [C23]，没有调用生产代码。性质本身成立：我读 `seal_prelabel` 全文，正常返回是一个布尔值，函数内没有打印；演练记录里两条流都是 0 字节 [C24]。[N01]

## 4 建议：α 与三级结构的一致性（派发未列的性质）

份额 σ、π 用调用方传入的 α 算，贡献与带用模块按录制、车日自己聚合的日序列算。两者来源不同，模块里没有一步核对它们一致。探针里把 α 换成窗口等权、日序列保持三级：σ′ 从 0.361210762332 变为 0.357118701387，标签之前三项与第 7 项全部报通过 [C17][C25]。第 4 项锚点核对的是日序列，管不到 α。[N01]

防的损失：接入 7b 时 α 接错，σ 与三个超比例量静默算错。若采纳，性质是：封存之前核对 α 等于由封存的录制、车日映射复算出的三级权重，不等则合并位记失败。这一条是统筹的建议，不是登记内容。[N02]

## 5 接入 7b 时要带上的事项（不是本交付的缺陷）

- 门槛、四种位置的读法与显示处置不在这五个模块里，接口说明把它们留给 7b 入口 [C03]。[N01]
- 聚类带是按 v1.0 第 4.3 节新写的实现。我对过它与冻结文本的回退规则一致 [C26]，但 dev 上没有可对照的聚类带数值 [C27]。第 4 项要求它与入口算出的 S − C-med、S − N6 聚类带相差不超过 1e-9 mm；两份实现若有细节差别，要到接入标签之后才暴露。接入时应先在无标签或合成数据上把两份实现对一次。[N01]
- 封存清单 `sha256.json` 自身的摘要没有被模块对外登记，需由入口记入 7b 的账本。[N01]
- 位移的计算函数 `_geometry` 只在替身数据上跑过：R1 的位移取自已存的逐窗文件 [C28]。[N01]

## 6 核对表

| 项 | 出处 | 结果 |
| --- | --- | --- |
| D′、D″、分点、成员、σ、π | 四个生产文件对冻结补充第 2 节 | 一致；并列取首个最大与最小编号由 `argmax`、`argmin` 落实 |
| 空 A、空组、零总质量 | 对冻结补充第 4 节边界情形 | 一致 |
| 封存项清单 | 对冻结补充第 2 节“标签之前封存” | 齐 |
| 第 1、2、3 项及合并位 | 对第 6 节及 CL950 | 成立；被检出情形经过生产函数 |
| 第 4、5 项 | 对第 6 节 | 成立；被检出情形经过生产函数 |
| 第 6 项 | 对第 6 节及 CL950 | 成立；端点等于零算在带内 |
| 第 7 项 | 对第 6 节 | 不成立，见第 2 节 |
| 批调用与随机流 | 对 v1.0 第 4.2 节 | 一致 |
| 聚类带回退 | 对 v1.0 第 4.3 节 [C26] | 一致 |
| R1 各数 | 对执行方原报告 [C09][C10] | 一致 |
| 平均行两种口径并列 | 对 CL950 | 已并列 |

## 7 读了什么、没读什么

全文读了：执行方报告、验收计划及其工程修订、接口说明、四个生产文件、R1 与 R2 的脚本、R1 与 R2 的结果记录、边界反例脚本及其记录、241 上单独启动 R1 的脚本；冻结补充文本第 0 至 9 节；v1.0 第 4.2、4.3 节。[N01]

没读：冻结的统计代码 `stat_inference.py` 与策略管线的两个源文件（R1 的带端与索引摘要逐位重现 CL900，日级带的正确性靠这一点）；部署与读回脚本、成稿脚本、访问日志追加脚本；SSH 记录第 5657 至 5662 号的原始输出（我读它时被自动审批拒绝，没有绕过，执行方声明块对其中四条的绑定已过提交检查）；开发集访问日志按规定不打开，第 66 条是执行方读数。[N01]

SUPERSEDED-OK ACCEPTANCE_PLAN.md 同目录较新的 ACCEPTANCE_PLAN_R2_REPAIR.md 是它的工程修订，只改演练脚本里的一个字段名，不取代原计划；两份都读了

```claims
C01 | sha | T5\cl949_heldout_v1_1_scripts\exec\REPORT_CL949.md | 6c9c69428dbddd45e300bc8b1f911525972030cea7de6b21f13de24668cd8a1f
C02 | sha | T5\cl949_heldout_v1_1_scripts\exec\ACCEPTANCE_PLAN.md | 1427bf73ae18b2e676ed8e8331b12294fba6282df7d16bd61f95bbe84bc36674
C03 | sha | T5\cl949_heldout_v1_1_scripts\exec\INTERFACE.md | f1ca387f003066a0a5796717c6ad63edd398b309d8a5b649a17df3a0c30ac68a
C04 | sha | T5\cl949_heldout_v1_1_scripts\exec\displacement.py | 7dfaef9a6d42be31e958b0841d7e1cfe6d65cf1a658a63c186ead768827825e6
C05 | sha | T5\cl949_heldout_v1_1_scripts\exec\prelabel.py | 2e6e55c29c282ad94aaed242000a0adba51106df90a8cc492b478495e7a1551f
C06 | sha | T5\cl949_heldout_v1_1_scripts\exec\postlabel.py | 9e8d8509fe1a2ce113c4a19d32494961c78ff00ee3af970def61c94c6152e6ba
C07 | sha | T5\cl949_heldout_v1_1_scripts\exec\bands.py | 9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e
C08 | line | T5\cl949_heldout_v1_1_scripts\DISPATCH_CL949_HELDOUT_V1_1_SCRIPTS.md | 42 | contains "某一项在它写明的故障下仍报通过"
C09 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 29 | contains "0.94577998"
C10 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 26 | contains "-0.01878722"
C11 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 100 | contains "应失败的情形：把 σ′ 用到了 V″ 上"
C12 | line | T5\cl949_heldout_v1_1_scripts\exec\postlabel.py | 72 | contains "sigma = term['sigma']"
C13 | line | T5\cl949_heldout_v1_1_scripts\exec\postlabel.py | 74 | contains "expected = term['group_U'] - sigma * acted"
C14 | line | T5\cl949_heldout_v1_1_scripts\exec\run_r2_r2.py | 184 | contains "run['terms']['V_prime']['sigma'] * run['C_x']"
C15 | line | T5\cl949_heldout_v1_1_scripts\exec\run_r2_r2.py | 185 | contains "check_closure(run, {'V_double': wrong_sigma})"
C16 | sha | T5\cl951_keyan2_reading_cl949_delivery\probe_cl951.py | 28aa0fa37eeaaf435458e063c43329b14c79462b15fb87e1aae0106d1173cc25
C17 | output | T5\cl951_keyan2_reading_cl949_delivery\PROBE_CL951_OUTPUT.txt | regex ^A sigma_first=0\.361210762332 sigma_second=0\.430801561093$ | exactly 1
C18 | output | T5\cl951_keyan2_reading_cl949_delivery\PROBE_CL951_OUTPUT.txt | regex ^B correct V_double=1\.712528770139 closure_passed=True$ | exactly 1
C19 | output | T5\cl951_keyan2_reading_cl949_delivery\PROBE_CL951_OUTPUT.txt | regex ^C fault_in_pipeline V_double=2\.708450423518 closure_expected=2\.708450423518 closure_passed=True$ | exactly 1
C20 | line | T5\cl949_heldout_v1_1_scripts\exec\run_r2_r2.py | 210 | contains "np.array([0., 1., 1., 1., 2.]) >= 1."
C21 | line | T5\cl949_heldout_v1_1_scripts\exec\displacement.py | 73 | contains "member = acted & (distance > cut)"
C22 | output | T5\cl951_keyan2_reading_cl949_delivery\PROBE_CL951_OUTPUT.txt | regex ^D tie cut=4\.0 members=000001$ | exactly 1
C23 | line | T5\cl949_heldout_v1_1_scripts\exec\check_boundary_receipt.py | 13 | contains "'member_count': 1"
C24 | sha | T5\cl949_heldout_v1_1_scripts\exec\records\R2_local.jsonl | 12fa5c7180245edcd30df81906773931208d367e9ca86e0d37bbf2484612afb1
C25 | output | T5\cl951_keyan2_reading_cl949_delivery\PROBE_CL951_OUTPUT.txt | regex ^E equal_alpha sigma_first=0\.357118701387 prelabel_all=True closure_all=True$ | exactly 1
C26 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 113 | contains "新增双带对比依 10:47 规则在最大值 ≤ 0 时聚类带不可用"
C27 | line | T5\cl949_heldout_v1_1_scripts\DISPATCH_CL949_HELDOUT_V1_1_SCRIPTS.md | 27 | contains "开发集上没有可对照的聚类带数值"
C28 | line | T5\cl949_heldout_v1_1_scripts\exec\run_r1.py | 86 | contains "float(row['d_0_mm'])"
N01 | nocode | 统筹的阅读记录：对交付的核对结果、探针读数与未读清单
N02 | nocode | 要守的性质与一条建议，实现由执行方定，采纳与否由把关方定
```
