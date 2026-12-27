# CL1293 | Wayformer 241 开发盲拟合 · 外层留证与三颗修订令（未签） [N01]
Tier 3 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 20:36 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 一　结论及可见边界 [C01][C05][C09][C10]

**暂不签启动令。** 现有授权没有独立的归档完成凭据。三颗首次成功的保护从公开提交开始，允许复用及接续还要证明归档和独立对账。二者可以在不同时间成立。仅办理纸面修订和源码审查，消耗 0 卡时，不碰真实输入、运行根或正本 [C01][C05][C06][C09][C10]。

证据链从 C21 第 5 行的实际主管到 C06，入口 C08 第 5–6 行以 exec 进入 C07，C07 第 53–63 行建根、落预约再替换为主管。C06 第 96–113 行把文件先写入匿名文件，104 同步文件，105 改权限，108 建名，110–113 才关闭并尝试目录同步。第 333 行先写 SEAL，第 340 行调用同一函数公开回执，第 341 行才设 committed。第 345 行移名、第 346 行收回目录权限、第 347 行调用目录同步。第 84–93 行打开失败为 PermissionError 时直接返回。第 195–196 行对 committed 后普通异常仍返回 SUCCESS。第 353–355 行另有异常退出路径 [C06][C07][C08][C19][C21]。

### 异常及反例 [C06][C09][C10][C19][C20]

| 边界 | 充分反例或观测 | 保管人动作 |
|---|---|---|
| 成功提交前 | C06 第 174–186、210–221、333–339 行。可能有合法 REFUSED、FAILED、无回执或信号。worker 第 249 行进入 truth，至第 264 行才可能读首个 H5 字节，第 271 行建读者，276–279 行取窗 [C06][C19][C20]。 | REFUSED 单列。FAILED 不能断言读过或未读。确认启动、实际访问、未知分列，按 O4 停组，不读残件 [C06][C10][C19][C20]。 |
| 已建公开名，尚未完成提交函数 | 第 108 行后 110–113 行异常，341 尚未执行。可能尝试发布 FAILED，因同名独占失败而最终返回 3 [C06]。 | 一旦有有效首份 SUCCESS 即锁定。冲突交负责人，禁止用后来退出覆盖、重跑或接续 [C06][C10]。 |
| 已提交，尚未移名 | 第 341–344 行之间收到信号或失联 [C06]。 | 保留成功和真实退出两条事实。锁定，停止复用、接续、重跑 [C06][C10]。 |
| 归档进行中 | 第 345–347 行任一步失败，或 87–89 行跳过同步，仍可能见公开成功和 0 [C06]。 | 缺最终凭证即锁定首成停组。只看目录位置、000 或封存摘要均不足以证明同步 [C06][C09][C10]。 |
| 已完成指定归档操作 | 已有独立凭证但父进程失联、终态缺件、对账异源摘要不符，或成功后收到信号。 | 锁定首成，缺一项停组。只有同次全部凭证、退出 0、公开首成、独立对账和下一颗条件均通过才可交接 [C01][C06][C09][C10][C13]。 |

### 最小增量与替代路径 [C05][C06][C09][C10][C11][C12]

首选保留冻结件。请站点管理员先离线确认能否提供独立、受限、无丢失的操作结果见证。由与执行方分离的见证人于子进程创建前绑定主机、进程出生身份及实际 exec 链、尝试、绑定、代码清单、受控票据和唯一父记录。仅接受同一主管、同一尝试、预定源到目标的移名成功，目标同一目录对象收权至 000 成功，目标父目录确已打开、同一对象描述符 fsync 成功并正常关闭。任何跳过、事件缺失、对象不符或顺序异常均不给完成凭证。另须确认进程链真实来源。无法区分第 66 行和壳层自身返回 2 时保留未知，不作未开始推定 [C01][C02][C06][C07][C08][C10]。

见证限操作完成事实，不打开封存对象，不查目录内容，不向科研方送状态轨迹、大小、精细时间、失败阶段或内部文件指纹。独立保管人只收经认证的尝试标识、一次票据关联、父终态摘要、许可公开回执摘要、约定动作全部完成位、见证版本和签名。研究者仍只按原时隙见原许可字段。证明范围止于第 345–347 行约定动作，不能由此声称所有目录、文件元数据和断电耐久均已独立核过。事后再同步父目录不能反证原动作成功。当前没有获准的该类现场服务、签发键或无损证明，不能以 stat 补齐 [C06][C09][C10][C11][C13]。

若站点不能提供，备选另立非数值版。主管对目标父目录采用严格同步，移名、收权、同步及关闭均正常后，才向独立保管服务提交一次性完成声明并取得持久确认。独立端核同次关联和完整提交，验证过的新版代码提供语义担保，证明强度低于独立观测原操作，需负责人明确接受。禁止直接改原件。失去确认仍锁定首成。若采用，重算清单、绑定、签发与入口相关依赖，原三令及原三组授权件不能直接套用 [C05][C06][C07][C09][C10][C11][C21][C22]。

原签 C05 第 2–8 行、C09 第 41–51 行、C10 第 26–47 行、C11 第 351–355、357–371 行及 C12 第 8–20 行约束上述安排。现有签名、时间戳没有覆盖新增见证。两路均须另审访问边界、日志互斥、部署身份、失败与盲态、独立验收，补 WALK/EVIDENCE，负责人另签新增权限与接续判据。作为首启前补充规则办理定版摘要外部时间戳，不推定普通值守笔记都需登记。若变更入口按非数值修复重审、替身验证、更新受影响签署及时间戳。核清原要求的两次替身等摘要适用范围，再逐颗签。未获准前不做其中任何现场动作 [C01][C05][C09][C10][C11][C12][C31][C32][C33][C34]。

## 二　调用、记录与验收 [C01][C02][C03][C04]

按首轮独审意见，第 86 行与第 93、126 行同样要求明确 True，拒绝、空值、异常均不能当确认。C02 的 run_once 是独立父进程实际源码草稿，静态解析，不启动。受信保管方按第 64–93 行注入已认证票据、脚本派生参数、锁内唯一预约、见证就绪与值守身份。该适配器及独立签收方尚未实现或确认，不接受环境变量自证。由原执行方在 241 私有 tmux 中托管父进程，显式 /bin/bash 调用原 C08，经 env、nice、ionice、Python C07 再到 C06。第 99–122 行直接等同一 PID，保留原始 wait 状态，区分正常退出及信号。SSH、tmux、管道、父进程自身返回值均不代替子进程。第 132–148 行只分类，不授权 [C02][C06][C07][C08]。

拟用 C03 每行指定 runs 以外的私有父目录，另签后才准建 0700 并核归属，独占 0600。C02 第 35–50、86–127 行依次写 attempt.intent.json、attempt.child.json、attempt.json，实际前缀取尝试号。规范 JSON 单行 LF，按序互引摘要。字段含主机、尝试、三参、脚本及参数表摘要、父 PID、一次票据摘要、子 PID、UTC 秒、状态、原始 wait、exit_code 或 signal，空值表示无证。每件同步文件和目录，末件再由独立服务持久签收。部分记录可见不能替代签收。细时刻及状态只归受限保管。签收未知仍停止，读者看不到 [C02][C03][C10][C11]。

| 验收项 | 本轮静态结果 | 不得放行的反例 |
|---|---|---|
| 父进程未调用 | NOT_INVOKED 仅由调用前拒绝产生，须独立完整确认。无记录时不能判未拉起 [C02] | SPAWN_UNCONFIRMED、只有 intent 或缺签收均停 [C02][C10] |
| 启动器返回 2 | 必须有独立实证 C07 第 66 行、可信根 ENOENT 和无矛盾记录。确认未开始才核销，保留预约历史 [C02][C07][C10] | 壳返回 2、主管拒绝、权限错误、已有根均不能冲销。修复再审，不自动再试 [C06][C07][C10] |
| 正常、信号、通信中断、记录缺失 | EXIT_ZERO 或 EXIT_OTHER 与 SIGNAL 分列。中断由独立保管通道记 COMMUNICATION_LOST_HOLD，缺原件或确认记 MISSING_OR_CONFLICT_HOLD。不把本地进程继续等候误写为通信正常 [C02][C10] | 外层通信中断和真实进程退出可并存。保留两者，未知数按同次只记一。未取得可信签收不得接续 [C02][C10] |
| 环境与历史接线 | C17 第 5 行及 C18 第 25–28 行证明当时三颗预核及九件放置。C16 第 9–11、25 行实测 06 合成全量 900.923 秒含时隙等待，07、08 仅加载 309.150、305.440 秒。C31 与 C34 记录版本差别 [C16][C17][C18][C31][C34] | 不外推真实分支时长，不把 CL1229C 两次替身当作当前正式入口全链验证 [C16][C31][C34] |
| 归档和独立对账 | **未通过。** 见证、真实签收、当前互斥、最终独立验收待办 [C01][C06][C09][C10][C13] | 缺归档位或把交接物摘要当对账摘要即停 [C04][C06][C10] |

## 三　三颗修订令草案，全部冻结待签 [C01][C03][C04][C09]

限 CL1206_DEV_BLIND_FIT_ONLY。参数由 C15 第 17 行起按文件生成，C14 第 2–4 行与 C27 第 4、7、10 行核准，C02 再按固定摘要读取，输出及绑定逐颗见 C03 第 2–4 行。保留 C04 第 2、3、5 节既有约束，增加本件独立凭证要求。C22 第 1 行和 C23–C25 第 1 行、C26 第 2–4 行约束每颗 241 CPU、4 线程、禁 CUDA、nice 19、ionice 2/7、28,800 秒上限。各限一个开发读者生命周期、2,915 唯一窗，P_diff 进程内复用。无留出、评分、142 操作或 7b 第 13 项，无自动重试，独立于 142 修复 [C02][C03][C04][C09][C13][C14][C15][C22][C23][C24][C25][C26][C27][C28][C29][C30]。

- **06，wf20261006_a01**。负责人按最终审定版本独立签字 ______。全部先决条件成立方可预约并启动一次 [C01][C03][C09]。
- **07，wf20261007_a01**。事前条件式签字 ______。06 已有效首成、真实外层退出 0、获同次归档完成凭据、独立对账摘要双方相符且无未决项时，才可预约并启动一次 [C01][C03][C09][C10]。
- **08，wf20261008_a01**。事前条件式签字 ______。对 07 逐项适用同一条件，办结后即停 [C01][C03][C09][C10]。

科研（9）值守唯一正本，执行方和保管人开工前确认在岗及交接人，跨 05:00 同法，无人在岗保持暂停，不以时钟触发。签署、现场依赖、见证及前颗条件齐后才在 CL286 互斥内核尾号与前缀、逐颗追加预约回读。执行方核预约和已签摘要后只调用一次。保管人按 C04 第 39–40 行核许可首份公开回执、许可时隙、绑定、清单、输入及计数，与外层终态、归档签收和日志追加回读作独立对账。以原字节出具对账回执，绑定本令、前颗、公开件、外层、归档和记账完成。对账件与独立登记的摘要分开交付，后颗执行方复算并比对公开回执摘要。日志和日志摘要不外发。发生中断按 C10 第 26–45 行逐次登记，不探查、不删除 [C02][C04][C05][C09][C10][C13][C19][C32][C33][C35]。

## 现在需要负责人决定的事项 [C01][C09][C10]
建议仅指定站点管理员核实独立见证可行性，纸面核查不占 GPU。现阶段不签启动令。若无法见证，再审新版完成凭证方案，代价包括身份重绑、独立复审和替身算时，现无工时实测。若两者皆无，维持暂停，不能把不明首成当作可复用结果 [C01][C06][C09][C10][C11][C16]。

```claims
C01 | sha | T5\cl1293_wf241_exit_archive\REQUEST_CL1293.txt | f368a3e921ab37c60d2272cc2eaefac01d184f4c9e613e917a4e5a8f827a7897
C02 | sha | T5\cl1293_wf241_exit_archive\outer_wait93_r3.py | 9c77de2b86dcb10a473afe2936fbc912adfcc819bfd9f016789b04776f6c6b76
C03 | sha | T5\cl1293_wf241_exit_archive\ENV_CL1293_B_r3.tsv | 6ac3ad7580ff66716bd7df065fc3236aab59810020ed9fb1942fb94c343f5804
C04 | sha | T5\cl1289_wf241_dev_orders\FINAL_CL1289_B_241_UNSIGNED.md | 8b294b3a785867baaf53545243abb57973c5ae6ec4d8971389f4542ee96ca9dd
C05 | sha | T5\cl1227_wf_o4_b_owner_record\OWNER_CL1227_O4_B_SIGN.txt | 1d1dfec134e25a62fd8e3b29c589d89fafdc2eca9c3b80b1bb7a7f46f1821b4f
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\supervisor.py | 9284c359e7ec8885503da13dde3090406fc5c6951948896e139b376c070b1be8
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\launch241.py | 4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\launch\blindfit_launch.sh | 6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35
C09 | sha | T5\cl1226_wf_unknown_exit_and_B\SIGN_CL1226_B_241_FIRST.md | 56c6692315eb04ae45bcf5e2d9b66b5df2b3d02b8b8c31b2c997c226d105e237
C10 | sha | T5\cl1226_wf_unknown_exit_and_B\ADDENDUM_CL1226_O4_UNKNOWN_EXIT_r3.md | 25edf593ede7c4e7c290beeccfa497234c703f1e77bd968ddb2b7bf375ec0ebf
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C12 | sha | T5\cl1227_wf_o4_b_owner_record\REPORT_CL1227_TIMESTAMP.md | b45df95bc81dcecafa64fc8d485b5118ad2e6f743d87372af89e19623a73d5f5
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206C_LOG_r2.md | dccdfd4e26ddb3d4e41aef1ba799e2e1a7cddc63479dd029b7271c3a90f9f879
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\ARGUMENTS.tsv | 0f2bf09c0237a38063bdfd876de3eca5361f6aed285b222a176b0af7a7aa25a2
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\derive.py | ee4837f086e72505f00d61c8662d4a7bd13dcdd666120d369f81a12198439f6a
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\REPORT_CL1273_STANDIN.md | b81acca94257216f3c00b2e48ec34a1778d44263be31a68944cfbcf1cb099fd1
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\REPORT_CL1271A_READONLY.md | de4e2cd7a84352c178dc64f85761763159f932fa14288a37b89238c371cb093c
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271_place\REPORT_CL1271_PLACEMENT.md | f453c52adac4a314c095ab68e5645a86c2f416338474318244d1b844c396f826
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\receipt.py | 3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\production.manifest.sha256 | 1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\sign.json | e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261006.json | a94915972f50fcebf7bfc64a605ded7ce1a45c1aa17e5b9b3088087bb9ecc85f
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261007.json | 6ebed4e21c9ea6f5ec0b0cad8483c3e99490cad61df9bc626098ae4f0c07a98b
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261008.json | 4fd1c852a419e7e80f111671fb47dee3db7077cc064cab82a81215be54a62f21
C26 | sha | T5\cl1289_wf241_dev_orders\ENV_CL1289_B.tsv | e9c6614ad36b27d0389cbd2dea6e2725b01fd01c7536e6d2ed61f9efbb2f7726
C27 | sha | T5\cl1271_wayformer_b_issuance\ISSUED_CL1271.tsv | e44a582e750e143326a35a4993e187db98f83ad30faae24d3599e047c0373f0f
C28 | sha | T5\cl1271_wayformer_b_issuance\SIGNER_CL1271_B.txt | dc597dcb23779c255c8205d7e966455afd198a461c5b9a7d18e92b56b66ce143
C29 | sha | T5\cl1271_wayformer_b_issuance\OWNER_CL1271_B.txt | 6758d85b7ec89c3fbf1f23dbc83781236a4d95c99aa3698b08ed4e720349b017
C30 | sha | T5\cl1271_wayformer_b_issuance\OWNER_CL1271_REVIEW.txt | 7e5daac7f5e254ba04f62353548acb1e57df7487ddf1a38e448d9a2c6b29da72
C31 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\REPORT_CL1229C.md | 50782edf68608219b09dc12b67d9aec700ec327cea46e210ebfd0747da9518ed
C32 | sha | T5\cl1271_wayformer_b_issuance\WALK_CL1271_B_20261215.md | fbc896dc0c7f30f8a15d9ee6211558164e4755c74f2e91487cda49e07bf8cfb2
C33 | sha | T5\cl1271_wayformer_b_issuance\EVIDENCE_CL1271_B_20261215.md | e1cbddcb858ac17c107cafb0fa42c963c2642116d9f3cdeeb5604f95564c5f33
C34 | sha | T5\cl1271_wayformer_b_issuance\REPORT_CL1271_B_IDENTITY_AND_CODE43.md | 7c22a1d6b9096997b29aa5c3588c7c391cbafeb44c85c059a65cd1c206fa6862
C35 | sha | T5\cl1271_wayformer_b_issuance\DESIGN_CL1271_B_20261215.md | cc30bcc4123480b3a7b2d065f5116d18388718a181f528017a49b08feb10c6a6
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
