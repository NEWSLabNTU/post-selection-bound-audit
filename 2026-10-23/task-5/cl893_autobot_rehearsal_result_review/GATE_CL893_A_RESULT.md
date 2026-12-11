# CL893 · dev35 在 241 上的合成演练 A 结案审查

Tier 1 - 判定演练证据能否支持转入正式访问裁定；可由原有回执复核。
Action: read-only

**结论：接受演练 A 的执行与端点验收，结束演练。** CL888 所要求的磁盘终值尚未在交付报告中列全。它能从既有容量回执补录，无需重跑。CL886 第 4 节规定，下一步由统筹将两份正式访问前置文件交负责人裁定。[C01][C02][C05][C06][C08]

| 审查项 | 依据与判断 |
|---|---|
| 同一轮完整退出 | 本机重算英文终态报告与原始回执的摘要，与各自绑定值相符。回执内 invoked 与 admitted 的启动摘要一致，模式为 standin；逐一对上三颗种子与 joint 的启动、退出和顺序，各 rc=0。12 月 5 日台北时间 04:38:57 合并退出，04:39:09 控制器完成。终态回读摘要与 complete 事件一致。由 admitted 到 complete 复算为 9 小时 5 分 23.5 秒。[C01][C02] |
| 签署版 r5 与旧输出 | 5606 记录六组夹具通过，覆盖原始 FDE、配对 FDE、动作行号、小格与留存、拒绝与登记顺序、冻结核字节。dev34 同输入比较的范围见阶段报告；启动器在进入种子循环之前核对夹具与比较器回执、输入绑定及两项 pass。六组以组级回执取证，未将其说成每条负例都在真实规模 joint 上发生。[C03][C04][C07][C09][C10] |
| 场景支持与合并分母 | 三颗均过闸。端点检查器要求每颗场景标识有序一致、无重复、折分摘要相同，并核对种子产物和 joint 清单绑定。服务器检查器以过闸种子数作分母，对两个 FDE 合并点值逐行核等；点值单位为 mm，支持数为 5,858 个不同场景。原始回执返回两行通过与清单差异 0。这里核对了算法与回执，未在本机取回三个种子点值另算。[C01][C02][C11] |
| 内存与访问边界 | 核末 VmRSS 为 3.833、3.830、3.838 GiB，均有读数且低于 12 GiB。按 wait4 的 KiB 除以 2²⁰ 复算，三个种子及合并的外部峰值依次为 9.529、9.645、9.657、9.349 GiB。启动器对每颗核验合成访问身份、一次合成扫描及三个真实提供器计数为零。CL887 特许的独立构造夹具与种子读取进程分属不同进程。[C02][C07][C09][C11][C12] |
| 磁盘条件 | CL888 授权 A 在进程内将 70 GB 保留量改为 20 GB。四次阶段容量回执通过。joint 启动前余量为 54,843,830,272 字节，逻辑用量 8,182,284,611 字节、分配用量 8,200,237,056 字节；这些是合并前读数。启动器在写终态前核验两种用量均低于 10 GB，并将当时的实测值写入 CONTROL_RECEIPT.json 的 cl888_final_capacity。终态报告和 5908 回读均未列出这个终值与终态余量。补报原有回执的起止余量和终态两种用量即可。正式运行的磁盘条件按其自身生效裁定与当时现场值核对。[C01][C02][C06][C07][C10] |
| 分支与论文边界 | 完整规模观察的是三颗过闸分支；零、一、两颗过闸及正式提供器均未在本轮整链运行。部分残差没有实测值，按报告保留未测状态。成功支持在合成真值上从三颗到合并并产生登记格式的结果；合成结果对 WOMD 预测收益没有证据权重。[C01][C02][C09] |

阅读范围包括 CL886 的一次结案要求、CL887 提供器边界、CL888 磁盘特批与收尾要求、CL889/893 无标签输入范围、r5 验收表、CL893 阶段及终态报告、两份本机保存的服务器回执，以及启动器与端点核验的相关路径。本轮未连接服务器、调取场景明细或打开访问日志。正式读取仍由负责人另行裁定；共享日志写入次序沿用负责人协调规则。[C01][C02][C03][C05][C06][C07][C09][C10][C11][C12]

```claims
C01 | sha | cl436_womd_reader_implementation/s12/records/REPORT_CL893_A_ON_241_FINAL.md | 383ab8b4ceeb1285d1213538d8aad6955d6eab8b737e945acda5b246a7f89c72
C02 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5908_10.4.42.241/stdout.txt | 475322b1c1c53f4315106a0526efb75b726552823739594c5b61e29d483bb3ae
C03 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5606_10.4.42.241/stdout.txt | 4a3e1463f0a579e895a4f7d5f662a75f9c7be95094eb2b6cc81f872584ba2a5c
C04 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/check_r5_cases.py | 44b43c004de6e2680c6fae14f99910b9876247ec9ac5aee52586328ae0da4a0a
C05 | sha | cl886_keyan2_release_a_on_241/RELEASE_CL886_A_ON_241_b.md | 16b91955e0393aa2675c6ec12c95a3c8031d71bd98e776ce194d6334553763ee
C06 | sha | cl888_keyan2_supplement_a_disk_override/SUPPLEMENT_CL888_A_DISK_OVERRIDE.md | 964f2e796a95dc83dc0923ebbdc9c4075022231632718729708ca70f20876836
C07 | sha | cl436_womd_reader_implementation/s12/records/cl889_a_241/attempt02/launch_a_cl893.py | c79faf79a16c0623a428af9dfc2f1ef724fc06c2d48bc6ed7ae71e93757e1563
C08 | sha | cl893_keyan2_supplement_inventory_inputs/SUPPLEMENT_CL893_INVENTORY_INPUTS.md | 12b878031860244bfca57714bcf7a3c81f1516142908dd2d374d004e6611b127
C09 | sha | cl436_womd_reader_implementation/s12/records/cl879_merged_amendment/SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1
C10 | sha | cl436_womd_reader_implementation/s12/records/REPORT_CL893_A_ON_241.md | 0c7feea437d150c8258dc7684b99d8fb566b5ab3d43422c413fb16c01edcde55
C11 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/check_a_endpoint_receipts.py | 12992078a968ebf8e2dc0f514cc799c326b5207a1a5cd308ef7c6fea7e6c686e
C12 | sha | cl887_keyan2_supplement_provider_boundary/SUPPLEMENT_CL887_PROVIDER_BOUNDARY.md | 600b48a93bf8427b413a9c10ac8834cc5c3439ba09193b9a123abe95d95649ba
```
