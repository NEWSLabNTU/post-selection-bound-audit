# CL829 MTR WOMD 241 seed 20261006 服务器端自动续跑程序：验收计划 r1

Tier 2 - 若自动续跑程序与手工续跑不一致或该停不停，会把错误的检查点或配置交给正式训练、重复已计入的 epoch 或多占 GPU1；补救：程序只在签字后部署，任何不符即停并留记录，由人工按现行办法续跑。
Action: none

本计划写于 2026-12-07 01:14，在下列任一检查脚本首次运行之前；其 SHA-256 在首次运行前记入工具记录。用户要求见 [C01]：续跑步骤与手工完全相同，并给出自停条件；只准备、不启动，签前不部署 [C02]。

被验收的对象是监督程序 auto_resume_s06.py [C07] 及其部署载荷 deploy_auto_resume_r1.sh [C09]、服务器只读回放脚本 dryrun_replay_a0011_r1.sh [C08]。检查脚本：渲染演练 rehearse_render_r1.py [C03]，整环演练 rehearse_loop_r1.py [C04]（替身树 standin_r1.py [C06]），静态扫描 scan_static_r1.py [C05]，回放判读 read_dryrun_r1.py [C10]。演练加载的是部署载荷里的字节，不是另一份源码。

## 属性与检查

| # | 属性 | 保护什么 | 检查（脚本与用例） | 期望值与来源 | 必过用例 | 必败用例（只改一处） |
|---|---|---|---|---|---|---|
| P1 | 续跑步骤与手工相同 | 用户条款"续跑步骤与你手工续跑完全相同" [C01] | render R1、R2；loop A 的"a0012 … equal to manual"；服务器回放 *_equals_* | 自动渲染的 a0012 prepare/driver/read_current/launch/verify/launch_verify 与手工 recovery12 逐字节相同，stage 只差手工删去的 ps 一行 [C11]；10→11 同理 | R1、R2、A | MF1：a0011 global_step 加 1 后 R1 相等性必须为假 |
| P2 | 只从最新已发布检查点续 | 不重复或跳过已计入 epoch | loop A（采集到的 a0011 事实等于由 #6181/#6179 构建的事实 [C12][C13]）、P 链；回放 facts | run_failed 的 last_complete_checkpoint = RUN_LINEAGE 末行 = 最后一次 nas_archive_complete（attempts 1）= 副本大小与张量摘要相同，且无下一 epoch 文件，完成 epoch 大于上一次 | A、P | F08 同一 epoch 再失败（无新检查点）；F09 末行不符；F10 归档 attempts 2；F11 副本大小不同；F12 副本摘要不同；F13 下一 epoch 文件存在；F14 检查点缺失；F15 副本缺失 |
| P3 | 新尝试编号 | 不覆盖已有尝试 | loop P | 新尝试为 k+1，evo/nas/fr/runs 四个根事先都不存在 | P | F17 fr13 已存在 |
| P4 | 父链与配置校验 [N01] | 父链、配置与收据绑定 | 回放 document_check（真实 11→12 文件）；loop A（替身文档对 #6181 真实文档）、P | 七份文档只在白名单字段变化；parent_roots = 旧 + 失败根及其 lineage 摘要；attempt_ids 追加一项；收据续跑来源与绑定正确 | 回放、A、P | F28 白名单外字段变化；F29 未追加父根；F16 失败尝试的包绑定不符 |
| P5 | RNG 恢复 | 续跑后的随机状态 | verify 脚本原样断言 rng_restored；监督程序另要求 rng_restored 与 parent_chain_verified，并核首步 epoch = e+1、global_step = 续跑点 | A 用真实 #6184 输出 [C14] 通过；P 链两次 verification PASS | A、P | F32 回读缺 rng_restored；F31 提交后 verify 失败 |
| P6 | 实时指针更新 | 指针始终指向真实在跑的尝试 | loop A（第一轮后服务器指针对手工指针 [C15] 的共有字段）、P、F31 | 每次提交后原子替换 CURRENT.json；提交而未通过回读时仍指向新尝试，状态写 launched_verification_failed_supervisor_stopped | A、P、F31 | F30 未提交：不写指针 |
| P7 | 每次续跑落记录 | 可追溯 | loop P | records/RESUME_aNNNN.json 独占创建，含失败事实、文件摘要、文档摘要、回读；log.jsonl 事件顺序固定 | P | F30 未提交时无记录 |
| P8 | 自停条件 | 用户条款"给出它自己停下的条件" [C01] | loop F01–F38 | 每个停止用例的 STOPPED.json 理由与预期完全一致，调用的脚本序列与记录数一致 | P 链不提前停 | 见各 F 用例（预算 F34、同轮失败 F08、检查点缺失 F14、校验不符 F09–F13/F15/F16、未知失败 F07、seed 07 失败 F04、完成 F03、驱动消失 F02、进程未退 F05、子进程退出码 F06、GPU F20/F21、磁盘 F19、任务进程 F23、stage/launch F24–F27/F30–F32、操作员停止 F01/F35/F36、意外异常 F37、末 epoch F38） |
| P9 | 不发信号、不删文件、不改训练 [N01] | 训练进程与证据 | scan_static：AST 无 kill/terminate/unlink/rmtree/rename 等，os.replace 只在 replace_json，open 只用 xb/rb/a，subprocess 只在 Host.card/run_bash；loop：每个用例无删除、监督程序不写状态目录外的服务器文件；F25 超时不发信号 | findings 为空 | scan、全部 loop 用例 | 两个变体（插入 os.kill、插入 open(...,'w')）必须被标出 |
| P10 | 只管 seed 20261006 | 不碰 07/08 | loop F04、F03 | seed 07 的 preserve 退出即停；全部完成即停 | F03 | F04 |
| P11 | 沿用资源规则 | GPU1 与磁盘 | loop F19–F21、P22、F23 | GPU1 UUID 与总线一致、剩余显存不少于 22528 MiB、最长等 6 小时、磁盘余量大于 50 GiB、stage 前无本任务进程 | P22（先低后够，2 小时后放行） | F19、F20、F21、F23 |
| P12 | 单实例、出错即停、不重试 [N01] | 不重复启动 | loop F33、F37、F24–F32 | 同一状态目录第二次启动被 lock.json 拒绝；任何异常写 STOPPED supervisor_error；每个失败步骤只调用一次 | — | F33、F37 |
| U1 | 部署载荷即演练字节 [N01] | 部署的不是演练过的字节 | loop/render 的 payload 检查 | 载荷中监督程序摘要 = code/auto_resume_s06.py 摘要；载荷 INIT = out/INIT_production_a0012.json | 全部 | 无（不同则全部用例记 FAIL） |
| U2 | 前向渲染可用 | 夜间第一次自动续跑卡在渲染 | render R3；loop P 链 12→13→14 | 渲染不触发 Stop，旧 token 不残留，a0013/a0014 token 齐全；第六、第七次中断序号 | R3、P | MF2–MF6（参考行集被改、模板缺键、映射破坏摘要、序号用尽、stage 两个 files 行） |
| U3 | 发送脚本过包装器 | 被包装器拒绝或误扫的 SSH 调用 | scan_static：ssh_log.py 自身的 DENY/RM 正则 [C16] 作用于部署目录每个脚本的原始字节，另查 CRLF 与解码后的载荷 | 三项均为空 | scan | 无 |

服务器只读回放（一次低频 SSH，不写、不启动）由 read_dryrun_r1.py 判读：一行报告且无 Stop；a0011 事实等于构建值；渲染的 prepare/driver 等于服务器上的 a0012 副本；read_current/launch/verify/launch_verify 等于手工文件；stage 只差 ps 一行；document_check PASS。判读脚本的必败用例：对同一份输出用 --mutate prepare_equals_server_copy 必须得 FAIL。

本计划未列入、也不由本次演练证明的：真实 stage 内的 entry 模块资格检查（resolve、check_flow、check_options、qualify_row，替身不模拟）；真实 nvidia-smi、/proc 与磁盘读数；监督程序在 241 上连续运行数小时的行为。这些在 WALK 中标为"未演练"。

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是已退役的证据副本（前缀放行表），从不用于发送；发送只用原 ssh_log.py，本计划只读取它的 DENY/RM 正则。

```claims
C01 | ruling | T5\cl829_auto_resume_prelaunch\USER_INSTRUCTION_20261207_AUTORESUME.md | 6 | contains "续跑步骤与你手工续跑完全相同"
C02 | ruling | T5\cl829_auto_resume_prelaunch\USER_INSTRUCTION_20261207_AUTORESUME.md | 6 | contains "签前不部署"
C03 | sha | T5\cl829_auto_resume_prelaunch\rehearsal\rehearse_render_r1.py | 4eb3554ce7912ebdcaec4fe1f5c9a316f9ab6e86249301d24c0da22dba67238b
C04 | sha | T5\cl829_auto_resume_prelaunch\rehearsal\rehearse_loop_r1.py | 8fb3ec019faa13c53eeef039aa9809a44c0157904cce7818dc9ed5d88f56a4cd
C05 | sha | T5\cl829_auto_resume_prelaunch\rehearsal\scan_static_r1.py | a2b771ccbea196017dd0a007ae6562575ea73540435cf2bea95c60da29ff253e
C06 | sha | T5\cl829_auto_resume_prelaunch\rehearsal\standin_r1.py | bb9bb5f43ec0bca18fc9d88c11c2ba31002c6f66efaaecce563833d9f585e6aa
C07 | sha | T5\cl829_auto_resume_prelaunch\code\auto_resume_s06.py | 1cad45afc4d6ba51d539e9b5d15c9d8d6f65d1208b7a9b69cbef654bc9f70f48
C08 | sha | T5\cl829_auto_resume_prelaunch\rehearsal\build_r1\deploy\dryrun_replay_a0011_r1.sh | 1c0d81ba2090148b0eb10e2be39bebf6b9b031724f0d20a303bf5a57daa677ce
C09 | sha | T5\cl829_auto_resume_prelaunch\rehearsal\build_r1\deploy\deploy_auto_resume_r1.sh | ff10d9ed554c6f9548f708d9e936a9fb2917bad154e1208175984b10cb24eae3
C10 | sha | T5\cl829_auto_resume_prelaunch\rehearsal\read_dryrun_r1.py | 0bc3837b437a298eca5275ec32d4598a933fb6a7bc95427d2c10b2b99bf5eef3
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery12\launch_verify12.sh | 04c2cd8a5ef32d17e0a7f928d5810913d2bd2b9904b6c6395c9bc18aec990033
C12 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6181_10.4.42.241\stdout.txt | dc27ef7f04262d65feaaa3298af1274c9a9b162b0dcc741ded59f1235a1f75ba
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6179_10.4.42.241\stdout.txt | c73b8e4a0652c37cf5f2b385fb4ca712baaa3a715e17296630d7d298f21efc10
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6184_10.4.42.241\stdout.txt | 69cee7d556fd73439fba748fcd3d811c950b8b9dff3740c3373f4680b2ed3b4f
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\CURRENT_WOMD_241_NAS.json | d7fd28dd40fc046f4183152fb7544dab3b22050dcc67146f1cf3626a5acf45e2
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 期望值列写的是待检查的属性，不是对现有代码行为的陈述；是否成立以检查脚本的输出为准。
```
