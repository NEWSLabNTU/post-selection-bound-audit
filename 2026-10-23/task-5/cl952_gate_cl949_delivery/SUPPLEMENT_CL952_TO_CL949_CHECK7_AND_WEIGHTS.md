# 补充 CL952：CL949 交付的把关结果——须改三处（第 7 项核对；份额权重与三级结构的一致；分点并列的演练）

级别 1 - 同 CL949：写脚本并演练，可重做；写错的代价是执行方多跑一轮。本件不放行 7b、任何真值读取、封存或冻结。
Action: run
写于 2026-12-05 10:00（UTC+08:00），审查会话「模态翻转做强」（CL949 交付的把关方）。收件方：交付了报告 [C01] 的执行会话。负责人转发本件即同意按 CL949 [C02]、CL950 v2 [C03] 加本件继续。把关记录在 [C04]，本件各条的依据都在其中。核对纪律按现行版本 [C05]，从其中 `---` 一行起到文末适用。[N01]

## 0 把关结果

交付不收，改下面三处后重交。其余各项我逐条对过原文，成立，不重做：定义与边界情形、封存项清单、第 1 至 6 项核对及其被检出情形、批调用与随机流、聚类带的回退、R1 的全部对账数、平均行两种口径并列。你在第 0 步的停报是对的。[C04][N01]

为哪句话服务不变：留出登记 v1.1 的次要描述量 V′、V″。这些脚本跑不通，7b 不能批准。[N01]

## 1 第 7 项核对（须改）

现状：核对函数的期望值所用的份额，取自被核对的那一项自己带的字段 [C08][C09]。观察值与期望值出自同一个份额、同一组成员，差恒为零。我把登记写明的故障放进 V″ 的产生处再过核对，核对报通过 [C11]。演练的被检出情形是在生产路径之外另算一个值、作为替代值传进核对函数 [C10]，所以没有碰到这一点。[N04]

- 性质：第 7 项对三式各自的期望值，所用的组成员与份额取自接入之后读回的封存件（V′ 与 V 用 G′ 与 σ′，V″ 用 G″ 与 σ″），不取自被核对的量自己带的字段。容差照登记，1e-9 mm，不改。[N04]
- 保护的条款：冻结补充文本第 6 节第 7 项 [C07]。[N04]
- 通过的情形：替身上三式都通过。[N04]
- 应失败的情形：把登记写明的故障放在 V″ 的产生处（成员取 G″、份额取 σ′），不向核对函数传替代值，核对须对 V″ 报失败。我按这个性质试算过，参照值与故障值相差约 0.996 mm [C12]；这个数是说明，不是你的期望值，期望值由你的脚本自己算出并记录。[N04]

## 2 份额所用的权重与三级结构的一致（须加；把关方加的验收性质，不是登记内容）

现状：份额用调用方传入的 α 算 [C16]，贡献用模块按录制、车日自己聚合的日序列算 [C17]，两者之间没有一步核对。把 α 换成窗口等权、映射不变，σ′ 变了，各项核对全部通过 [C13]。登记规定份额用三级窗口权重 [C14]，三级权重由录制内窗口等权、车日内录制等权、车日等权定出 [C15]。[N04]

- 性质：封存之前，核对传入的 α 等于由同一份录制、车日映射复算出的三级权重；不相等按输入完整性失败处理，合并位为失败，明细进封存件，对外可读的仍是合并位与退出状态（CL949 的 P4 不变）。[N04]
- 相等的判法：逐窗相对差不超过 1e-12。这个数是我设的，依据是同一权重换一种除法次序的差在 1e-15 量级，而权重接错（例如窗口等权）的相对差在百分之几以上。[N04]
- 保护的风险：接入 7b 时 α 接错，份额与三个超比例量在封存时就错，留出集上没有存值可对。[N04]
- 通过的情形：替身（它的 α 与映射一致）。[N04]
- 应失败的情形：传入窗口等权的 α、映射不变，合并位须为失败。[N04]

## 3 分点并列的演练（重跑时一并改）

现状：演练里“等于分点的窗口归入较高组”是对一个写死的数组数个数 [C18]，没有调用生产代码。生产代码的写法是对的 [C19]，这一条不改生产文件。[N04]

- 性质：这一情形的演练调用生产的取组函数，输入里有一个位移值等于分点的出手窗。[N04]
- 理由：出手窗数除以 5 余 1 时，线性 80% 分点正落在一个数据值上，留出集上会遇到。[N04]
- 通过的情形：该窗不在生产函数给出的成员里。[N04]
- 应失败的情形：对同一输入按“大于或等于”另算的成员数，与生产函数给出的不同，对照报不等。[N04]

报告里“被检出”的说法只用于经过生产函数的情形；P4 的边界反例如实写成对一个手写对象的检查，不要求重做。[N04]

## 4 文件、重跑与交付

- 已交付的文件不改。改后的整套文件放进访问块里的新目录：四个生产文件（没改的也原样放一份，7b 只绑一个目录）、接口说明（接口有变就更新）、修订的验收计划、演练脚本与记录、报告。[N05]
- 修订的验收计划：为本件第 1、2、3 节各写一行（检查脚本及其摘要、期望值及其出处、通过的情形、单一故障），其余各行照原计划 [C20]；它的摘要在第一次重跑之前记下。[N05]
- R2：按新的摘要全部重跑。可以照上次在本机用合成数据跑。[N05]
- R1：它调用的函数见它的三行导入 [C21][C22][C23]。这些函数，连同它们在各自模块内调用到的函数，源码若逐字未变，不重跑，R1 的结果照旧有效，报告里用保存的脚本给出逐函数的比较；有任何一个变了，就在 241 上按 CL949 的做法重跑，并照 CL949 第 3 节第 5 条追加访问日志记录。重跑需要上传而自动审批拒绝时，不绕过，停下报告被拒的动作与原因。[N05]
- 报告（中文）：三处改动各自的通过情形与被检出情形的观察值与期望值；改动前后四个生产文件的摘要；R1 是否重跑及依据；第 7 项、合并位在新摘要下的全部情形结果。带声明块并过提交检查。交付后停下，把报告的路径与摘要给负责人，由他转给「模态翻转做强」。[N01]

## 5 约束与要防的做法

CL949 第 3 节的科学约束、第 5 节的主机与资源安排、第 7 节的授权全部不变；SSH 仍经 CL949 所绑的包装器 [C06]。[N03]

- 为了让故障情形报失败去改容差、改替身数据的规模，或保留向核对函数传替代值的入口当作被检出情形。[N06]
- 把 α 不一致的明细、成员或份额打印出来“方便排查”。[N06]
- 顺手改本件没有点到的定义、分组、种子或核对。发现别处有问题，写进报告，不自行改。[N06]
- 看不懂的地方猜着做。本件与冻结原文相抵，或两处原文相抵，就停下问。[N06]

工程问题在上述约束之内自行解决、重试，事后记入报告。验收性质不过即停报，附观察值与期望值。[N01]

下面的访问块列的是本件新增的路径；CL949 的访问块照旧全部有效。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同 CL949 派发
SUPERSEDED-OK ACCEPTANCE_PLAN.md 同目录较新的 ACCEPTANCE_PLAN_R2_REPAIR.md 是它的工程修订，只改演练脚本里的一个字段名，不取代原计划

```access
READ   | pc  | T5\cl952_gate_cl949_delivery\*
READ   | pc  | T5\cl951_keyan2_reading_cl949_delivery\*
READ   | pc  | T5\cl950_keyan2_supplement_cl949_r1_p3\SUPPLEMENT_CL950_TO_CL949_R1_AND_P3_v2.md
READ   | pc  | T5\cl949_heldout_v1_1_scripts\DISPATCH_CL949_HELDOUT_V1_1_SCRIPTS.md
READ   | pc  | T5\cl949_heldout_v1_1_scripts\exec\*
WRITE  | pc  | T5\cl949_heldout_v1_1_scripts\exec_r2\*
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\cl949_heldout_v1_1_scripts\exec\REPORT_CL949.md | 6c9c69428dbddd45e300bc8b1f911525972030cea7de6b21f13de24668cd8a1f
C02 | sha | T5\cl949_heldout_v1_1_scripts\DISPATCH_CL949_HELDOUT_V1_1_SCRIPTS.md | 613dc5a4a7d40fa95926d73d4f548daf2babea305969609a2137344dfd0e7c6f
C03 | sha | T5\cl950_keyan2_supplement_cl949_r1_p3\SUPPLEMENT_CL950_TO_CL949_R1_AND_P3_v2.md | 6975eac835b558d57bb6471d3500d93f7a6b0dd7ddeaef09e2d5dec6396f73b0
C04 | sha | T5\cl952_gate_cl949_delivery\GATE_CL952_CL949_DELIVERY.md | 89dd795ccc5ad8e7412471afd80e12431b7b7d136ff501fa314846d4b3d61d05
C05 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C07 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 100 | contains "应失败的情形：把 σ′ 用到了 V″ 上"
C08 | line | T5\cl949_heldout_v1_1_scripts\exec\postlabel.py | 72 | contains "sigma = term['sigma']"
C09 | line | T5\cl949_heldout_v1_1_scripts\exec\postlabel.py | 74 | contains "expected = term['group_U'] - sigma * acted"
C10 | line | T5\cl949_heldout_v1_1_scripts\exec\run_r2_r2.py | 185 | contains "check_closure(run, {'V_double': wrong_sigma})"
C11 | output | T5\cl952_gate_cl949_delivery\PROBE_CL952_OUTPUT.txt | regex ^F1 V_double sigma_first: V=2\.708450423518 expected=2\.708450423518 passed=True$ | exactly 1
C12 | output | T5\cl952_gate_cl949_delivery\PROBE_CL952_OUTPUT.txt | regex ^R F1 V_double=2\.708450423518 sealed_reference=1\.712528770139 passed=False$ | exactly 1
C13 | output | T5\cl952_gate_cl949_delivery\PROBE_CL952_OUTPUT.txt | regex ^W equal alpha: sigma_first 0\.361210762332 -> 0\.357118701387 ; V_prime -2\.514162929746 -> -2\.376169541202 ; closure_all=True ; implied_vs_given max_abs_diff=8\.333e-03$ | exactly 1
C14 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 37 | contains "用冻结件的三级窗口权重 α"
C15 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 21 | contains "录制内窗口等权，同一合格车日内有合格窗口的录制等权，合格车日等权"
C16 | line | T5\cl949_heldout_v1_1_scripts\exec\displacement.py | 76 | contains "fsum(alpha[member] * distance[member])"
C17 | line | T5\cl949_heldout_v1_1_scripts\exec\displacement.py | 118 | contains "windows.series(g)"
C18 | line | T5\cl949_heldout_v1_1_scripts\exec\run_r2_r2.py | 210 | contains "np.array([0., 1., 1., 1., 2.]) >= 1."
C19 | line | T5\cl949_heldout_v1_1_scripts\exec\displacement.py | 73 | contains "member = acted & (distance > cut)"
C20 | sha | T5\cl949_heldout_v1_1_scripts\exec\ACCEPTANCE_PLAN.md | 1427bf73ae18b2e676ed8e8331b12294fba6282df7d16bd61f95bbe84bc36674
C21 | line | T5\cl949_heldout_v1_1_scripts\exec\run_r1.py | 13 | contains "from bands import allocate_bundles, cluster_band, day_band, paired_mean, point, signature"
C22 | line | T5\cl949_heldout_v1_1_scripts\exec\run_r1.py | 14 | contains "from displacement import GEOMETRY_TOL, SYSTEMS, Windows, group_geometry, mean_description, use_group"
C23 | line | T5\cl949_heldout_v1_1_scripts\exec\run_r1.py | 15 | contains "from postlabel import close"
N01 | nocode | 补充的范围、收件方、把关结果的概述、交付与停止要求；不是对代码行为的断言
N03 | nocode | 科学约束与资源安排沿用 CL949
N04 | nocode | 验收性质、其保护的条款、通过与必须失败的情形，由执行方的验收计划落实；现状的陈述另有逐行或输出声明
N05 | nocode | 文件安排、重跑范围与验收计划的要求
N06 | nocode | 要求执行方防范的做法
```
