# CL1229｜Wayformer nuPlan 开发盲终拟合 B 独立终审 [N01]
Tier 3 - An unsupported release would consume a restricted attempt. Withhold release and preserve the signed scope.
Action: none

独立复核 · 2026-12-15 00:13 · T5\cl635_skills_release_active · v6 [C34][C35]

**结论　退补，暂不送签正式启动令。** 两次替身演练的成功路径按原范围收下。另有一项可从正式源码直接推出的失败回执缺陷，且第 3 节所需的主机、签发与计次依据尚未闭合。此审查不批准部署、预约、读取、改登记或重试。只在本机独立审阅下列说明、程序及工程回执，无实机操作和经费消耗 [C01][C02][C03][C04][C05][C06][C07][C10][C18][C22][C23][C25][N01]。

## 先修失败回执

**已核静态路径。** C33 第 60 行要求在启动前固定各种终态的可读编码。C25 第 8–15、88–109 行给出了 FAILED 的非有限标志约定。C23 第 161–163、249、276、374–388 行允许在真实模式进入数值检查，若遇 NonFiniteStop，工作进程会按退出码 3 写 nonfinite=1。C24 第 29–48 行会把有效记录的这个位传给主管。这是实际可达的异常分支，不需要启用故障注入 [C23][C24][C25][C33]。

**反例与影响。** 即使只有目录本身且未产出交接文件，C22 第 269–276 行已创建 pending。第 118–120 行的 _remove_unread 在目录存在时返回假。收到合法 FAILED 后，第 329–334 行会先抛 residue，第 204 行改为 nf=None，第 221–228 行输出空标志。失败状态保留，但确知的非有限标志与未测情形混在一起。原注释第 14–17、26–27 行所述删除已不符合实现。此项是源码推演，没有发生真实失败的证据。两次试验只走成功分支，不能排除该问题 [C12][C13][C16][C22][C23][C24][C25][N01]。

**最小修复建议。** 保留残件且不查看，合法 FAILED 只保留原白名单允许的状态、标志及规定时隙。缺失或损坏的记录仍为空标志，未知访问仍停报，不能凭标志判定已访问或重启。保持成功提交顺序和数值代码不变。按 C01 第 371 行复核修复并在替身上验证受影响路径。重新绑定被改代码、清单、三个系统、相应放行摘要及签发依据。原签署本身不要改写。旧两次一致性证据保留在原字节范围 [C01][C02][C03][C20][C22][C23][C24][C25][C26][C27][C28][C29][C30][N01]。

## 第 3 节逐项判定

1. **范围与签发。** CL1227 第 12–20 行已记外部时间戳以及仅签 B 范围。C20 第 14–49 行核文件、字段与命令行传入的摘要，签发人认证在入口之外。C31 第 13–20 行要求由签发方对最终批准来源及派生关系负责。须补逐颗授权的真实来源与最终摘要、release、unlock、允许落点和启动令。保留 C03 已结案的三颗首次尝试口径，残件一律不读，待负责人点名主机和路径再处置 [C01][C02][C03][C04][C20][C31]。
2. **两次替身。** 计划及报告的 r2 回执通过。独立重核 C12、C13、C14、C15 与 C17 的相互绑定。两次退出 0，每次 77 个虚构窗，70 个数组，236889 字节，交接摘要均始于 ba7e759eb0b3a025。两份许可回执仅 launch_id 和 receipt_utc 不同。直接逐字节相等及读回依据为 C16 第 86–130 行与 C12 的执行记录，本审查没有读取二进制件。检查器的反例能拒绝特定字段变化，不等于从工作进程注入失败。仅接纳 C01 第 365 行要求的替身重复性证据及本版成功路径 [C01][C06][C07][C08][C09][C10][C11][C12][C13][C14][C15][C16][C17][N01]。
3. **演练与正式环境。** 本机逐项比对 C17 中 48 个合成文件与对应的目标落地、执行前摘要，均一致。C27 绑定的三份配置与 C26 的非代码部分逐一吻合，三份各列的 43 个代码摘要与本机源码相符。逐项比较后，演练版本有四项差异，分别为启动 shell、realbind、主管与工作进程。另有启动器与夹具差异。模拟身份、虚构系统、短时隙不证明真实签发、三系统读者或 900 秒发布。正式主管提交成功回执早于移名，归档异常仍按首次成功锁定并停报，见 C22 第 202–203、349–356 行 [C02][C03][C10][C16][C17][C19][C20][C21][C22][C23][C26][C27][C28][C29][C30]。
4. **现场缺项。** 按 C18 的 415 行重新计数，167 项匹配，含解释器及 166 个软件包 RECORD，对比字段无冲突。166 项补充元数据无独立基准，不能当作安装载荷全量验证。49 个正式项目文件缺失，33 个受限或身份引用待核。后者含 3 个检查点身份引用，无由此打开检查点的理由。按 C05 第 3–8 行先区分实际读取依赖与身份引用，取得正式放置许可后逐件回核。受限文件的核对方式先另获授权，不以盘点代替正式读取。正式根目录与演练根目录不可互证 [C02][C05][C10][C17][C18][C20][C23][N01]。
5. **日志与最终合并。** C04 第 18 行的独占追加和回读、C32 的独占只读快照及前后连续性可采信。快照已释放。需把 CL286 无冲突或解除依据及其他写入方协调凭据归入终稿。逐颗办理时在独占锁内复核最新摘要与尾号，预约后读回，实际结果另记，遇未知按 O4 停线。不能用远端预约、进程消失或预留标志证明实际读取。待差异和落点闭合，更新正式走查、证据表和批准清单，复核最终版本后再送负责人。B 不授权第 13 项或 GPU 让卡 [C01][C02][C03][C04][C20][C23][C31][C32][N01]。

**审查边界。** 本次为阻断判断。条款取自原登记和签署记录，证据来自本机公开工程材料，未独立查外部台账或远端，不核实际输入、正式授权件、原日志、残留及任何受保护内容。完整正式依赖与启动证据尚未验收。门禁 PASS 仅针对本文。未增加新的科学阈值 [C02][C03][C05][C06][C07][C34][C35][N01]。

```claims
C01 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C02 | sha | T5\cl1226_wf_unknown_exit_and_B\SIGN_CL1226_B_241_FIRST.md | 56c6692315eb04ae45bcf5e2d9b66b5df2b3d02b8b8c31b2c997c226d105e237
C03 | sha | T5\cl1226_wf_unknown_exit_and_B\ADDENDUM_CL1226_O4_UNKNOWN_EXIT_r3.md | 25edf593ede7c4e7c290beeccfa497234c703f1e77bd968ddb2b7bf375ec0ebf
C04 | sha | T5\cl1227_wf_o4_b_owner_record\REPORT_CL1227_TIMESTAMP.md | b45df95bc81dcecafa64fc8d485b5118ad2e6f743d87372af89e19623a73d5f5
C05 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C06 | sha | T5\cl1229_wf_b_rehearsal\DISPATCH_CL1229_WF_B_r2.md | 22417e959da7b524b6fa70412d052a2f4358cdfba947157a1a826ce688834a65
C07 | sha | T5\cl1229_wf_b_rehearsal\SUPPLEMENT_CL1229A_SYNTH241_r3.md | 3b2877f1fe9cdccd30401082aecada2292609f256e421504f91b8fe8938eb61c
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\PLAN_CL1229A_r2.md | 60e10f4d8c6eb816064aa1be84a2a9d7b78f5bbc9bc723d21457648134715c25
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\CLAIMS_PLAN_CL1229A_r2.txt | 8b72b154520a425ae83520335282c586a836e0cd212bc9d225518651f63b8148
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\REPORT_CL1229_B_r2.md | db0f03af5ca142401c21b3780f5dfcb4cd6ed13da6b0a9f1b2c6fc2a7ff973e6
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\CLAIMS_REPORT_CL1229_B_r2.txt | 8ec35d78c159166e63f86774450f8f9db4d243ffe9f3e12c372e41b1e1d4b2e1
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\result.json | 02b79f5a76d1ab75d65877568e7dfb21699b5acdb34a1213daa9dcbe5039aa69
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\audit.txt | 74712d53d9fe4e825c14feb5fc0f1cfc01c8508ab56ec4a66c9564bdbff1fa55
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\trial_A_receipt.json | e0609bfc636e0b19afb558611c0a76509cc6a7bdf2318f26b64061408e30577c
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\trial_B_receipt.json | faacb25328691d2c0715f64f0b93b1905731b265332114c1626358fe46637ba4
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\package\exercise.py | 4d8396ddc59e177036116785e563ebc6ebada7697566dee33b7e9713c265ca52
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\deployment.json | a4fbed21e52ed8bd47ed22d87138a845031c7359f91f6c727a8c8223b6a7d79c
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\inventory.json | 132856aba600f0a2471411076a5fe86a5496b1b18620cae4bc2b52cc6f93a99a
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\changes.diff | 0dc8d1a329f0f66b20455ecdb121b326127e2c2f96aefac819f0b2bec7e17fb3
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\launch241.py | 4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\launch\blindfit_launch.sh | 6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\supervisor.py | 256a25eec8ae0dc0b7b1a6026f3fe68ee038fcdd06dd0450a29a9ce3cfdc5476
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\wire.py | 47d06b0cf9be920c2e37168ef42539b61991e7ff84fbfc64577cfb66cb647913
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\receipt.py | 3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\realbind.py | 6a1555a5d543e31b6532949d2f4a8ff2e7b85ed603bf9e6fedb63e7de8b1667f
C27 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\sign.json | 9b8ff88de7a6e3137958acd912ef82b2022faa927069c7cff06a9001d43cb5a9
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261006.json | 1b6c94b946bd3d4dca8c6778cc99cea77307d8d0d6e9c1e84874176d0b2c5885
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261007.json | 564eb44ef6a63c6dd992a5153e1111f436d0ca3c37000b0afc1407b530e42e96
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261008.json | ab8a2aae36134db0ca52f9457b4a469e4202cf62f8620b7abdd8b9faa86e9338
C31 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206C_LOG_r2.md | dccdfd4e26ddb3d4e41aef1ba799e2e1a7cddc63479dd029b7271c3a90f9f879
C32 | sha | T5\cl1229_wf_b_rehearsal\LOCK_OBSERVATION_CL1229.txt | 1b047a93d16b602dbe47be08331ecb5783b5cf0006257f1001cd2e6614a27a4d
C33 | sha | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 032201e7e82d70e27cc6e5dc94ecb1335199d2fc0821520760307448984eb252
C34 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C35 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Independent scope, status of this review, distinctions and engineering recommendations.
```
