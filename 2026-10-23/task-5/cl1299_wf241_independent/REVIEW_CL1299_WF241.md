# CL1299 | 241 CPU 开发盲拟合的独立审查意见 · CL1293 r3 [C36][C37]
Tier 3 - An unsupported release may consume the first attempt. Withhold operational approval when evidence is incomplete.
Action: none

科研（9）独立复核 · 2026-12-15 20:37 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**可交负责人读稿，三颗均暂缓签令。** 本地只读核查覆盖外层源码、环境表、签署边界及正式提交路径。未运行候选或正式程序，未接触服务器、正本、研究输入或封存件。C37 第 2、43–44 行与 C36 的本机摘要一致，文档检查通过。实际值守、持久签收与归档见证尚无独立验收结果 [C01][C02][C03][C36][C37][N01]。

## 外层实际留证 [C02][C36]

- **已纠正一处接口风险。** 自首审稿至本版源码只改第 86 行。旧写法忽略返回值，接口若用 False 表示拒绝而没有抛异常，调用仍可能继续。新版第 86、93、126 行均要求明确 True。第 86 行失败早于首次落证，不能因无记录认定未调用 [C02][C38][C36]。
- 第 26–32、74–89 行核参数表、选择唯一行，独占写意向。第 94–122 行显式启动 Bash，直接以同一子 PID 等待，保存原始 wait 与信号。启动壳第 5–6 行及启动器第 53–66 行逐次替换进程。父进程能确认进程链终态，返回 2 的来源仍须独立辨明。仅在确证启动器第 66 行、正确父根下该颗条目确实不存在、无矛盾时按未开始停报。无法定位则保留未知。已有根时按 O4 停，不探查 [C02][C06][C07][C08][C10][C30][C36]。
- 第 35–50、87–129 行按顺序落意向、子进程和终态。调用前许可环节异常可记 NOT_INVOKED。创建未证实、等候未证实、子记录缺失须保留各自原始状态。即使子记录写入失败也尝试等待。终态同步后须独立签收。第 132–148 行只分类，通信丢失与进程实际终态可以并存。正式接收方必须核齐同次三件或有独立证明的未调用分支，不能将末件摘要、分类返回值或签收本身当接续许可 [C02][C10][C36]。
- **尚缺实现。** 第 64–68、75、86、93、126、132–148 行的授权来源、锁内单次消费、见证预置、持久应答和可信判定仍依赖外部服务。第 151–152 行无可用命令入口。须验收真实适配器、执行身份及唯一在岗交接，缺任一项不预约 [C02][C09][C36]。

SUPERSEDED-OK outer_wait93.py 首审稿仅用于核对第 86 行修正，当前版本以 C02 为准 [C02][C38]。

## 归档与首成 [C06][C10][C19][C20]

| 观察边界 | 独立判读及处置 |
|---|---|
| 提交前 | 主管第 174–186、210–221 行及回执第 9–20、27 行有不同失败路径。拒绝与失败分列。工作进程第 249 行切阶段，264 行才可能首次读取开发源，271、276–279 行分别建读者和取窗。失败不证明实际读取，按签署补充第 39–45 行分列计数 [C06][C10][C19][C20]。 |
| 公开成功已建名 | 第 340 行调用的第 108 行先链接，110–113 行仍可能异常。此时第 341 行尚未置位，197–221 行再次发布可能遇同名失败并从 353–355 行退出 3。先锁定已确认的有效首成，冲突停报 [C06][C10]。 |
| 已置位到归档中 | 第 345–347 行移名、收权、目录同步任一普通异常仍可按 195–196 行返回成功。第 87–89 行还可能跳过同步。公开成功、外层正常返回及目录权限三者合并仍不足以确认完成 [C06][C19][C36]。 |
| 指定操作完成后 | 即使已有归档见证，通信丢失、终态未签收、独立对账不符任一仍停组。各分支一旦已有首成且归档或接续依据存疑，均锁定首次成功、停复用、停接续、不重跑 [C01][C09][C10][C36]。 |

现有证据不能闭合。可行方向是独立站点在创建子进程前接受票据，随后将实际进程出生身份与执行链绑定，在受控边界内核对同一主管的移名、同一目录对象收权、目标父目录同一打开对象的实际同步成功及正常关闭。无完整事件或仅有操作请求不给凭证。见证方不打开封存对象，不导出内部明细或时序。只向保管人交与票据、终态、公开件相连的认证完成位。仅证第 345–347 行指定操作，不足以证明所有目录及文件元数据断电耐久。当前未核实站点有此能力 [C06][C09][C10][C11][C36]。

## 环境、补充和逐颗条件 [C03][C09][C36]

本机逐行核对三颗，环境表第 2–4 行与 CL1289 共有列仅 status 改变，三参数与 C14 同行相符。新增外层摘要均为本次 C02，独立签收与归档均待补。本阶段使用预计算开发预测与 CPU 盲拟合，未作论文双臂读数，不能外推到 142 留出前向。CL1273 第 9–11、25–29 行中 06 为全量替身，07、08 仅载入。旧两次替身与现清单有四件差异，签前仍须核定双替身凭据的适用范围 [C02][C03][C14][C16][C21][C26][C34][C36]。

签署原件第 2–8 行和 CL1227 第 8–20 行的时间戳未覆盖新见证。只签发放置的 CL1271 第 1–7 行不授权开工。按 C36 第 26–32 行另审见证权限、可见范围、失效处置、走查与证据表，作为补充规则另签并在首次真实启动前存证。若改用新版主管的完成声明，独立签收只直接证明收到声明，须明示证据强度变化，重做受影响清单与授权绑定、非数值复核、替身演练和时间戳。不得改写冻结件 [C05][C09][C10][C11][C12][C29][C36]。

C36 第 50–56 行的串行条件与本轮要求一致。06 独立审批，07、08 各自仅在前颗首成有效、外层正常退出、归档凭据完整、异源对账摘要一致且无未决项时才可办理预约。值守缺席则等待，时钟本身不能触发。当前三行均无执行许可 [C01][C02][C03][C09][C10][C36]。

## 现在需要负责人决定的事项 [C01][C36]

建议先指定站点独立见证责任人作纸面可行性判断，不占 GPU。若能力不足再比较新版主管方案，新增复审、重绑、演练及存证成本尚无实测。若两种方式都不具备，继续暂停，避免首次结果锁定后无法证明可复用 [C09][C10][C11][C36][N01]。

```claims
C01 | sha | T5\cl1293_wf241_exit_archive\REQUEST_CL1293.txt | f368a3e921ab37c60d2272cc2eaefac01d184f4c9e613e917a4e5a8f827a7897
C02 | sha | T5\cl1293_wf241_exit_archive\outer_wait93_r3.py | 9c77de2b86dcb10a473afe2936fbc912adfcc819bfd9f016789b04776f6c6b76
C03 | sha | T5\cl1293_wf241_exit_archive\ENV_CL1293_B_r3.tsv | 6ac3ad7580ff66716bd7df065fc3236aab59810020ed9fb1942fb94c343f5804
C05 | sha | T5\cl1227_wf_o4_b_owner_record\OWNER_CL1227_O4_B_SIGN.txt | 1d1dfec134e25a62fd8e3b29c589d89fafdc2eca9c3b80b1bb7a7f46f1821b4f
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\supervisor.py | 9284c359e7ec8885503da13dde3090406fc5c6951948896e139b376c070b1be8
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\launch241.py | 4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\launch\blindfit_launch.sh | 6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35
C09 | sha | T5\cl1226_wf_unknown_exit_and_B\SIGN_CL1226_B_241_FIRST.md | 56c6692315eb04ae45bcf5e2d9b66b5df2b3d02b8b8c31b2c997c226d105e237
C10 | sha | T5\cl1226_wf_unknown_exit_and_B\ADDENDUM_CL1226_O4_UNKNOWN_EXIT_r3.md | 25edf593ede7c4e7c290beeccfa497234c703f1e77bd968ddb2b7bf375ec0ebf
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C12 | sha | T5\cl1227_wf_o4_b_owner_record\REPORT_CL1227_TIMESTAMP.md | b45df95bc81dcecafa64fc8d485b5118ad2e6f743d87372af89e19623a73d5f5
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\ARGUMENTS.tsv | 0f2bf09c0237a38063bdfd876de3eca5361f6aed285b222a176b0af7a7aa25a2
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\REPORT_CL1273_STANDIN.md | b81acca94257216f3c00b2e48ec34a1778d44263be31a68944cfbcf1cb099fd1
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\receipt.py | 3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\production.manifest.sha256 | 1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8
C26 | sha | T5\cl1289_wf241_dev_orders\ENV_CL1289_B.tsv | e9c6614ad36b27d0389cbd2dea6e2725b01fd01c7536e6d2ed61f9efbb2f7726
C29 | sha | T5\cl1271_wayformer_b_issuance\OWNER_CL1271_B.txt | 6758d85b7ec89c3fbf1f23dbc83781236a4d95c99aa3698b08ed4e720349b017
C30 | sha | T5\cl1271_wayformer_b_issuance\OWNER_CL1271_REVIEW.txt | 7e5daac7f5e254ba04f62353548acb1e57df7487ddf1a38e448d9a2c6b29da72
C34 | sha | T5\cl1271_wayformer_b_issuance\REPORT_CL1271_B_IDENTITY_AND_CODE43.md | 7c22a1d6b9096997b29aa5c3588c7c391cbafeb44c85c059a65cd1c206fa6862
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C36 | sha | T5\cl1293_wf241_exit_archive\REVIEW_CL1293_B_ORDERS_r3.md | cfcfc451c3138d232d8041ce19f8069d32a202ac54bb7cd59f5ab524612981f4
C37 | sha | T5\cl1293_wf241_exit_archive\CLAIMS_REVIEW_CL1293_B_ORDERS_r3.txt | b4e35cf180e12403efc3278e73070fef46bd234bd918c9d068b5885aac95cdc7
C38 | sha | T5\cl1293_wf241_exit_archive\outer_wait93.py | c37fb17e71ba2529bf4ffc38967bef3abe02c054c84f5563e4b7e2a3e358d3df
N01 | nocode | Independent PC review and proposed limits only
```
