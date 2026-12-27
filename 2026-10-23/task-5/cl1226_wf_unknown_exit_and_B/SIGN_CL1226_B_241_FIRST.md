# CL1226 | 签字单 B · 241 上 Wayformer nuPlan 开发盲终拟合首次启动范围 [N01]
Tier 3 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-14 23:32 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**本机待签，缺件暂缓执行。** 本单与 C01 一并送签。负责人可先签下方 B 范围，正式签发仍须按 CL1206 r4 和 CL1206C 补齐第 3 节并绑定最终凭据。本页不产生预约、解锁或开跑令。特别区分已签的日志口径 A、拟签的开发侧 B 与另签的留出侧 C。C 是本线 7b 第 13 项 [C01][C02][C03][C06][C07][C12][C13][N01]。

## 1　请求签署的范围

**依据已核。** CL1216 证实下列三个首次尝试均未下发、未发起，每颗启动 0、访问 0、未知 0。12 月 16 日 22:00 的偏离重做条件未触发。走原绑定、同一开发集正常首次流程。保留 A 的指定保管人科研（9）。不换副本、不按中断重启、不预批重试。CL1221 的科学咨询 A 及复核见 C09 至 C11，采纳范围限 C01 [C03][C04][C05][C06][C07][C09][C10][C11][C17][N01]。

**用途与上限。** CL1206_DEV_BLIND_FIT_ONLY。限 Wayformer nuPlan 执行方在 241 CPU 依次办理 20261006、20261007、20261008，各一次首次尝试。每颗一个开发读者生命周期，2,915 个开发窗各取一次，进程内复用，不为 P_diff 再开读者。按原约束分别保管 N6、S 和 P_diff，不对研究者显示开发表现、预测、参数或逐窗结果。禁止访问留出集、调整登记、跨机代跑、另开分析或拿此次授权做重启 [C06][C08][C12][C13][C14][C15][C19][C20][C21][C23][N01]。

**运行边界。** 拟用 241 的 /home/thsxw/cl788/wf1206，经签准后在服务器私有 tmux 串行执行。CPU 四线程、nice 19、禁用 CUDA。首个发布时间 900 秒，周期 900 秒，每颗时限 28,800 秒。只接收许可时隙内的规定公开字段，不轮询、不查私有路径或细时序。前一颗成功且完成对账方可办理下一颗，任一异常停报 [C12][C14][C15][C16][C19][C20][C21][C22][C23][N01]。

## 2　确切摘要和签署对象

下列为本机已核的拟签字节。三份系统绑定分别与 sign.json 一致，每份 code 清单列 43 项，本机逐件核对均相符。fit241/plan.md 与原登记同摘要。C01 单独登记，不能用它替换原 plan 或改写任何既有摘要。下表与文末清单合读，包含入口、签署清单、程序、旧版证据与补充件。没有核验 241 实机本次落点，也未读取 H5、解锁件或私有目录 [C01][C06][C08][C12][C13][C16][C18][C19][C20][C21][C22][C23][C28][N01]。

| 对象 | SHA256 |
|---|---|
| 退出未知补充 r3 [C01] | `25edf593ede7c4e7c290beeccfa497234c703f1e77bd968ddb2b7bf375ec0ebf` |
| CL1206 r4 [C06] | `79bc96316ecf67a379aa8125491426a80279e0bf253da220ea5202adaa421d40` |
| 原登记，同 C28 [C08] | `405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e` |
| 逐次记账程序 [C12] | `dccdfd4e26ddb3d4e41aef1ba799e2e1a7cddc63479dd029b7271c3a90f9f879` |
| 补件 r2 [C13] | `ef5e392410df17f9585aff64016b1b3f82ae7d1c08963584e3965722e30ff6b1` |
| 首交 r3 [C23] | `f9f284d3fc131df76d9310a76b8e46f38ad5d6927f5e809775f2e01c9c3b41c4` |
| sign.json [C18] | `9b8ff88de7a6e3137958acd912ef82b2022faa927069c7cff06a9001d43cb5a9` |
| wf20261006_a01 [C19] | `1b6c94b946bd3d4dca8c6778cc99cea77307d8d0d6e9c1e84874176d0b2c5885` |
| wf20261007_a01 [C20] | `564eb44ef6a63c6dd992a5153e1111f436d0ca3c37000b0afc1407b530e42e96` |
| wf20261008_a01 [C21] | `ab8a2aae36134db0ca52f9457b4a469e4202cf62f8620b7abdd8b9faa86e9338` |
| launch241.py [C16] | `4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7` |
| blindfit_launch.sh [C22] | `6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35` |

## 3　正式签发前须补的证据

| 经手方 | 必须交回或核准 | 当前状态 |
|---|---|---|
| 负责人、签发方、科研（9） | 签 C01 及 B 范围，外部时间戳、真实签署来源、签署人和时间、原件路径及摘要、逐颗身份与允许落点。分别核实签署原件和三份派生授权的关系。sign.json、聊天文本、三份 JSON 和摘要校验均不能自行认证签发人。逐颗最终授权摘要、release 与 unlock 预定摘要和原登记应吻合 [C01][C06][C08][C12][C16][C18] | A 已签。其余待核，未签发 [C03][C04][C07][N01] |
| 执行方 | 交新版入口获准的端到端替身演练、两次输出摘要逐位相同凭据，覆盖实际授权边界、启动层、主管与工作进程、CPU 隔离、许可发布及受保护端身份核验。旧版两次 77 窗演练和新版静态核查各有适用范围 [C06][C08][C13][C23][C26] | 新版缺完整回执。此单未开演练 [C13][N01] |
| 执行方、协调方 | 核准落点、运行环境与完整依赖。按 CL1220 逐机核每项来源、目标路径与 SHA256，独占新建的项目放置后再回核。若核验需要受限访问，先明确授权，不能以核验为由预读 H5。任何变更重审 [C12][C13][C16][C18][C27] | 仅本机静态核对，现场未签收 [N01] |
| 科研（9）与 CL286 协调方 | 核日志唯一正本、独占追加与回读方案、CL286 无冲突或解除依据、应急对账。沿用 A，并把 C01 绑定到逐次程序。办理时在锁内复核最新摘要和实际尾号，不预占序号 [C01][C06][C07][C12][C25] | 已指定保管人，未取得独占与无冲突回执 [C07][C12][N01] |
| 执行方、独立复核人、负责人 | 正式走查及证据表，独立终审，最终依赖、补件和签署来源的完整摘要集合。按最终字节签发，逐颗核准启动令，缺件不得推定通过 [C06][C12][C13][C23][C24][C25][C26] | 待齐。本次文件门禁只核正文及其依据 [N01] |

## 4　签发后的逐颗顺序

1. 仅在正式签署和上述证据齐备后，保管人按 C12 在唯一桌面日志追加该颗预约，核原前缀、追加字节和回读回执。每颗先对齐批准摘要、绑定和预约，再由唯一执行方调用一次。每次真实启动单记，包括启动后遭拒的情形 [C01][C06][C12][C16][N01]。
2. 保管人按许可凭据另行追加结果。区分 H5 字节读取、读者生命周期与实际取窗。首份成功有效且身份吻合才可复用。成功回执提交后若移名或归档有疑问，仍锁定首次成功并停报。拒绝、失败、失联、证据冲突或残留均不得自动再发。退出未知按 C01 办理，保留原预约、追加未知、停线，不查标记、不删文件 [C01][C06][C12][C14][C15][C23][N01]。
3. 三颗均办结后再审 7b 第 1–12 项，交负责人签第 13 项。B 不授权 142 构建或前向、MTR 07 让卡、留出集接入或销毁。第 13 项和工程准入前不部署让卡程序 [C03][C06][C08][C13][C23][N01]。

## 5　签字栏

**B 范围签署句**　本人同意第 1、2 节所列开发盲终拟合首次尝试范围和第 3、4 节的限制。以 C01 同时签署为条件。范围签署不代替缺项验收和按完整摘要正式签发。负责人 ______　台北时间 ______　本件最终 SHA256 ______　C01 最终 SHA256 ______ [C01][C06][C12][N01]。

**正式签发留空**　真实签署来源及摘要 ______　外部时间戳凭据 ______　逐项证据、获准落点及完整摘要集合 ______　独立终审 ______　保管人确认 ______　负责人及台北时间 ______　逐颗授权与启动令摘要 ______。未齐全前不得预约、解锁、部署或启动 [C01][C06][C12][C13][N01]。

```claims
C01 | sha | T5\cl1226_wf_unknown_exit_and_B\ADDENDUM_CL1226_O4_UNKNOWN_EXIT_r3.md | 25edf593ede7c4e7c290beeccfa497234c703f1e77bd968ddb2b7bf375ec0ebf
C02 | sha | T5\cl1226_wf_unknown_exit_and_B\CLAIMS_ADDENDUM_CL1226_O4_UNKNOWN_EXIT_r3.txt | 6f8295b9605246787f83986bb7d6c2d91de22f31c25cd2af4db900fe1a17f3d7
C03 | sha | T5\cl1226_wf_unknown_exit_and_B\OWNER_CL1226_ZERO_AND_DRAFT.txt | 06ed2274f9e590f84a0e07aeea4eb4bdbb9bffd400eaa785caa0a57f64640918
C04 | sha | T5\cl1216_wf_issuer_metadata\GATE_CL1216_ISSUER.md | 9359cf4642c31b69f59c4f90cfd930e70e909f9023d2b0a94263b015087c55a7
C05 | sha | T5\cl1216_wf_issuer_metadata\CLAIMS_GATE_CL1216_ISSUER.txt | 1eafbf273e882abcf5f7ebd51d4b158ef11ddb892a428cda70831fa266b9d690
C06 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\GATE_SIGN_CL1206_WF_7B_ROLES_AND_DEV_r4.md | 79bc96316ecf67a379aa8125491426a80279e0bf253da220ea5202adaa421d40
C07 | sha | T5\cl1210_wayformer_7b_route\OWNER_DECISION_A_ONLY.txt | f513aaf158d3528d59b1b122ad696b7a2cd9b605eff03ea8659643f0017bc4d7
C08 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C09 | sha | T5\cl1221_scientific_consultations\QUESTION_CL1221_A.md | 5423b3a30242d1f17fe882b29d90b0ae2b74ecdcc2d7cb2839a0176f74f9df62
C10 | sha | T5\cl1221_scientific_consultations\RAW_CL1221_A.md | 21b09c880d909a372958ca30cecda0d69550b0bb0b1a069b7bec3c16ca1d7566
C11 | sha | T5\cl1221_scientific_consultations\REVIEW_CL1221_FINAL.md | cd17ffaee6ffa9cb7780bea06b6bf5fb65e5e767f0c7fc2d58aeb58cbc93dbca
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206C_LOG_r2.md | dccdfd4e26ddb3d4e41aef1ba799e2e1a7cddc63479dd029b7271c3a90f9f879
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206_GATE_SUPPLEMENT_r2.md | ef5e392410df17f9585aff64016b1b3f82ae7d1c08963584e3965722e30ff6b1
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\supervisor.py | 256a25eec8ae0dc0b7b1a6026f3fe68ee038fcdd06dd0450a29a9ce3cfdc5476
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\launch241.py | 4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7
C17 | sha | T5\cl1214_wayformer_7b_access_routes\SUPPLEMENT_CL1214_CL1210_EVIDENCE_AND_1220.md | 948f7f9b3dac836207f36278490bc4830da72fe8cf8596382f4e33aae6b4bb69
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\sign.json | 9b8ff88de7a6e3137958acd912ef82b2022faa927069c7cff06a9001d43cb5a9
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261006.json | 1b6c94b946bd3d4dca8c6778cc99cea77307d8d0d6e9c1e84874176d0b2c5885
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261007.json | 564eb44ef6a63c6dd992a5153e1111f436d0ca3c37000b0afc1407b530e42e96
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261008.json | ab8a2aae36134db0ca52f9457b4a469e4202cf62f8620b7abdd8b9faa86e9338
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\launch\blindfit_launch.sh | 6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206_FIRST_r3.md | f9f284d3fc131df76d9310a76b8e46f38ad5d6927f5e809775f2e01c9c3b41c4
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\CLAIMS_REPORT_CL1206_FIRST_r3.txt | de344d7d9e2df1f389958180f0291e90199dc536c1bf1b12456d18db35a283bd
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\CLAIMS_REPORT_CL1206C_LOG_r2.txt | 3965fa9239d5ddd9825c0e68c4ccb922e85d3b393146c92ed9febe27c00ae3cb
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\CLAIMS_REPORT_CL1206_GATE_SUPPLEMENT_r2.txt | b0d8e746d7dec033eeac9e1d532bff3370ddf531248a86181c810ee26c4ef20b
C27 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
