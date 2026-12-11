# 把关记录 CL952：CL949 交付（留出登记 v1.1 位移份额补充文本所要求的脚本与演练）

级别 1 - 脚本与演练可重做；本件若有错，代价是执行方多改一轮。本件不放行 7b、任何标签读取、封存或冻结。
Action: none
写于 2026-12-05 09:58（UTC+08:00），审查会话「模态翻转做强」。所把关的交付是执行方报告 [C01]、验收计划 [C02]、接口说明 [C03] 与四个生产文件 [C04][C05][C06][C07]。统筹的阅读记录 [C08] 我逐条重核过；下面各条是我自己对原文件的核对结果，不是转述。技能与工具按现行发布 [C39]。[N01]

## 0 这件事为哪句话服务

留出登记 v1.1 的次要描述量：选择的净收益贡献在大位移窗口里，是否高于按位移份额分配的参照 [C09]。本交付是 7b 之前的脚本就绪，属工程准备，不产生新的科学结果。[N01]

## 1 结论

不收。发回执行方改三处（第 2、3、4 节），其余各项成立，R1 的对账数保留。给执行方的补充另发，本件是它的依据。[N01]

## 2 第 7 项核对检不出登记写明的故障（须改）

登记写明第 7 项应失败的情形是把 σ′ 用到了 V″ 上 [C10]。交付的核对函数里，期望值所用的份额取自被核对的那一项自己带的字段 [C11][C12]。观察值与期望值由同一个份额、同一组成员算出，两者之差在代数上恒为零。[N02]

我另写了探针 [C14]，在执行方的替身数据上把故障放进被核对的量的产生处，再过核对函数，不传替代值：[N02]

- 登记的故障（G″ 的成员配 σ′）：V″ 由 1.712528770139 mm 变为 2.708450423518 mm，核对报通过 [C15]。
- 给 V″ 配一个任意的份额 0.9：核对报通过 [C16]。
- 反过来把 σ″ 用到 V′ 上：核对报通过 [C17]。
- 给 V″ 配 G′ 的成员：核对报通过 [C18]。

所以三式对份额和成员都不敏感。统筹记录说 V′ 一式不受影响，这句要收窄：V′ 一式能检出的是出手集合之外 x′ 不为零，份额或成员接错它同样检不出 [C17]。[N02]

演练没有发现，是因为它的被检出情形在生产路径之外另算了一个错的 V″，作为替代值传给核对函数 [C13]。[N02]

要守的性质（实现由执行方定）：第 7 项期望值所用的组成员与份额，取自接入之后读回的封存件，不取自被核对的量自己带的字段；被检出情形把故障放在被核对的量的产生处，不向核对函数传替代值。我在探针里按这个性质算了一遍参照值：正确时相等，登记的故障下相差约 0.996 mm，核对失败 [C19]。[N02]

## 3 份额所用的权重与三级结构没有对过（采纳统筹的建议，须改）

登记规定份额用三级窗口权重 α [C26]，α 由录制内窗口等权、车日内录制等权、车日等权定出 [C25]。交付里份额用调用方传入的 α 算 [C24]，贡献用模块按录制、车日自己聚合的日序列算 [C23]；两者之间没有一步核对。接入之后的读回也只核对 α 与封存的 α 相同 [C40]，传错的 α 前后一致，照样通过。[N02]

探针：替身的 α 与由映射复算的三级权重逐窗相同 [C21]；把 α 换成窗口等权后，σ′ 由 0.361210762332 变为 0.357118701387，V′ 由 −2.514162929746 mm 变为 −2.376169541202 mm，各项核对全部通过 [C20]。[N02]

我的决定：加这一条性质。理由有三。其一，这是一次性的风险：留出集上份额在接入标签之前封存，α 接错要到事后才可能发现，那时改正就是标签之后重算封存量，要披露。其二，现有核对管不到：第 4 项锚点比的是日序列，R1 在开发集上靠 CL900 的存值间接对上了份额，留出集没有存值可对。其三，代价小，与第 2 节的改动同一轮重跑。[N02]

不选的做法：留给 7b 的入口去核。入口还没有写，也还没有负责会话；两套权重都在这个模块里汇合，核对放在这里才不会漏。[N02]

要守的性质（实现由执行方定，这是把关方加的验收性质，不是登记内容）：份额、每毫米比值所用的权重，与贡献所用的三级结构是同一套；不一致时按输入完整性失败处理，合并位记失败，明细只进封存件。[N02]

## 4 分点并列的被检出情形没有经过生产代码（重跑时一并改）

演练里“等于分点的窗口归入较高组”是对一个写死的数组数个数 [C28]，生产代码怎样写它都报检出。性质本身成立：生产代码用严格大于取组 [C27]，统筹的探针在分点落在数据值上时该窗不入组 [C29]。[N02]

这一条我要求重跑时改为经过生产函数，理由是它在留出集上是真会遇到的情形：出手窗数除以 5 余 1 时，线性 80% 分点正落在一个数据值上，该窗归哪一组取决于这一个比较号。改动是演练脚本里的一处，不动生产文件。[N02]

P4 的边界反例检查的是一个手写的对象。这类性质的被检出情形只能靠改动对外的对象来造，生产函数的正常返回是一个布尔值，演练记录里两条流都是 0 字节 [C01]；不要求重做。[N02]

## 5 核对表

| 项 | 出处 | 结果 |
| --- | --- | --- |
| D′、D″、分点、严格大于、成员、σ、π | 生产文件对冻结补充第 2 节 | 一致 |
| 并列时取首个最大概率模态、最近原生模态取最小编号 | 生产文件对冻结补充第 5 节 | 一致 |
| 空 A、空组、零总质量 | 对冻结补充第 4 节 | 一致 |
| 封存项清单与绑定项 | 对冻结补充第 2 节“标签之前封存”两段 | 齐 |
| 第 1、2、3 项与合并位 | 对冻结补充第 6 节、CL950 v2 [C36] | 成立，被检出情形经过生产函数 |
| 假组的种子与排序 | 对冻结补充第 6 节增补 | 一致 |
| 第 4、5 项 | 对冻结补充第 6 节 | 成立，被检出情形经过生产函数 |
| 第 6 项 | 对冻结补充第 6 节、CL950 v2 | 成立，零分母分支走到 |
| 第 7 项 | 对冻结补充第 6 节 | 不成立，见第 2 节 |
| 日级带的调用、批调用与随机流 | 对 v1.0 第 4.2 节 | 一致 |
| 聚类带的分量、自由度、回退 | 对 v1.0 第 4.3 节 | 一致 |
| R1 逐系统与平均行 | R1 结果 [C34] 对执行方 CL900 原报告 [C30][C31][C32][C33] | 一致 |
| 平均行两种口径并列 | 对 CL950 v2 | 已并列 |
| 验收计划先于首次运行 | 计划文件时间 [C41] 对首次部署的开始时间 [C35] | 早约 52 秒；部署回执里六个脚本的摘要与计划相同 |
| 执行方第 0 步停报 | 停止记录对 CL949 与冻结补充 | 停得对，两处都是派发的错 |

R1 的平均行我对的是原报告的印出值：超比例量 0.94577998 mm、日级带 0.11092149 至 1.78063847 mm，第三个系统 −0.01878722 mm [C30][C31][C32][C33]。[N02]

## 6 接入 7b 时要带上的事项（不是本交付的缺陷）

统筹列的四条我核过，照录：门槛与四种位置的读法不在这些模块里；聚类带是新写的实现，开发集上没有可对照的数值，接入时先在无标签或合成数据上与入口的实现对一次；封存清单自身的摘要由入口记账；位移的计算函数只在替身数据上跑过。[N01]

我加一条：模块在输入出错时也把合并位记为失败 [C38]。登记披露的是失败位说明至少一个系统的 S 有出手 [C37]；输入出错的失败不带这层意思，泄露的信息只少不多，与登记不相抵，但 7b 的入口应当把两种失败在封存件里分开记。[N02]

这五条都落在 nuPlan 留出线上，这条线还没有负责会话；记入台账，交接时带上。[N01]

## 7 读了什么、没读什么

全文读了：统筹的阅读记录、探针及其输出；派发 CL949 与补充 CL950 v2；冻结补充文本全文；执行方报告、停止记录、验收计划及其工程修订、接口说明；四个生产文件；R2 的修正版脚本，以及它与首版的差别（一行）；R1 的脚本、结果文件与 241 上单独启动 R1 的脚本；边界反例脚本；R2 的本机记录；SSH 记录 5657 至 5662 号的元数据与标准输出；v1.0 冻结件第 1.1 至 1.3 节与第 4.1 至 4.5 节。[N01]

本轮只读了一段：冻结的统计代码里生成索引束的函数。[N01]

没读：统计代码的其余部分与策略管线的两个源文件（日级带的正确性靠 R1 逐位重现 CL900 的带端与索引摘要）；部署、读回、取回、成稿与访问日志追加脚本；CL900 的结果文件本身（我对的是原报告的印出值）；留出登记 v1.1 的版本页。以上都在本机，本件没有句子依赖它们。[N01]

按规定不打开：开发集访问日志。报告所称新增的第 66 条是执行方读数，未核。[N01]

SUPERSEDED-OK ACCEPTANCE_PLAN.md 同目录较新的 ACCEPTANCE_PLAN_R2_REPAIR.md 是它的工程修订，只改演练脚本里的一个字段名，不取代原计划；两份都读了

```claims
C01 | sha | T5\cl949_heldout_v1_1_scripts\exec\REPORT_CL949.md | 6c9c69428dbddd45e300bc8b1f911525972030cea7de6b21f13de24668cd8a1f
C02 | sha | T5\cl949_heldout_v1_1_scripts\exec\ACCEPTANCE_PLAN.md | 1427bf73ae18b2e676ed8e8331b12294fba6282df7d16bd61f95bbe84bc36674
C03 | sha | T5\cl949_heldout_v1_1_scripts\exec\INTERFACE.md | f1ca387f003066a0a5796717c6ad63edd398b309d8a5b649a17df3a0c30ac68a
C04 | sha | T5\cl949_heldout_v1_1_scripts\exec\displacement.py | 7dfaef9a6d42be31e958b0841d7e1cfe6d65cf1a658a63c186ead768827825e6
C05 | sha | T5\cl949_heldout_v1_1_scripts\exec\prelabel.py | 2e6e55c29c282ad94aaed242000a0adba51106df90a8cc492b478495e7a1551f
C06 | sha | T5\cl949_heldout_v1_1_scripts\exec\postlabel.py | 9e8d8509fe1a2ce113c4a19d32494961c78ff00ee3af970def61c94c6152e6ba
C07 | sha | T5\cl949_heldout_v1_1_scripts\exec\bands.py | 9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e
C08 | sha | T5\cl951_keyan2_reading_cl949_delivery\NOTE_CL951_KEYAN2_READING_OF_CL949_DELIVERY_v2.md | bc264bda18983bfde794fdfcda55f8a56dae0aacde5e55f7c900bae876d7acfd
C09 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
C10 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 100 | contains "应失败的情形：把 σ′ 用到了 V″ 上"
C11 | line | T5\cl949_heldout_v1_1_scripts\exec\postlabel.py | 72 | contains "sigma = term['sigma']"
C12 | line | T5\cl949_heldout_v1_1_scripts\exec\postlabel.py | 74 | contains "expected = term['group_U'] - sigma * acted"
C13 | line | T5\cl949_heldout_v1_1_scripts\exec\run_r2_r2.py | 185 | contains "check_closure(run, {'V_double': wrong_sigma})"
C14 | sha | T5\cl952_gate_cl949_delivery\probe_cl952.py | 0fa30fe775adffc3dedc6f89ddaf873a956617c053e0e6cbf44f2c8cc569a83f
C15 | output | T5\cl952_gate_cl949_delivery\PROBE_CL952_OUTPUT.txt | regex ^F1 V_double sigma_first: V=2\.708450423518 expected=2\.708450423518 passed=True$ | exactly 1
C16 | output | T5\cl952_gate_cl949_delivery\PROBE_CL952_OUTPUT.txt | regex ^F2 V_double sigma=0\.9: V=-5\.002222222222 expected=-5\.002222222222 passed=True$ | exactly 1
C17 | output | T5\cl952_gate_cl949_delivery\PROBE_CL952_OUTPUT.txt | regex ^F3 V_prime sigma_second: V=-4\.860919310184 expected=-4\.860919310184 passed=True$ | exactly 1
C18 | output | T5\cl952_gate_cl949_delivery\PROBE_CL952_OUTPUT.txt | regex ^F5 V_double members_first: V=-0\.604137896528 expected=-0\.604137896528 passed=True$ | exactly 1
C19 | output | T5\cl952_gate_cl949_delivery\PROBE_CL952_OUTPUT.txt | regex ^R F1 V_double=2\.708450423518 sealed_reference=1\.712528770139 passed=False$ | exactly 1
C20 | output | T5\cl952_gate_cl949_delivery\PROBE_CL952_OUTPUT.txt | regex ^W equal alpha: sigma_first 0\.361210762332 -> 0\.357118701387 ; V_prime -2\.514162929746 -> -2\.376169541202 ; closure_all=True ; implied_vs_given max_abs_diff=8\.333e-03$ | exactly 1
C21 | output | T5\cl952_gate_cl949_delivery\PROBE_CL952_OUTPUT.txt | regex ^W fixture alpha equals implied three-level: max_abs_diff=0\.000e\+00$ | exactly 1
C23 | line | T5\cl949_heldout_v1_1_scripts\exec\displacement.py | 118 | contains "windows.series(g)"
C24 | line | T5\cl949_heldout_v1_1_scripts\exec\displacement.py | 76 | contains "fsum(alpha[member] * distance[member])"
C25 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 21 | contains "录制内窗口等权，同一合格车日内有合格窗口的录制等权，合格车日等权"
C26 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 37 | contains "用冻结件的三级窗口权重 α"
C27 | line | T5\cl949_heldout_v1_1_scripts\exec\displacement.py | 73 | contains "member = acted & (distance > cut)"
C28 | line | T5\cl949_heldout_v1_1_scripts\exec\run_r2_r2.py | 210 | contains "np.array([0., 1., 1., 1., 2.]) >= 1."
C29 | output | T5\cl951_keyan2_reading_cl949_delivery\PROBE_CL951_OUTPUT.txt | regex ^D tie cut=4\.0 members=000001$ | exactly 1
C30 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 29 | contains "0.94577998"
C31 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 29 | contains "0.11092149"
C32 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 29 | contains "1.78063847"
C33 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 26 | contains "-0.01878722"
C34 | sha | T5\cl949_heldout_v1_1_scripts\exec\R1.json | 2f5be56b3cf6c4811b959b43f76adf174b748bb12ccc4167b1194d7432cc6646
C35 | time | T5\cl131_post_seed2_tools\phase_b\ssh_log\5658_10.4.42.241\meta.json | 4 | contains "2026-12-05T02:05:52+08:00"
C36 | sha | T5\cl950_keyan2_supplement_cl949_r1_p3\SUPPLEMENT_CL950_TO_CL949_R1_AND_P3_v2.md | 6975eac835b558d57bb6471d3500d93f7a6b0dd7ddeaef09e2d5dec6396f73b0
C37 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 93 | contains "失败位本身说明至少一个系统的 S 有出手"
C38 | line | T5\cl949_heldout_v1_1_scripts\exec\prelabel.py | 84 | contains "passed = False"
C39 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C40 | line | T5\cl949_heldout_v1_1_scripts\exec\prelabel.py | 105 | contains "np.array_equal(windows.alpha, body['alpha'])"
C41 | time | T5\cl952_gate_cl949_delivery\PLAN_MTIME_CL952.txt | 2 | contains "2026-12-04 18:04:59"
N01 | nocode | 把关的范围、结论、接入事项的归属与已读未读清单；不是对代码行为的断言
N02 | nocode | 把关方的核对结果、决定及理由、要守的性质；涉及代码行为之处另有逐行或输出声明
```
