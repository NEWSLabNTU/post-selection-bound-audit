# CL1322 独立复核｜118 夜间接续、Wayformer 与五模型收益分解

Tier 2 - 误判收货会重复发令或漏掉正式结果。以下只给协调建议，以原端实退和有效授权为准。[C01] 1–7，[C02] 8–24
Action: none

**本机离线时，已启动的 07 能继续生产并自动做独立全读。现有交付没有证明 118 能自主签发 08。** 02:44 是本机会话一次唤醒的时间，过早或断网均可能让双卡空等。建议把交接改成 118 原端按结果触发，本机只收通知。[C05] 17–21，[C06] 27–59，[C11] 12–22，[C12] 80–107，[C17] 31–52

## 今晚最小改动建议

1. 由 118 原端在本机离线前，把已审的校验、两条候选入口及原授权核对依据备在 **07 运行目录和 08 正式根之外**。在独立 tmux 中做一次有边界的接续。07 原进程和旧件不动，不提前创建 08 正式根、预记、读索引或出票。只复核新增衔接，不能把原脚本的静态通过当作已部署。[C02] 9–18，[C12] 89–107，[C15] 55–65、91–108，[C18] 15–26，[C19] 15–25
2. 等待真实外层结束并核验。07 两路生产、独立全读、外层全部成功，无 STOP 或 YIELD，明确取得 07 LINKED CLOSE 后才接下一颗。PENDING 也可能是退出 0，不放行。父进程消失且结果不明时只留证，不再次执行。可信签发和预记仍由原保管端完成，验权所需材料如果实际不能在 118 取得，只报缺少的具体一项。[C12] 64–107，[C13] 23–31，[C15] 10–42，[C17] 31–52
3. 放行后重核原卡、实际额度、竞争、未用号及两套容量条件，在规划前只选一路。只由原端生成一次 08 票据，复用原命令启动并留证。规划票据的发令时限仅一小时，不能睡前预开。接续器设唯一发令权，原 02:44 任务改为只查状态，不能有两个发令方。08 实退也在服务器保存。若有缺项，止于尚未消费的位置。未发令时可以等待容量变化，不反复调用规划程序。[C05] 17–21，[C11] 12–22，[C12] 32–46、80–91，[C15] 55–108
4. 上述建议只覆盖既有甲乙丙范围内的衔接。08 收货后，B3、B4 仍须核实 118 和 241 两端的实际来源与签收。已复核的是本地存储接 B3 的路径。若选私人 Lab Drive，随 08 生产并行补齐封包解密接 B3 的实际调用与差异复核。完整 60 帧留在 118 控制下，241 只接指定前 30 帧。[C01] 3–7，[C02] 19–21，[C04] 10–15，[C22] 1–8，[C23] 28–55，[C24] 107–115

## 再停风险和预案

**07 已进入有效计算，未完成验收。** 台北时间 12 月 18 日 00:24:28 双卡新增 393 窗、230,640 动作。计入待全读核准的旧前缀，合计 3,442/5,858 窗、2,008,843/3,299,254 动作。两个种子入口没有串跑，现场未见 08 新根。按两路各自剩余动作除以各自速度，取较晚一路，启动以来推至 02:47，最近 265 秒推至 02:38。两者均另计全读和退出。08 本地净算旧代理约 5 小时 54 分。[C03] 19–21，[C06] 1–24、27–59，[C08] 15–17、24，[C09] 57–75，[C10] 12–20

- **07 现在主要看第二盘。** 实余 37.912 GB，按已记整窗预计还要 7.548 GB，再扣 17 GB 运行下限和整份 0.512 GB 辅助仍多 12.853 GB。若其余写入不变，收尾时两盘约 66.866、29.853 GB，08 倾向本地整窗分盘。空间可变，不能预选。旧件仍需原位核验。第一盘已不承担 07 新产物，仍检查可读来源、挂载、inode 及容量非零。[C06] 29–40，[C08] 18–20，[C14] 100–150，[C16] 39–44、124–147、177–216，[C48] 42–64
- **08 容量两种算法之间有空档。** 第二盘独放至少 36.808333824 GB。双盘按 32、17 GB 加临时量、圆整和动作上界判。备用路径第二盘至少 24.124 GB、私人盘至少 1,093.72 GB，另加同期承诺。备用还要求用较低的 30、15 GB 加辅助量判定两盘合计确实放不下。以第一盘 31 GB、第二盘 35.5 GB 为例，三条入口都拒绝。该例为独立算例，当前快照未触发。建议在发令前用同一快照预判，空档时等条件变化或只复核差异。不要靠一次失败来试入口。[C15] 70–83、94–104，[C19] 18–24，[C20] 78–97，[C21] 68–86，[C08] 18–23，[C09] 76–88
- **运行中再停。** 已发令后禁止自动重试或临时换路径。保留已记整窗、未提交尾窗、封包及真实退出，逐路核首个失败位置。容量或链路故障按最小缺口恢复原则汇总一次申请，既有 07 新号的授权不覆盖再一次重读。身份、摘要、模型状态或数值配置冲突应先判可比性。全读失败也不能用进度代替成功。[C02] 9–14、16–23，[C12] 64–107，[C16] 141–149、177–216
- **迁存属于有效工作。** 原端回执为 1,466＋30＋39＋3＝1,538 件，释放原件约 7.445 GB。单独的第一盘回升不能全归于本组。两次迁移不叠加计功。真实读回与计数已见原端行政证据，本次未复开归档。[C25] 38–42、57–66，[C26] 16–24，[C27] 13–17、38–42，[C28] 12–16

## Wayformer 为何停在首读前

**科学上，顺序对照帮助区分槽位顺序与对象内容。排程上，等 MTR 06 验收才做该对照是既有调度决定。** v0.6 已把 O 绑进主读，P7 不含它。当前许可仅用 241 原 GPU0、原构建，运行器也核 MTR 放卡和优先级。首次及逐颗生产前要求无计算进程，结束时只允许本进程。若直接共卡，可能在已经生产后才被拒收。11 分钟只对应净前向。[C29] 33、164–166、192，[C30] 16–20，[C31] 27–46，[C32] 66–85、113–118、132–171，[C33] 106–128

00:21:48 现场看见 241 GPU0 有两个 PID，利用率 98%。06 最近进度行 4,350 窗、2,373,826 动作。最近 50 窗为 7.33 动作/秒，若持续并加两小时验收，约 12/19 07:45 有交接机会。**另一进程未必随 06 退出。** 139 同次按本机时钟观察到 07 已有 1,580 窗、917,611 动作，主机时间比本机约慢 219 秒。两机均未据此判收货。[C07] 1–15、17–34，[C08] 25

建议现在把代码、独审、受限出件和现场四项逐项核实，除必须临开机更新的证据外，把可提前解决的缺口全部交清。CL1322 未提供新增 O 实收或正式首读。不能断言只差 O。与 HP07 同时就绪且符合已批优先级时先 O，收齐即放卡，冻结与 CPU 首读合送。否则就绪的 HP07 按原规则先行。HP07 已解决读取字节核验，尚缺实际 H 和全菜单配对。不要重审排写。[C03] 13–16，[C31] 34–46，[C34] 29–34，[C35] 1–7、91–96，[C36] 1–6，[C37] 41–72，[C47] 41–82，[C49] 7–13

## 五模型收益分解落实到哪一步

**部分接入。** 净多改善与净少损失相加为同支持的 W2，事后逐窗较优对照为 R＝W2−h_N。双基线主表和这份补充表是两个层次。现有证据尚无八组合中任何一组新分解的正式收表。以下按真实代码路径分类，不能把外部入口未查到推成不存在。[C45] 26–59、109–154，[C34] 36–48，[C08] 26–31

| 组合 | 本机原件能证明的进度 |
|---|---|
| Wayformer WOMD | 候选父端取逐窗分量，核心表留存后受限补表有实际写出调用。O、甲乙和正式读数未齐。[C38] 193–210，[C39] 125–141，[C35] 1–6 |
| DenseTNT WOMD | T1 候选计算 side21，并传给最终收表函数第六参数。未见真实接收端实收。B1–B4 和正控都不能替代它。[C40] 364–377，[C41] 65–86 |
| NDPNet WOMD | 同一 T1 代码会设置 side21，最终接收端消费未查到。旧账准入问题仍独立。[C40] 370–377，[C45] 133–154，[C46] 59 |
| AutoBot WOMD、nuPlan 留出 | WOMD 有调用旧表汇总的函数，未查到已执行汇总。留出是 Q6 同次补丁，主结果封存及供体核对在前，HP07 不会产出这两项。[C42] 54–58，[C43] 3–14，[C46] 60 |
| MTR WOMD、Wayformer 和 MTR nuPlan | 找到适配函数，未查到原正式读取器实际调用。各自读取前接入，不拖住先就绪的模型。[C44] 54–63，[C46] 61，[C09] 96–103 |

复核范围。按 research-core、research-analysis 核查 124 条索引、总报与补充 63＋41 条绑定、两份本机压缩包。7 项云端摘要对照本地记录，未再次访问云端。另在选定目录 139 个 Python 文件中查调用，并核 Q6 补丁。未读标签、真值或受限内容，未部署、重签、改定时或联系其他会话。T5 为 D 盘 Codex 下 2026-10-23 的 task-5。[C08] 1–14、26–31，[C09] 1–56、96–103，[C51] 1–14，[C52] 1–18

---

```claims
C01 | sha | T5\cl1322_keyan10\OWNER_EXECUTE.txt | 59f44d8f23029c5a1b7e4dc876127e7541fbab480593bdd1fedf51b8371403cf
C02 | sha | T5\cl1322_keyan10\REQUEST_CL1322_r3.md | 62ffa66cb62323a4c1b61ae774c1c41bf997ae8ff26a8852a59a8376979a9deb
C03 | sha | T5\cl1322_keyan10\SUMMARY_CL1322.md | 085591c47758221bb9a7812bc0affd02e3f6b4aea09f52c51c5df4bf4278efd4
C04 | sha | T5\cl1322_keyan10\HANDOFF_CL1322.md | 2b3198572a75d217f5df69ebe3f7a44f98a0eb9fe27e79c336ce9a70a00cfe2b
C05 | sha | T5\cl1322_keyan10\work\start22.txt | bb5a38c4528ed786c0c5d042c11f36c815334664462bd2cbd581a0e616f7be52
C06 | sha | T5\cl_mainline_review_1322_20261218\OBS_118.txt | 5444236782a8627a39350d5af8666a1839854041f756b41db78288f9edce137f
C07 | sha | T5\cl_mainline_review_1322_20261218\OBS_241_139.txt | e4dadde0fc6ead1369b4d8e27e5855e08eb7c71c464fa20b390992e91487b2ed
C08 | sha | T5\cl_mainline_review_1322_20261218\CHECK22.txt | 83fa964fc4bd7f2abe11ecfe002841eb4bf7ef7bb1bb3f255c7dbd60c738d141
C09 | sha | T5\cl_mainline_review_1322_20261218\check22.py | 23c4e207ff2d596326f94ab82bc6da5fce9a757323fd1a8b3f83a365d0912935
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1322_ack07 | d081e3c475f53269493209d97c6cb83b1bc52b64b342442084f5301aa27ab253
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\linked22\invoke.sh | bf1db90770c9e6ccf914310193bdbb8bbc4ead3c2e338ae1555b04bb7f422449
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\linked22\package\boot.py | bd4e5aa8aa25b4786061aec3ee02e9de19de2bd81b816cd5df6bc0a7a4a19815
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\linked22\package\issue.sh | 88878c2d0d1533c37c96f61cbf62d1e6db919954735e0dda1e16b49a438064e4
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\linked22\package\link22.py | af60a941d3f2da83652c811d29b9ba07965a11ee5b8611d0f036af837cd3b2ef
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\linked22\package\admit22.py | 1700ab1a041673144f0abeac60f85ef0dcf5eb30e4f89443405d68c9cd3ee7f9
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\linked22\package\control.py | 829d593b7de8319330eb990e4cd75b268aa3935b549bb94b020154736e701676
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\batch22_r2\terminal07.sh | 3c6fdd84f10e125c02397a3c15e264365127612196df78ed1a8fe353c51b682e
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\linked22\stage.template | 552dd9f7a9e7fdf0ce0f6725f5ba65481ede50a88119318e4d4f429e2b16abe9
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\batch22_r2\stage.template | 46b8a1cb3c6122cb0081b126b795ba7904dddc6c733cb9571e2b9d8a75cdcc85
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\batch22_r2\package\full60.py | 6895e029935ce56c10524dfcc773e1be5dd676c3d3451603ceca7f91f4c69d8f
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\batch22_r2\package\admit22.py | ddc5a3bf60fc02d80a9272ac90c14e830d9d95f060f40a4b6cd8207543eb5736
C22 | sha | T5\cl1322_keyan10\work\rvnas22.txt | 3653e2f210f6adcba0ce17cc72121101108866deca737eee1b3e825f35dcb843
C23 | sha | T5\cl1322_keyan10\b3\source22.py | e0944f8da161a435ba829a5c27b12bb6c605f95c7256d4dc89657a2b3d908f1f
C24 | sha | T5\cl1322_keyan10\b3\r3\AB_inputs22.py | 8c50af56bb7b4ef90b0685140c86e40b7310dc59d1be979d75a4ebdbfe2d7a99
C25 | sha | T5\cl1322_keyan10\work\landing.txt | c0daf6ee23cc2a96bac052b27c8121d95780541b76ca6450faaa1ab8dc65e9f9
C26 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1322_nas01 | 4159d4b2ff8b1729ac88d25a89734062f3ca50587ab7f4aeba1ed9710db48c17
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cl1322_nas_first\remote.txt | 689449f49d7772367aef1d820de3a81ee9a1dbad9b3b7f94104a5c9b2163d39a
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cl1322_nas_write\remote.txt | 81cd4a3216d41e0a84280024bcc7b5c56344dba0c3fa485e92564a966e5d3550
C29 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C30 | sha | T5\cl1307_keyan10\REQUEST_NEXT_CL1307_r2.md | ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec
C31 | sha | T5\cl1314_wfo\bind_pc.py | d0bd87589b73318f366e9fdc0bfd9b89b7c687609fa14676290602c5a5018903
C32 | sha | T5\cl1314_wfo\entry\run.py | 2eaaa4be5a9297ace8673b8af71a9c81970dac4e630591d0349d578ad3b06310
C33 | sha | T5\cl1314_wfo\entry\parent.py | e4c5303ddad13462dd62de06bb786867f1010eb80ce962991a077b36b5504869
C34 | sha | T5\cl_mainline_next_after1320_20261217\NEXT_KEYAN10_AFTER_CL1320.md | 28662f469929ba47fc1938f5de26fb1745323492c7fb5f93879f24895b894d67
C35 | sha | T5\cl1321_keyan10\candidate\wf\WF21.json | 9309e50bd9751d1cd98bfc814785402bb919c2d44afcbc1f476b706cc250bffb
C36 | sha | T5\cl1321_wf_main\WF21_WIRE.txt | 95cab9fa880ecf328cb7158acb9a6f41ac6411913da0e111625069b7584de54c
C37 | sha | T5\cl1320_wf_main\RECEIPT20.json | f9fd99a18f1f2021dd8bcf9cc3d3d2fb9081c97e09ade2c449968f5393ba9a1c
C38 | sha | T5\cl1320_keyan10\supplement\parent.py | 9df6453e09b44b8693f6c67fd22d0498041edad8dd6e7bcbc4571cfc8264e6dd
C39 | sha | T5\cl1321_keyan10\candidate\wf\output.py | b751679c2d5ff1103c8806f0f44b38723061ddbec10ea46a3d017c963985d7a0
C40 | sha | T5\cl1321_keyan10\candidate\t1\main.py | bf2364f88651971146469d482c16f7f8fc3d7d2ce5380f529a39712c230f0893
C41 | sha | T5\cl1321_keyan10\candidate\t1\link18.py | f55427cad701e7d9a90b786d3ebefd15a17af8a20967bd8c204acea330ab1c48
C42 | sha | T5\cl1321_keyan10\candidate\arm\tables21.py | 98d4b8e88a85a7cbc216953d9be293e037420a1843c9576b4b931e3eb2933604
C43 | sha | T5\cl1321_keyan10\candidate\q6\Q6_21.diff | df8c42b094270d905dfb2630e1ad819c2682be5ac6862b2952d3737e705a2528
C44 | sha | T5\cl1321_keyan10\candidate\future\tables21.py | e4e8cb17fb5a8d71e780cda9510c037843bf01083eefa9718818cf4fa01d0076
C45 | sha | T5\cl1321_keyan10\candidate\common\gain20.py | 2b84beab945280e86ba43eeab7e0c051d056b3ce8ff756f727d259a810d5950a
C46 | sha | T5\cl1321_keyan10\SUMMARY_CL1321_r2.md | 917dcf405f93924d9a480b1370c2211642fbef3fd807907fbf7f6c20cfca5a11
C47 | sha | T5\cl1321_hp_origin\bytes_delta\guest\cl1307_hp_heldout\sources.py | b9346cc0ec2c1b1056247c4265548a54e41057a31200dea7ac38173e17620b5a
C48 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\linked22\package\cl1306_keyan10\dense\stream.py | ea898ddd681e12ab7f17ae34e3322c0f19ba70773e5949105784277f80963635
C49 | sha | T5\cl1321_keyan10\OWNER_HP_BYTES_CL1321.txt | 2441bfab72f3310e7d4eb49bbd8389ba9a1da5480fcc4012ddb945bde0c09d1c
C51 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C52 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
```
