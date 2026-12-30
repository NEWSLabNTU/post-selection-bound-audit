# P09　Wayformer nuPlan 开发集 CG(F0) 单臂盲拟合申请 [C6132][C6251]
Tier 1 - 仅供负责人决定，未发令 [C13][C6251]。
Action: none
台北 2026-12-29 14:15。申请限 241 原域，按原登记的三颗开发系统各盲拟合一次 CG(F0)，只写本次独立私件、原域读回和封存，域外只交行政回执。既有三次拟合的锁、权限和产物均不复用。此项属于构建开始后、见本格评分前追加的描述分析。主对照只用 S−CG(F0)，CG_S 留作同参诊断。若来不及，由负责人决定等待或留缺 [C6132][C6133][C6136][C6184][C6185][C6251][C6370][C6371]。

| 拟议顺序 | 开发读取器启用 | 逐键取窗 | 唯一窗 | 仅本颗独立绑定 [C6344] |
|---|---:|---:|---:|---|
| 20261006 | 1 | 2,915 | 2,915 | 本颗模型身份、账首、索引、投影、批准与排他预记 [C6344] |
| 20261007 | 1 | 2,915 | 2,915 | 同六项另核，不沿用上颗签件 [C6344] |
| 20261008 | 1 | 2,915 | 2,915 | 同六项另核，不沿用上颗签件 [C6344] |
| 合计 | 3 | 8,745 | 2,915 | 同一份 40 车日全体合格窗，含无可换动作的窗 [C6184][C6344][C6370] |

每颗限同源开发 H5 整件身份核验一遍、同一名单逐窗取目标一次，只用前 30 帧平面坐标和有效位。整件校验与按窗提取分列，表内是逻辑取窗次数，不承诺物理打开次数。原折外选择与全量回拟共用这次取窗所得的内存误差。每颗完成后核真退、读回和锁定再接下颗，失败或不确定即停报，不自动重试 [C6181][C6182][C6185][C6343][C6344][C6370]。

三颗共用原特征七件、五折、缓存索引、名单和车日分组，核开发源、程序与运行环境。分颗用各自原 epoch 150 预测账与分片，仅取 S0 六模式、概率、首个最大值，按原槽和候选序核菜单，配原上下文、两项计数及速度组成 36 列。无可换窗保留并关门，若无未使用的上下文，只在预先绑定后用确定的零占位，不参与训练。候选顺序照原账，不按身份字串重排 [C6182][C6343][C6344][C6370]。

专用入口 cg_single.py 第 344 行 Cohort.fit_one，SHA-256 为 7c33b337283449fda040972c7aa44bc34f882b60f4eaf7759802460784cc0ae6。固定 κ 为零，独立选择 α、λ 和数值门槛，逐录制再逐车日等权。三颗本机合成首次退出零，175 项含 24 个预期拒绝。每颗 480 行、赢家和回拟模型均与独立参照核符。原组合拟合含回执时段，按旧节奏每颗约 15 分钟，含衔接预留约 50 分钟，另计现场验源及等待。尚无本次实际耗时 [C6180][C6185][C6343][C6345][C6346][C6347][C6348][C6349][C6368][C6369][C6370][C6371]。

放行前由原程序岗交真实适配，独立保管与监督核来源、投影对应、授权及预记、实际运行环境、私域写回与退出。真实读取器此前路径保护拒绝仍保留。取窗结束时关闭或覆盖不符须抛错，不能仅返回假值。现有输入合同的实际绑定仍为空，本机合成不能签发实权。原 CL449 全入口不用，不重拟 N6、S、P_diff 或 CG_S，不重开原封存，不含任何留出接入实跑、评分、其他标签、前向、推送及删除 [C6136][C6181][C6245][C6251][C6252][C6253][C6343][C6344][C6370][C6371]。

SUPERSEDED-OK accept_o.txt 逐项观测原件，与同次退出及摘要分列。首稿漏标该区别，第二稿表头缺同行出处，两次拒件均保留，本版只补这两项说明 [C6348][C6349][C6386][C6388]。
SUPERSEDED-OK CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r2.txt 只列前稿拒绝原因 [C6388]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C6132 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md | 7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861
C6133 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\CLAIMS_SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229_3.txt | 81934f938c483d6ebe93370fbd10e6089da39be46728b1b3bf5af44f26496cf5
C6136 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\signed_heldout_29n.json | 30f1d64fdc49ebc26f069d52fff8b696c4ff44b597236743c2daf1d65eb3de8a
C6180 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\fitcore.py | 90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5
C6181 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C6182 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\inputs.py | 9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9
C6184 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C6185 | sha | T5\cl1330_keyan10\wf\WF241_RECEIPT_r2.md | 612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce
C6245 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\CLAIMS_HANDOFF_WF_CG_DEV_29N.txt | 4630df4ad35ec7815301ba1f71376a069b357eb4cf8813f90230753b2d70e40d
C6251 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_29n_cg_direction.json | be0b87c0a60734103e13516c0522b29a2f63cda05a8421ba8761dfc5c8ca9b12
C6252 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ENGINE_29O_CG_DIRECTION_AND_KEEPER.md | 927ab958ea2a70f20db66db773e97bb651a146912eec907e3ae794c48f950dc4
C6253 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ENGINE_29O_CG_DIRECTION_AND_KEEPER.txt | d706bb9e79e571745b25eae9fffac5b42f16f7db7823b343931a92433f02dc44
C6343 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\cg_single.py | 7c33b337283449fda040972c7aa44bc34f882b60f4eaf7759802460784cc0ae6
C6344 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\INPUT_CONTRACT_O.json | 222eacbd10c7a0e6c4b6fcf7e061d70f276714c61d5eba0a60e70e867633d979
C6345 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\PLAN_O.tsv | 55a8d16cf08c39fa6474650391726a0257014829d7bc49b646d869444543dd32
C6346 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\accept_o.py | 3661bea065682494b225115a7939ff754815026cb9795e8eea3b9b6f2360972c
C6347 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\reference_o.py | 8cc035257c2d6a2922fc45d4ec15b10c9dc090a003ef9ae820a6171109ce453a
C6348 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\records\accept_o_rc.txt | 92a40490568abea85e056c923dcf21fd224fae358493932bf06a6bdaca3286f2
C6349 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\records\accept_o.txt | f4e20d35bd1463f943f0217935f53cc572faf5658b2a9fac1f20f5dbfefafd88
C6368 | sha | T5\cl_mainline_coord_resume_20261226\takeover\check_cg29o.py | a0f3de13a28ece6c05a0e7efd5e42545f8a6cee5442058e3ad2bae99107eede9
C6369 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_cg29o.txt | d954fd09877fb6f7732b77e68da08e0d2a8fdf2ac1f2bc32d3e8f99316a62f08
C6370 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\HANDOFF_SINGLE_CG_29O.md | 481efadb0ba842457d12934630960777c94cb25ede7067f3945809ef8f5772e1
C6371 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\CLAIMS_HANDOFF_SINGLE_CG_29O.txt | 726f18617dbcf0d98203be8bb1b4bba49d17b6d1778761e60d1b94f3be30f56e
C6386 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\ask_p09_first_refusal.txt | cd8f8e0c0e38c4a92295ff802a0191583b39fd5092ebec905e38fa86fd1ab19e
C6388 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r2.txt | 87916dfd2814d132f10c5a70c91873046b2c0de639c5977628e956a1d8952532
```
