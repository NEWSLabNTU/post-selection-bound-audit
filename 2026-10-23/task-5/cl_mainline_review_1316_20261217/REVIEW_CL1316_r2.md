# CL1316 独立复核及 CL1317 迁移核对｜DenseTNT 与 Wayformer 并行出数
Tier 1 - 把生产回执误当成科学结果会误写论文。本复核只作证据核对和建议。
Action: none

**118 的空间问题已在本组内部解决，停止腾盘，不再向实验室申请空间。** 本轮新增正式效应值仍为零。重点转回 DenseTNT 的三颗生产、回读和转运，以及 Wayformer 的现场准备。AutoBot 多对象留出并行准备，不用等两模型评分。[C01] 7、12–16，[C40] 3，[C42] 20–37，[C45] 9–32

## 118 实际交接

**12 月 17 日 20:22:41，118 的 DenseTNT B1 已从 06 自动接续 07。** 06 两路各 2,929 窗、1,649,627 动作，共 5,858 窗、3,299,254 动作。两路生产及独立回读的退出码均为 0。回读于 20:21:47 开始，约 54 秒完成。至 20:23:07，07 两路进程 221335、221336 已分别写入 8 和 6 窗，合计 3,197 动作。未见 STOP 或 YIELD，08 尚未启动。这里确认的是自动接续和实际写入，07、08 仍待各自全量收货。[C50] 34–65、67–114，[C13] 47–79、107–112，[C11] 132–175、177–186

**推断。** 以 06 从 14:29:59 到 20:22:41 的实耗 5 小时 52 分 42 秒为单颗代理。若两颗等速且不中断，07 约 12/18 02:15、08 约 08:08 完成独立回读。若随即转运，加历史两段传输代理 14,291 秒约到 12:06，另计实际对账、B4 和主读验收。读数日期仍未查到可靠依据。三颗收齐之前就可以核对 241 接收目录和私人 Lab Drive 的有效容量。[C01] 15、28–30，[C50] 98–114，[C18] 13–27

### 空间问题怎样解决的

原 18:44 算式正确。下表是当时可用量对照，08 开始前由原程序再查实盘。每窗按动作数乘 5,845 B 后向上取整至 4,096 B。按实际可用字节加本批已记录的落盘量，再减三颗预算，每盘只算一次 512,000,000 B 附加成本。第一盘的换颗检查与整批预算相差这笔附加成本，不能用第二盘直接抵扣。下列为十进制 GB，负值为缺口。[C06] 9–19，[C07] 11–26，[C11] 29–40、118–129，[C14] 21–41、61–69

| 12/17 台北时间 | 第一盘相对 07 启动条件 | 第一盘相对整批预算 | 第二盘相对整批预算 |
|---|---:|---:|---:|
| 18:44 原报复算 [C03] 6–8 | −0.735 | −1.247 | +7.347 |
| 20:12 独立实测 [C39] 25–57 | −2.423 | −2.935 | +9.897 |
| 20:14 迁后原端复算 [C45] 9–24 | +1.222 | +0.710 | +6.235 |
| 20:16 独立实测 [C50] 1–32 | +1.237 | +0.725 | +6.234 |
| 20:23 已进入 07 [C50] 67–114 | 已通过 | +0.730 | +6.234 |

**流程判断。** 原答复的 0 B 是当时核实可释放的量。这一步把问题交给负责人协调实验室，时机过早。MTR 原端当时没有连接服务器，按历史目录性质做了判断。演练证据可以通过保留原路径映射、完整迁存来保存。以后先看本组实际占盘、在用依赖和可恢复性，能迁存就解决。确有原位限制再列条款。曾批准释放的单个 tar 不涵盖其他文件。[C08] 1–7，[C09] 3–12，[C10] 3–6，[C35] 21–23

这次负责人明确限定两个目录。原端在 20:13:34 完成迁存，保存在第二盘私有目录 `/mnt/renegade/thsxw/cl1317_mtr_private/`。源目录实占合计 3,661,881,344 B，释放前后第一盘可用量相减为 49,421,512,704 − 45,760,712,704 ＝ 3,660,800,000 B。前者是占盘量，后者是净增量。原端在释放前后核过 30 个文件和 8 个目录，退出 0。我独立核对了目录、权限和 mapping.json、release.json 两份摘要，没有逐件重读演练文件，也未做恢复测试。没有证据要求再迁。[C40] 3，[C41] 14–26，[C42] 7–37，[C43] 106–128、156–166，[C44] 138–184，[C50] 1–32

**DenseTNT 的 B3 和 B4 已获条件许可。** 06、07、08 各两路生产、一次独立回读，三颗的九份退出记录和 B2 同源环境核对通过后，按已批范围逐颗 B3 交接至 241，三颗验收完接 B4。118 留原生 60 帧，241 只收前 30 帧。不占 GPU，CPU 和存储允许就接，不等 241 的 MTR 放卡。C 私表、B5 与切源、E9 与 T1 的准备可同步完成，按真实依赖合并呈报，分别生效。B3 的私人 Lab Drive 不兼任私表通道。[C13] 64–79、104–112，[C18] 11–27，[C07] 35–41，[C01] 28–30

若日后遇到同类情况，首先保住原批的自动衔接。容量检查早于模型加载。容量失败不能推断为同一批自动可重启。B3 还核原执行号、全三颗、整批成功退出及分盘摘要。真有中断才查失败位置、逐颗保留合格证据、一次处理生产与接收的变动。无需预建恢复系统。[C12] 73–90，[C13] 80–111、132–146，[C15] 21–52、66–88，[C16] 48–74，[C17] 12、24–30

## 让另外两条线在 118 处理期间继续

**Wayformer WOMD。** 83 个摘要核对相符，原 76 件中 7 件只供审查，运行布局为原 69 件加 7 件新实现，外部引导单列。上轮 76 和本轮运行 76 内容不同。原申请第 15 行仍指定上轮的 76 件。送首读时在同一件里注明实际运行的 76 件与外部引导，沿用已审差异，不必再做整套静审。父端实际实现已补，仍未部署验收或正式读取。[C03] 2–4，[C19] 3–25，[C20] 35–37、50–55、77–83，[C38] 1–76，[C37] 1–5、20，[C24] 11–17

现在核实不依赖 O 的原端身份、运行目录、资源与隔离。运行时才能产生的退出记录留在各阶段验收。O 完成后按既有申请把三读冻结与首读一起送审、分项生效。授权后单遍核 5,867 候选、9 个例外与 5,858 窗。原生误差减 CV 误差的场景配对 95% 上界严格小于零才过门，至少两颗通过才合并。描述性 minADE6、首选 FDE、minFDE6 统一沿用 ADE 所选动作，弃权取 S0，不按 FDE 重选。正文八项取相同窗口，校准、输出修正和换对象分别报告。[C49] 16–53，[C01] 37–39，[C21] 124–195、221–270，[C22] 106–125，[C23] 2–7，[C24] 11–35，[C34] 17–19、84–98

**241 与 AutoBot。** 18:28 原回执为 06 C 已提交 4,035 窗、2,204,773 动作，累计速度推至 12/19 09:52 纯计算完成。18:29 仅见 1002362。验收、退出和实际放卡后，双方就绪且 Wayformer 只差顺序对照 WF-O 时先 O，生产和独立回读完成即交 HP07。仅 O 就绪按真实空档算完整成本。HP07 就绪而首读另有实质阻塞时 HP07 先行。O 的 11 分钟只含净前向。现在把独立于 O 的工作做完，能避免首读因排在 HP07 之后多等约 30–57 小时。用原调度和程序检查，不要求负责人向实验室取得排他保证。[C36] 1–14，[C29] 1–10，[C03] 20–21，[C25] 66–85、113–119、132–148，[C35] 25–39

HP07 的 H 未开。18:29 主存扣已知并发项后约 39.80 GB 可用于其他峰值。原端先把未计入的模型、解包、通信和并发分清，沿已有隔离方式落实无写者及有效限额，错开 CPU 读取峰值。连续条件要有真实依据。进程入口前就能排查本组调度、限额与冲突，不必等放卡后才开始。用本组调度记录、现场实测和原准入检查判断，缺什么就报什么。三颗 CPU 全过再交权重，不为试探资源开件。无标签结果只约束摆放引起的点值变化。[C48] 70–101、104–118，[C27] 5–19、33–42，[C26] 34–44、77–94，[C03] 21，[C28] 22–26

**139 上的 MTR WOMD。** 17:34–18:27 的 17,151 动作除以 3,212.55 秒为 5.339 动作/秒。该段每窗 591.4，已完成部分平均 584.3，全任务平均 537.9。前两者接近，不能把动作吞吐下降归结为窗口动作变多。按原并发假设独立算得六成时早 25.70 小时、四成半时晚 12.55 小时，等比例情景平衡点约 49%。实际并发保留率未知，07 验收后按原顺序接 08，不等 06，不开 08 试速。沿用 18:27 累计速度，07 纯计算和 08 收齐分别推至 12/20 17:48 和 12/24 19:20，这两项都受后续吞吐影响。[C01] 16，[C03] 16–19

下一次沿原进度取相同时间段本进程和设备数据，有可处理原因再改。[C30] 1–12，[C31] 11–29，[C32] 9–23，[C03] 16–19

## 论文边界和复核范围

AutoBot 留出三颗合并 S−N6 为 +3.794 mm，日级和双向聚类带均高于零、均覆盖 Δ＝3.185 mm，支持合并平均增益为正，尚不能断言超过 Δ。08 单颗两带均含零。WOMD 为 +1.209 mm，95% 带含零且上端低于本域 Δ＝3.789 mm。两域的差别不能替代跨域交互检验，也不能直接泛化到五模型。[C46] 4、8、14、20、26，[C47] 2–3

优先取最早可正式读取的第二、第三模型，负值、未定和缺格均照报。[C33] 51–55，[C01] 7–19、53–55

本机总报、包、134 行索引、56 项引用和 83 件布局摘要已核。另查启动、分盘、转运、读取和授权原件。台北 20:07–20:08，142 见 epoch 20、batch 6761，即第 21 轮。241、139、243、133 两次 SSH 超时，不能据此推断任务已停。无更新时沿用上列本机时点。未读取真值、标签、模型权重、封存内容或真实窗口，不改作业，不联系其他会话，未重验云端。[C02] 1–135，[C05][C03] 1–4，[C04]

本机复算用 T5 下 `python -B cl_mainline_review_1316_20261217/recheck.py`，[迁前盘面](OBS_118_2012.txt)与[迁后盘面](OBS_POST_CL1316.txt)附带复算式。CL635，research-core 2c40ce9e…、research-analysis c1a08d44…，v6。记录仅供本次复核。[C04][C39] 25–57，[C01] 5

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
C40 | sha | T5\cl1317_keyan10\OWNER_CL1317.txt | cef7991ffb4889f6789a54506a1fcf75ef8e0f52cea761ea9d2c67a273c97aae
C41 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cl1317_archive\remote.txt | 3c0308e4ce08bff7ac7f0d4c5596a0b872069f9af4d9ce961d27a693c15db8ca
C42 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cl1317_release\remote.txt | a4007b2db0068188a2662830ffc323dccec0a2fd8e47dcdd20758aead77f77e0
C43 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1317_archive.py | aeda52ee302b3893a97fde766e1ab7d95cf646a8233904e261ea9e6abf302591
C44 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1317_release.py | 111bce3b440a74be1b40d4d87dbec6a017b4416a1369b2b91e0ce2ddfcbc8c85
C45 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1317_c05_02 | 49bfbca09d1d55b0a8b6468e3e33a4e06c502a5ea14882a64af7eee168185b2c
C46 | sha | T5\cl1303_keyan10_mainlines\paper\BANDS.tsv | e522b4c344582e938464cf8411bb5749c98971b2d1e58f7e71d9d3c122c4551f
C47 | sha | T5\cl1303_keyan10_mainlines\paper\BOTH.tsv | 881e022f5ba664bec7ef0ea352c4ad14b5f31449bd9979cb08b0d311fb2235ae
C48 | sha | T5\cl1315_hp_origin\phase_handoff.py | 14fcb7efbe1b24baa66a1056cefb7715080e2d62a9a6a88ed864271e56e95bba
C49 | sha | T5\cl1315_keyan10\wf\descriptive.py | be56d7a2f91c4b21c4b992642c12dd5aaa6471d59507bd53c313cf924da8f167
C50 | sha | T5\cl_mainline_review_1316_20261217\OBS_POST_CL1316.txt | 3a149cfeabf09a12765838f081621d31e8f29870432e8c6c45d6f8988bdfd829
```
