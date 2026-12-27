# CL1316 独立复核｜118 用本组两盘解决，241 并行准备正式读取
Tier 1 - 对进度和依赖的误判会推迟第二、第三模型读数。本复核只比较现有证据和可选方案。
Action: none

**撤回协调实验室的建议。** 118 两盘合计空间能覆盖余下生产，障碍在运行中固定的逐盘分配。负责人无权要求其他同学迁移。只考虑本组空间，下面没有签发迁移、删除、重启或正式读取。本轮仍无新增正式效应值。[C01] 7、15、22–28，[C39] 25–55，[C35] 5–23

## 118 的两种现场状态

12/17 台北。18:44 的核算正确，但 20:12 已明显变化。06 两路共 5,727 / 5,858 窗、3,212,832 / 3,299,254 动作，未见 06 退出。20:07 累计及区间速度外推，约 20:21 完算，另计回读。07 以实际换颗检查为准。每窗按动作数乘 5,845 B、向上取整至 4,096 B，每盘计一次已写块，整批预算另含 512,000,000 B。下表为第一盘预计缺口和第二盘整批净空间，十进制 GB。[C06] 9–19，[C03] 5–13，[C07] 11–26，[C39] 25–55

| 台北时间 | 第一盘距 07 起步 | 第一盘距整批预算 | 第二盘预算后可用 |
|---|---:|---:|---:|
| 18:44 [C03] 6–8 | 0.735 | 1.247 | 7.347 |
| 20:12 [C39] 53–55 | 2.423 | 2.935 | 9.897 |

**原流程仍在运行，优先保住自动接续。** MTR 端此前没有上机，依历史件算出的 0 B 是已证可释放量。现场查到 `/home/thsxw/mtr_formal_118/smoke_v1/runs/` 下 `cl829-reference-smoke-a`、`cl829-reference-smoke-b` 各 15 个普通文件，各实占 1,830,940,672 B。两份均为复现实验依据，A 还作为 C 的历史恢复来源。保留价值与必须占用原盘是两个问题。[C08] 1–7，[C09] 3–12，[C39] 36–51

建议由 MTR 原端立即查活跃依赖、原位保留要求及迁移权限。可迁时整份移至同机第二盘本组私有新目录，逐件核副本、权限、原路径映射与可恢复性，确认后才释放对应源盘空间，复查两盘。按同等占盘估算，迁两份后分别仍可多容纳约 0.726、6.235 GB。实占会变，已足即止。不能确认就保留原件。上轮仅准释放另一份 tar 的决定不涵盖这里。切勿修改在跑票据、原始记录或其他用户数据。[C10] 3–6，[C35] 21–23，[C39] 36–55

**若 07 已停，先核退出，再决定是否需要迁存。** 原程序在模型加载和逐窗历史读取前核盘。核清 06 两路生产及独立回读均成功，07 两路都止于容量且没有动作产物、08 未开时，建议复用验收合格的 06 和 B2，只为 07、08 办一次接续。若已有部分写入或原因不明，保留原号与原件，按实际边界处理。不得把目录存在当成预测已执行，也不能从未见窗口反推零访问。[C11] 36–40、118–139、161–186，[C12] 73–90，[C13] 64–79、107–117，[C17] 12、24–30

- 新接续可按实际盘面重算整窗放置。示例为 07、08 各把约 2 GB 计划写入从第一盘分到第二盘，两盘按 20:12 估分别多约 1.065、5.897 GB，不迁旧件。实际按可达整窗数、配额、保留量和开销重算。保持动作、顺序、分卡、精度、构建、权重、原生 60 帧与六路对数分数，不触动已完成数据。[C39] 53–55，[C14] 17–69，[C12] 40–69
- **同一次解决生产与转运。** 旧入口只支持全三颗、前两颗或末颗。下游 B3 还写死原执行号、整批退出 0、无 STOP、全三颗完成凭据和分盘摘要。若发生中断，应将原 06 的三项真实成功退出、旧批失败记录、新 07/08 的真实身份、各自分配和回读串在一起。原端只复核这些变更，不伪造旧批成功、不全量重跑。B1/B2 全收后再按原范围做 B3/B4，私表、切源和评分单列。三颗若自然通过，跳过全部接续改动。[C13] 80–111、132–146，[C14] 28–32，[C15] 21–52、66–88，[C16] 48–74，[C18] 11–25

## 让另外两条线在 118 处理期间继续

**Wayformer WOMD。** 83 个摘要核对相符，原 76 件中 7 件只供审查，运行布局为原 69 件加 7 件新实现，外部引导单列。上轮 76 和本轮运行 76 内容不同。按现有清单和差异即可说明，不必再做整套静审。父端实际实现已补，仍未部署验收或正式读取。[C03] 2–4，[C19] 3–25，[C20] 35–37、50–55、77–83，[C38] 1–76，[C37] 1–5、20

现在核实不依赖 O 的原端身份、运行目录、资源与隔离。运行时才能产生的退出记录留在各阶段验收。O 完成后按既有申请把三读冻结与首读一起送审、分项生效。授权后单遍核 5,867 候选、9 个例外与 5,858 窗。原生减 CV 配对带上端严格小于零才过门，至少两颗通过才合并。描述性 FDE 沿用 ADE 所选动作。正文八项同支持分解，校准、输出修正和换对象分别报告。[C21] 124–195、221–270，[C22] 106–125，[C23] 2–7，[C24] 11–35，[C34] 17–19

**241 与 AutoBot。** 18:28 原回执为 06 C 已提交 4,035 窗、2,204,773 动作，累计速度推至 12/19 09:52 纯计算完成。18:29 仅见 1002362。验收、退出和实际放卡后，双方就绪且 Wayformer 只差 O 时先 O，回读即交 HP07。仅 O 就绪按真实空档算完整成本。HP07 就绪而首读另有实质阻塞时 HP07 先行。不把 11 分钟净前向当完整占用。用原调度和程序检查，不要求负责人向实验室取得排他保证。[C36] 1–14，[C29] 1–10，[C03] 19–20，[C25] 66–85、113–119、132–148，[C35] 25–39

HP07 的 H 未开。18:29 主存扣已知并发项后约 39.80 GB 可用于其他峰值。原端先把未计入的模型、解包、通信和并发分清，沿已有隔离方式落实无写者及有效限额，错开 CPU 读取峰值。连续条件不足要指出具体冲突和依据。三颗 CPU 全过再交权重，不为试探资源开件。无标签结果只约束摆放引起的点值变化。[C27] 5–19、33–42，[C26] 34–44、77–94，[C03] 20，[C28] 22–26

**139。** 17:34–18:27 的 17,151 动作除以 3,212.55 秒为 5.339 动作/秒。该段每窗 591.4，已完成部分平均 584.3，全任务平均 537.9。前两者接近，不能把动作吞吐下降归结为窗口动作变多。按原并发假设独立算得六成时早 25.70 小时、四成半时晚 12.55 小时，等比例情景平衡点约 49%。实际并发保留率未知，按原批顺排 07、08，不等 06，不开 08 试速。下一次沿原进度取相同时间段本进程和设备数据，有可处理原因再改。[C30] 1–12，[C31] 11–29，[C32] 9–23，[C03] 15–18

## 论文边界和复核范围

AutoBot 留出 S−N6 为 +3.794 mm，两条带下限均大于零、均覆盖 Δ＝3.185 mm。WOMD 为 +1.209 mm，带含零。两边都不能推到五模型，也不能把留出的点值超过 Δ 写成区间已与 Δ 分开。优先取最早可正式读取的第二、第三模型，负值、未定和缺格均照报。[C33] 51–55，[C01] 7–19、53–55

本机总报、包、134 行索引、56 项引用和 83 件布局摘要已核。另查启动、分盘、转运、读取和授权原件。台北 20:07–20:08，142 见 epoch 20、batch 6761，即第 21 轮。241、139、243、133 两次 SSH 超时，不能据此推断任务已停。无更新时沿用上列本机时点。未读取真值、标签、模型、封存内容或真实窗口，不改作业，不联系其他会话，未重验云端。[C02] 1–135，[C05][C03] 1–4，[C04]

本机复算用 T5 下 `python -B cl_mainline_review_1316_20261217/recheck.py`，20:12 追加盘面算式见 [OBS_118_2012.txt](OBS_118_2012.txt)。CL635，research-core 2c40ce9e…、research-analysis c1a08d44…，v6。记录仅供本次复核。[C04][C39] 25–55，[C01] 5

---

```claims
C01 | sha | T5\cl1316_keyan10\SUMMARY_CL1316_r2.md | 83dc1706ab028fa70a06602b911534504f4f45b5452c7d8568e66e870b93c038
C02 | sha | T5\cl_mainline_review_1316_20261217\OBS_CL1316.txt | e04ff7749ca130972744d570b5de200de6664b286881c900d04150d2cd6d347d
C03 | sha | T5\cl_mainline_review_1316_20261217\CALC_CL1316.txt | fa3b8d05dd51f2f68d0e3b654249c9d76d2fac19c93130c881fbf01966ad3a3d
C04 | sha | T5\cl_mainline_review_1316_20261217\recheck.py | e5a4caac7fa66a20926ebbc760f4a40af1f8eba065225daa306c287def1445d4
C05 | sha | T5\cl_mainline_review_1316_20261217\RETRY_CL1316.txt | 579244683d6686a9c95e72f57e2129e17ba2189d3a24789e0131d9aea5d5637a
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1316_c05_02 | a75d4d6d0e17d8e3e24c1f1150757d9af124a561f0b0d3950711f4c0ad149753
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1316_dense\CAPACITY_CL1316_DENSE_r2.md | 0c72343947db2a8a13a939034826f54e55269d73d25a236de37dc62da9d0da77
C08 | sha | T5\cl1316_keyan10\work\mt118.txt | 98bcda5f81fd54e4dd3232df9f3481991fd46c2957bf629d22c56c85f4dba1fe
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\REFERENCE_SMOKE_PLAN_CL829_118.md | 1c81c4d35a812f30a9bb2c3c7b36b7788c5bc895913be3a0eedb21fd089b328f
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\OWNER_COPY_SCOPE.txt | 19916caba89aaf5f0b6180c4d825492ac9a75e2ada169e42cc7336b9e167c53d
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\control.py | b916b20cc4ea3081c828b5d3d6d58d5fd2d83413ba14d12e82bb50af49368a3e
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\cl1306_keyan10\dense\b12.py | 77782cd9c89bc153ab6e7001336997184daa9f86c966315fb1a6b7dc45992411
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\boot.py | fb49f14c84153a04b06906e67c94ed550ae15a5130ff0131941187748aac32d5
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\cl1306_keyan10\dense\storage.py | 6e2fa831e03899bc2ac5ee53cb49c222f12d961cf3cc83685a300a9f6cd536c8
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1315_dense\bridge\origin.py | 2873e3a08ccb307328e2b990359eb58d81da197db349fa3c692d9153d8d01cdc
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1315_dense\bridge\transfer.py | b795514636adff81a49ae1cb478c046c1e1bda73a4bd842a3b13155de799a88f
C17 | sha | T5\cl1307_keyan10\REQUEST_NEXT_CL1307_r2.md | ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec
C18 | sha | T5\cl1312_keyan10\OWNER_WF_DT_CL1312.txt | 5d814a79caf8016eb0d25ddb7909fde2f6a2c4fc99c5cef6c38f3b104d4b014b
C19 | sha | T5\cl1316_keyan10\work\layout16.py | de5dafc8b51b444f4c8c994b9ffc67bac65f1494a22f02fc15e5062eca295d38
C20 | sha | T5\cl1316_keyan10\wf\LAYOUT.tsv | b5978e57804682fe8ac268ae8d6d4b293501f5bcca6d1b6387ad2c3791e1779d
C21 | sha | T5\cl1316_wf_main\supervisor.py | 08c9097ea852528709ceee7a5db224bcfd5120a5017a8a7fab400047e872a7f0
C22 | sha | T5\cl1316_keyan10\wf\output.py | c872efe1f891842742a557fccac8f83fe975c91adbf977297f0471d0d0f2d500
C23 | sha | T5\cl1316_wf_main\ADMISSION.txt | a5614d0dda008ff58569d064852d341a3896bf164d867516163f9633f9d785b7
C24 | sha | T5\cl1315_keyan10\REQUEST_WF_CL1315_r2.md | 257401b2a6a4c477f7d6653f986a06ec34686d1eac9d9071d3020970c2f78684
C25 | sha | T5\cl1314_wfo\entry\run.py | 2eaaa4be5a9297ace8673b8af71a9c81970dac4e630591d0349d578ad3b06310
C26 | sha | T5\cl1313_hp_origin\operator_inputs.py | f6c2dcc1f3bb6fdcac564b5caaeafefbd7b0a4d6e362445282d53f9f3dba05e7
C27 | sha | T5\cl1316_hp_origin\STATUS_CL1316.md | 17cc5e36d2d48e8c18c384d038f5e086b0d30f8d845eafe326480836c413aaf8
C28 | sha | T5\cl1307_keyan10\REQUEST_HP_CL1307.md | 12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672
C29 | sha | T5\cl1316_wf_main\records\site.txt | 01f7e8b894517ecfd835ea60a73986e62e3d78c17f5b043c10844d229e2c2388
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1316_mt\records\interval.txt | 1e6d169139c295c42a51a244f5d5a06047f8f92e169fc79d27a1e612c019f3f3
C31 | sha | T5\cl1312_keyan10\mt\compare.py | d4e258cafecd4eca33ddc0d07438cebb11f20a75b4da295060d3d9e2bc9672a0
C32 | sha | T5\cl1311_keyan10\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C33 | sha | T5\cl_mainline_board_20261215\MAINLINE_BOARD_20261215_r2.md | c3e166f65a6f26a6ad73b55e95e1f0c5dfce6b8f64927e8f6177abe5d14defed
C34 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C35 | sha | T5\cl_mainline_next_after1315_20261217\NEXT_KEYAN10_AFTER_CL1315_r3.md | 4beef19cd963e7143df066746afe76fb41d43602fda7c0d788a8b0c252592148
C36 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9659_10.4.42.241\stdout.txt | 48cfa9b3dc983e35b7825bd6dacb190e9a0841d29f66717b5de62bce53787787
C37 | sha | T5\cl1316_keyan10\work\rv16b.txt | 6964dc1826bb83a060a43802a00ca5c8f9f2e9c95a1dac7c6c381b032c47a9c6
C38 | sha | T5\cl1315_keyan10\wf2\READS.tsv | 9787b49800905fb8175a39717609744f3d5a73c9c359151371d6a8a9d9ef7712
C39 | sha | T5\cl_mainline_review_1316_20261217\OBS_118_2012.txt | 98d07acd6f44a6c04fc3724d75ad6f69cac74393b59d3ae175a3b7b5d0ae73d6
```
