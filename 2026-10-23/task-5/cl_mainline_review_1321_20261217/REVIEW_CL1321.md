# CL1321 独立复核｜118 中断恢复与 Lab Drive 分工

Tier 2 - 仅作复核及恢复建议。中断涉及原批次、读取计次与源文件位置，不能直接重发。台北时间 2026-12-17，118 最后观察至 23:40:17。[C101] 67–81，[C124] 1–14，[C118] 1
Action: none

**07 已停。建议先用第二块 NVMe 承接 07 缺窗，同时用私人 Lab Drive 为 08 腾出本地空间。** 241 的 Wayformer 和 AutoBot 不等 118。主表仍没有新增正式收益数字。以下建议不签发运行、迁移或读取许可。[C114] 6–19，[C123] 14–21，[C073] 17–24、38–44

## 一、用最新证据替换过期排程

- CL1321 在 23:20:30 报告 2,837 窗和第一盘整批缺 9.541 GB，符合当时原件。23:33:15.780878，07 路 1 触发 STOP。另一进程约一秒后退出，双路和外层均为 1。原 06 三退出为 0，07 总回读及 08 两路未见派生。原 12/18 08:09 交接可查恢复状态，原中午传完的估计已失效。[C005] 6–31，[C019] 1–5，[C101] 51–80，[C102] 7–12，[C118] 1
- 原端随后生成的脱敏栈定位到路 1 的容量与 inode 联合检查。先前 23:33:08 第一盘可用 28.230 GB，空闲 inode 超 2.26 亿，下一窗要求 30 GB 加 15,407,420 B。**推断**空间不足是首因。路 0 的中断位置与观察到 STOP 相符。这里没有把联合检查说成单独的磁盘错误码。[C114] 7–19，[C101] 27–31，[C032] 32–40、93、129–137
- 我用 06 同卡顺序对照 07 两路放置记录。1,580 与 1,469 条均无错位。原端补证 3,049 个已记窗口无缺件、错长或重复，全量内容与环境连续性仍待验。候选可保留 1,778,203 动作，待补 2,809 窗、1,521,051 动作。不能直接按全局第 3,050 窗往下跑。[C102] 1–12，[C114] 10–19，[C125] 1–7
- **两个边界窗均须计入恢复范围。** 路 0 下一窗全局零基序号 3151，存在未登记残件，7,756,315 B 对应完整长度 7,797,230 B，差 40,915 B。隔离留原件，整窗重算。路 1 下一窗 2933 在申请空间时失败，代码在此之前已经读取历史输入。恢复时明确这两窗的再次访问，不按从未读取处理。其余保留窗不重复前向。[C114] 8–19，[C077] 81–100，[C078] 104–119，[C123] 22

## 二、Lab Drive 怎样用最快

**建议按数据用途分开。** 23:40:17 第一、二盘可用 27.557、33.411 GB，私人 Lab Drive 挂载可见 16.193 TB，文件系统为 fuse.sshfs，报告可用 inode 为 0。这个 0 不能据以判断云端已满。原程序要求两个绑定根、正 inode 及逐窗独占创建、文件和目录同步、同件回读。原样换路径过不了当前条件。已用的 B3 通道检查挂载与字节容量，不能证明 B1 逐窗写入适配。[C124] 1–14，[C033] 85–102、124–145，[C032] 118–137，[C078] 98–127，[C111] 9–19

| 建议顺序 | 具体处理 | 依据 |
|---|---|---|
| 1　恢复 07 | 原双卡、权重、构建、精度、每卡顺序和逐动作定义不变。单独核重启对随机状态及结果的影响。原两盘已提交内容留原位，第一盘仅作只读来源。新增产物、清单、日志及临时文件全部进第二盘新目录。原程序两盘都检查，须在恢复方案里明确只读源盘与写入盘的范围。若站点仍要求源盘也达 30 GB，先补足该条件。 | [C077] 33–68，[C032] 32–40、118–144，[C107] 24–28 |
| 2　同步给 08 腾盘 | 私人 Lab Drive 先接本组已结项且允许迁出的旧演练、测试件、可恢复副本。按实际依赖一起归档，核对摘要及恢复映射后才释放。不要再把第一盘旧件搬去占第二盘。四个候选目录合计 7.231 GB，仅为理论上限，已迁入的 ref 等仍须核范围。 | [C124] 5–12，[C070] 2–11，[C120] 8–16，[C126] 1–10 |
| 3　输入留本地 | B1 每窗从第二盘历史包读入、解压并核摘要。优先保留热输入、解释器、权重在原位。允许迁的低频输入可在私人盘归档，恢复使用时按需落回本机核验。仅复制一份到云端不会释放本地空间。 | [C034] 9–16、61–71，[C077] 50–55、81–90 |
| 4　确实仍缺空间 | 建议把允许外存的完整 60 帧产物在本地按批封好，由 118 自主顺序转入新的私人隔离目录。先用非敏感小包核实回读与中断处置，传输及核验成功后再按获准范围释放。若 60 帧需离开 118 或改为从归档读取，把保存位置、恢复读取、后续来源核验合并裁定。原要求未变之前，保留本地 60 帧。B3 只转指定 30 帧，训练私表另走原通道。 | [C037] 1–5，[C079] 40，[C105] 66–95，[C108] 5–14 |

**可复算的空间与时间。** 十进制 GB，每窗按 4,096 B 取整。以下均假设其余写入不变，不折抵未释放的文件。[C079] 11–24，[C123] 14–22，[C124] 5–12

| 条件推算 | 结果 | 依据 |
|---|---|---|
| 沿用原分盘 | 第一盘仅补 07 还差 6.393 GB，未计辅助空间。含 08 和每盘 0.512 GB 后，第一盘差 15.853 GB，第二盘多 2.605 GB。 | [C123] 15–18 |
| 07 缺窗只新增到第二盘 | 需 8.896 GB。保留 15 GB 和 0.512 GB 后还多 9.002 GB。按较慢一路 772,240 动作及历史 76.84 动作/秒，恢复启动后净算约 2 小时 48 分，另计接入及全读。 | [C102] 5–6，[C019] 5，[C123] 15–21 |
| 08 也只用第二盘 | 另需 19.296 GB，按同一份辅助空间需再腾 10.294 GB。四个目录即使全部可迁仍差约 3.063 GB。第一盘若回升到允许写入状态，可按实测重新分配 08。 | [C123] 15–20，[C124] 5–12 |

**一次处理恢复与转运。** 旧启动器要求新根或早先的完整双颗收货，B3 源端又要求原批外层退出 0、无 STOP、原根与完整三颗凭据。单改生产就会在转运时再卡住。建议一并说明 06 和 B2 a02 沿用、07 已记整窗校验与缺窗续算、08 新落点、原失败与新收货的对应关系，按需更新 B3 至 B5 对来源的认定。仍以每颗 5,858 窗、3,299,254 动作无缺重、逐窗摘要与独立回读合格为准。禁止把原失败改写为成功。三颗未齐不发 B3。[C033] 80–111，[C105] 21–60、66–88，[C106] 49–85，[C078] 120–127，[C037] 2–5，[C118] 1

## 三、其他主线继续并行

- **241 接卡。** 23:07 回执的 MTR 06 为 4,287 窗。以累计或近 200 窗速率再加两小时，预计 12/19 05:36–09:43 有交接机会。实际验收放卡后，若两边均就绪且 Wayformer 只差 O 及最终签署，先跑 O，收齐即交 HP07，冻结与首读合送，不占卡等审批。若 Wayformer 另有阻塞且 HP07 已齐就先接 HP07。139 的 07 为 1,501 窗，预计 12/20 完算，验收后接 08。本节沿回执，未复连两机。[C007] 5–20，[C073] 18–20、42–44
- **HP07。** 原端选用了逐件字节核验变更。核对两次决定、15 个文本变更和独立封包，51 个成员、10 个模块与 11 项引用匹配。第 15 行辅助脚本旧摘要确实仅 63 位。直接从原件取摘要刷新资源核算，报实际内存峰值、额度和连续接卡条件，排写不重复审。H 尚未开启，配对不产生正式收益或 Q6 权限。[C009] 1–13，[C044] 1–4，[C085] 41–82，[C084] 11–16，[C123] 8–11，[C073] 19、38–44
- **DenseTNT 正控。** 原 K6 25 件摘要一致，未见实测。首组计时包括绑定与三颗缓存，拟按 133.5 倍首组秒数向上取整再加 7,200 秒。48 小时预算对应理论首组上限约 20 分 40 秒，另受有效期与实际耗时约束。该代理可能重复放大一次性开销。建议首组同次分记准备和净计算，只作预算解释，按原裁定使用首组，避免重跑。此项不挡恢复和 B3。[C051] 123–147，[C052] 24–26、79–105，[C123] 5、13，[C073] 46–52

## 四、五模型分解能否真正出表

我以虚构标量核对 9 种正负组合及 8 条表路各 8 种过门组合，同时核补充量缺失分支。净多改善加净少损失等于 W2，逐窗较优基线下 R＝W2−h_N。补充量缺失时保留 W2。本项只验证算术与制表条件，不代替实际读数。建议将分解留在原读数同一次计算内，不单独排实验。[C055] 8–58，[C056] 26–81，[C122] 1–8、79–116，[C123] 1–12

| 路径 | 独立核对结果 |
|---|---|
| Wayformer WOMD | 代码在核心保存后将补表写入受限输出，未见 O 收货或正式首读。[C020] 1–6，[C057] 125–141，[C073] 18 |
| DenseTNT、NDPNet WOMD | T1 候选代码已接入 side21。DenseTNT 调用方传第六参数，仍需实际接收端接收，NDPNet 也未证实最终收表。[C080] 370–377，[C063] 75–86，[C073] 59 |
| AutoBot 两域 | WOMD 有历史表汇总函数，留出有在主结果封存、供体核对后同次补算的 Q6 差异文件。未见正式补算。[C082] 13–43，[C081] 3–15，[C073] 21、60 |
| MTR WOMD、Wayformer 与 MTR nuPlan | 目前只见适配函数，正式向量调用与终收未查到。核查范围为 CL1321 清单、候选及总报。不要据此写成五模型已读出。[C066] 54–63，[C073] 61，[C123] 1–7 |

范围与复核记录。复核本机索引 318 项、总报 72 项来源和本机包 28 件。118 只读查看作业状态、放置记录汇总、目录大小及容量。故障栈取原端脱敏回执。未访问真值、标签、私表或逐窗模型输出，未重新核对云端，未迁移文件、修改任务或联系其他会话。文末 T5 指 D 盘 Codex 下 2026-10-23 的 task-5 目录。[C123] 1–12，[C101] 49–81，[C102] 1–17，[C114] 6–19，[C124] 1–14

---

```claims
C005 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1321_c05_02 | ebbd97114f923cd392209882600e08d082eb9551aa52aae51811299c82586d31
C007 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1321_mt\records\interval.txt | 0cf9963922c177e4f925670cd762bc2ad1b537f3daf5266fb57069d5e0a4170a
C009 | sha | T5\cl1321_keyan10\OWNER_HP_BYTES_CL1321.txt | 2441bfab72f3310e7d4eb49bbd8389ba9a1da5480fcc4012ddb945bde0c09d1c
C019 | sha | T5\cl1321_keyan10\work\timing21.txt | 6934221a658b31933f38b6d9f114287daeff3487fb1757167313fecdd6572a84
C020 | sha | T5\cl1321_wf_main\WF21_WIRE.txt | 95cab9fa880ecf328cb7158acb9a6f41ac6411913da0e111625069b7584de54c
C032 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\control.py | b916b20cc4ea3081c828b5d3d6d58d5fd2d83413ba14d12e82bb50af49368a3e
C033 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\boot.py | fb49f14c84153a04b06906e67c94ed550ae15a5130ff0131941187748aac32d5
C034 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\site118.py | d1148dc6e74a44a1062eff644ab3c0d8bfdb5a37e2267d892dce3892d4838499
C037 | sha | T5\cl1319_keyan10\B3_PLAN.txt | 6be6c02de0f3e1036f3feb5e1c33168160f970cfb282dbb38a8788261e91c988
C044 | sha | T5\cl1321_keyan10\work\hp_selected.txt | 1bebbf7d344a69fa2b199abd255da83e8d75933669a20a293b01999d6f74b472
C051 | sha | T5\cl1319_keyan10\k6r3\series19.py | 3414480367a108bb27e4ff2c5111b0ac9a81e6e6c9fd1a5dde1409acb3334bdd
C052 | sha | T5\cl1321_keyan10\candidate\e9\budget21_r2.py | 364b61a3bc44ca8186e2fb4cf1555417e452d12cb32e66491fdcc4831843cf10
C055 | sha | T5\cl1321_keyan10\candidate\t1\tables21.py | 385bcae506d5f0a514497d125aa2468da15040a17acbd6963615f1a7209c40b0
C056 | sha | T5\cl1321_keyan10\candidate\common\gain20.py | 2b84beab945280e86ba43eeab7e0c051d056b3ce8ff756f727d259a810d5950a
C057 | sha | T5\cl1321_keyan10\candidate\wf\output.py | b751679c2d5ff1103c8806f0f44b38723061ddbec10ea46a3d017c963985d7a0
C063 | sha | T5\cl1321_keyan10\candidate\t1\link18.py | f55427cad701e7d9a90b786d3ebefd15a17af8a20967bd8c204acea330ab1c48
C066 | sha | T5\cl1321_keyan10\candidate\future\tables21.py | e4e8cb17fb5a8d71e780cda9510c037843bf01083eefa9718818cf4fa01d0076
C070 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cl1320_release\RECEIPT_CL1320_MTR118.txt | acf33d92dbde725cb552b39e0f5b758ca4115ff8bd35d0dd22a66b7d55bf8284
C073 | sha | T5\cl1321_keyan10\SUMMARY_CL1321_r2.md | 917dcf405f93924d9a480b1370c2211642fbef3fd807907fbf7f6c20cfca5a11
C077 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\cl1306_keyan10\dense\b12.py | 77782cd9c89bc153ab6e7001336997184daa9f86c966315fb1a6b7dc45992411
C078 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\cl1306_keyan10\dense\storage.py | 6e2fa831e03899bc2ac5ee53cb49c222f12d961cf3cc83685a300a9f6cd536c8
C079 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1316_dense\CAPACITY_CL1316_DENSE_r2.md | 0c72343947db2a8a13a939034826f54e55269d73d25a236de37dc62da9d0da77
C080 | sha | T5\cl1321_keyan10\candidate\t1\main.py | bf2364f88651971146469d482c16f7f8fc3d7d2ce5380f529a39712c230f0893
C081 | sha | T5\cl1321_keyan10\candidate\q6\Q6_21.diff | df8c42b094270d905dfb2630e1ad819c2682be5ac6862b2952d3737e705a2528
C082 | sha | T5\cl1321_keyan10\candidate\arm\arm20.py | 95d10e3864fa365003d22150c5adaea0a83b5abf5b522b36d9dc663ce2cf82a7
C084 | sha | T5\cl1321_hp_origin\bytes_delta\resource_input.py | d409ebaa31705e75b73591a272e973ef9a7f9b6b2dbbc6e50fae978054233792
C085 | sha | T5\cl1321_hp_origin\bytes_delta\guest\cl1307_hp_heldout\sources.py | b9346cc0ec2c1b1056247c4265548a54e41057a31200dea7ac38173e17620b5a
C101 | sha | T5\cl_mainline_review_1321_20261217\OBS_118_STOP.txt | 771cb5179303a31aa522f4cf9fb9078e02949a1365973f64f2edc6c023e06c57
C102 | sha | T5\cl_mainline_review_1321_20261217\OBS_118_PREFIX.txt | 70ec84c5b61fb997f2044bf8555b77e4a2322b3ac7f3b854fbacb22c3df4095e
C105 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\AB\bridge\origin.py | 2873e3a08ccb307328e2b990359eb58d81da197db349fa3c692d9153d8d01cdc
C106 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\AB\bridge\transfer.py | b795514636adff81a49ae1cb478c046c1e1bda73a4bd842a3b13155de799a88f
C107 | sha | T5\cl1307_keyan10\REQUEST_NEXT_CL1307_r2.md | ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec
C108 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_118\DECISIONS.txt | 0a518eee7b43fb6cb351eba25ac4d0b1c415a37825dba0081837bc84bc0d082d
C111 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\AB\vault.py | 77861ee14def26a0a3111f4598248f4af94592f70d7134edeecebd1ed23f56e1
C114 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1322_break01 | 09b39975a96b20933b4135a204809f4e02cfd836933297a9c50fe8ccd3a1e593
C118 | sha | T5\cl1322_keyan10\OWNER_BREAK07.txt | fcf16a25fe924ee1960b4fcee0bd0cf400ac5003379d36f53496f15351de9527
C120 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1322_ref01 | 981aa3ff5c9bd34ef75ad1d4cd4dceed68a32fe45277354465598086cc3f8e22
C122 | sha | T5\cl_mainline_review_1321_20261217\check_1321.py | 1b0af948c77b1a2f6647537ff4c814e84072ef77d400d6b57b23853fca9529cd
C123 | sha | T5\cl_mainline_review_1321_20261217\CHECK_1321.txt | 99b683b9f6a4c5e83c42bc95fc0dfee98b4c673acc10b6bcce1819122fbbe377
C124 | sha | T5\cl_mainline_review_1321_20261217\OBS_118_FOUR.txt | 769b84a3aa897017c51992abe60a047ad4b04f3700140b510e7ceb380869da94
C125 | sha | T5\cl1322_keyan10\work\boundary.txt | c214787febd06e5a63348f66d516ae6f8381d5d61d9faa36b4570024628b5a08
C126 | sha | T5\cl1322_keyan10\work\mtr22.txt | 1c142340e6e0f309d6ba1ae3eafdcfaaed7c444d30919d17ad6f4d4bd4b61df2
```
