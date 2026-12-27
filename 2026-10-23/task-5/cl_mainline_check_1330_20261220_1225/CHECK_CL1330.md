# CL1330 独立复核｜第三个模型何时能交出正式读数

Tier 1 - 本次复核区分真实运行、合成验收、授权及尚待处理事项。
Action: none
Kind: disclosure

**预计 DenseTNT 最先成为第三个模型。若正控通过、当班放行并完成私表交接，争取 12 月 22 日下午至晚间，排程按 12 月 23 日考虑。** 这是推断。到 12 月 20 日台北 12:35 的采样，未见其正式首读结果。MTR 在两机实际推进，Q6 还有现场工作。[C02] 15–18 [C45] 11–31 [C46] 18–60 [C07] 1–10 [N01]

## 一　DenseTNT 的关键路径

- 241 已选择完整 107 组。前 6 个完成标记相邻间隔平均约 1,199 秒。按同速推算剩余 101 组到 12 月 21 日 22:02。若按发令时的预算估式，从 12 月 20 日 10:06:46 加 171,842 秒，落在 12 月 22 日 09:51。组标记不能证明正控通过。[C05] 2–19 [C32] 31–37 [C04] 55–60、75 [C02] 15–17
- 两种情景各加正式首读训练代理 12–16 小时，分别到 12 月 22 日 10:02–14:02、12 月 22 日 21:51 至 23 日 01:51。还缺信号恢复、打乱、独算、共同资格与真实退出验收，以及私表交接、扫描、评分和收货耗时。若正控未过，以上正式出数时间失效。首读申请中的 48 小时是拟定上限。[C07] 7–10 [C02] 16–18 [N01]
- **需要改一次签发文字。** r2 第 4、5 行各列一份唯一入口，漏了初稿第 4 行的第 3 项。保留新版 join30 及 outer30_r2，恢复三颗私表逐颗一次、两端退出及预约顺序，删旧入口即可。旧版构造函数把四项赋给三个变量，调用即报错。新旧内层清单仅 registrar24 改动，合成收表已过。无需重跑 K6。[C02] 8–12[C06] 4–5 [C07] 1–6 [C08] 1–10 [C09] 55–60、222–230 [C10] 16–23 [C11] 1–4 [C12] 10–20 [C37][C38][N01]
- **今天完成首读准备。** 现在先判断 K6 与 T1 的覆盖差异是否符合原合同，尤其是 K6 未跑的真值安慰剂及全预算项，约好 118、241 和桌面短时中转。最终实证到齐后一次合送私表、首读与内存检查线，交接后让 241 自主运行。不能用合成通过取代实际采信。[C06] 4 [C07] 2、7–10 [N01]

## 二　MTR 的两台机器

- **139。** 原 07 生产失败，第一次补验也停了。旧程序在循环中将账行变量覆盖为字符串，07B 已隔离该变量。两窗合成走实际解码，余窗为替身。07B 已实际发出；原生产退出仍为 1，C 末态仍未知。[C13] 2–10 [C14] 2–5 [C40][C41] 16、37–40 [C16] 1–4 [C17] 1–5 [C42] 10–18
- 同步采样两台服务器，139 时钟约慢 223 秒。139 自报 12:15:10 启动，折合台北约 12:18:53。进程读计数从约 305 亿字节增至 517 亿字节，仍未见补验收据、退出、08 挑战或签发。读计数不能换算成已验窗数。[C20] 12–31 [C25] 16 [C45] 11–31 [C46] 18 [N01]
- **08 接续已有新候选。** 旧入口要求原生产正常退出且无锁，新代码明确接受原失败并绑定 07B 补验。等 07B 和 06 证据齐后，按原例外核超线、六路外首选、独立科学判断、共性与资源，合格就接续。保留旧锁，勿再等旧号正常退出。[C18] 10–17 [C19] 27–73 [C15] 3–5 [C03] 13–23 [N01]
- **241。** 训练校正 06 于 12:27:37 启动，GPU0 上见 PID 2114218。尚未见该颗闭合、配对及另两颗预测。本机 100 行配对回执是合成样例。[C43] 1 另一进程 1259390 在做 06 无标签查因，不能算作校正产物。现场内存修订只扣一次已驻留量，保护 K6 的同时允许预测先走，属于有效改动。[C46] 18–54、65–75 [C35][C36] 39–49 [C02] 13–14 [C22] 1–3 [C23] 49–77、153–171 [C24] 8 [C39] 1–4

## 三　AutoBot Q6

- 授权和代码摘要相符。两支合成路径及拒绝测试已通过，合成日志中的一次开件不能计作真实首访。已见桌面登记程序。[C44] 32 但 241 未见指定正式目录，外置真实登记及 CL253 现场就绪均未查到可靠完成证据。未查看标签、真值、逐窗结果、私表或计次账本。[C02] 1–10 [C26] 1–11 [C27] 2–5 [C30][C31] 16–38 [C46] 36–37 [C47] 1–4 [N01]
- 实际子进程只配 GPU0。负责人允许资源足够时共卡，项目内部另有 11:40–17:40 的 MTR 优先安排。现在就应办妥现场签署人、CL253、外置计次和可用时段。能证明互不抢占就按原批并行，否则 MTR 释放竞争资源后立即接入，勿机械等到时段末或全卡空闲。仅在原入口内完成预热和正式登记，原 24 项复现后同次报两套比较，判断多对象额外价值看相对 S 的增量。[C26] 4–11 [C27] 2–6 [C21] 3 [C28] 87–92、281–300、335–370 [C29] 209–215 [N01]

**效率判断。** 旧补验变量覆盖和首读构造错误确实增加返工。当前已有并行真作业。下次只追四项实证，即 K6 终态与正式首读、07B 结论和 08 启动、三颗训练预测与配对、Q6 真实登记和主表。相同代码已有的全链合成不再反复做，也不另设审批。[C13] 6–10 [C26] 4–11 [N01]

<!--
SUPERSEDED-OK REQUEST.txt 首读旧申请仅作对照，核对被 r2 遗漏的私表范围，不作为生效入口。Q6 另据原授权。[C06][C07][C26][C27]
SUPERSEDED-OK PROGRESS139.txt 同一进程两次只读采样的起点，用于独立计算差值。
SUPERSEDED-OK PROGRESS241.txt 同一进程两次只读采样的起点，用于独立计算差值。
-->

## 原件索引

文中方括号后为原件行号。服务器快照前部是命令，分隔线后为返回原文。时间均按当次采样，未把目录不存在当作外部次数未耗的证明。[N01]

```claims
C01 | sha | T5\cl_mainline_check_1330_20261220_1225\verify.py | ea1867054a1f160f187c572464e4996442ea6a4180feb5b1cdf00e6ad36c184e
C02 | sha | T5\cl_mainline_check_1330_20261220_1225\RECHECK.txt | 10a8077cd12015670988195d038ff2a731dbeff5ac93c4a96e9a07fc71de6741
C03 | sha | T5\cl_mainline_check_1330_20261220_1225\CHECK139.txt | 627a25f43613cc3ea41e4cc8cd169126b31bd5f28557f0f8cd7ba36b42557f46
C04 | sha | T5\cl_mainline_check_1330_20261220_1225\CHECK241.txt | 4d7381da09c2f5649bbc0a41d6072a6aba5d43e0818e65ac26699fa1c6b7dbdd
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10083_10.4.42.241\stdout.txt | d3a97ec65b2ed06b1e54f181b73af6cd6fb8051eea028fc3607f4cad31fe9931
C06 | sha | T5\cl1330_keyan10\t1\REQUEST.txt | 9502e0c3be9a2686f515f7b1140878333d0e39b7dc0cce078f2b595d63c64467
C07 | sha | T5\cl1330_keyan10\t1\REQUEST_r2.txt | 0b54fb14e98f4a48fb12149f49e7b473d530d07d74fea73d61df0146172ff086
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\delta.diff | c97d11a909f8b650a8ddf1f873bf0efbdd94e735a11a8b9261459f5461102632
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\registrar24.py | 45f4110fb50b269e19a414a6cfe2342debe140025fec8f2cd94500ee62ab7c03
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\sim30\sim04.txt | c8891684c58b84784fc3e69c7bd527c444fc7462fe0ed79f389a8ce7237f8da7
C11 | sha | T5\cl1330_keyan10\records\join01.txt | 73fbe8fd68da4b2c44627555dd9d1902a04f8324d1f1cd7e5df9ca5295bdbf96
C12 | sha | T5\cl1330_keyan10\t1\verify_join.py | 1e9a0dca7b376eadf30a4afb863353d5c6e390735e41c43e9fd9b18c8f6a6159
C13 | sha | T5\cl1330_keyan10\mt\OWNER07B.txt | 55f21567e54dff27e126c3c82848e677be3bf75c6fc360c2a0d0ee0e0e4ff2da
C14 | sha | T5\cl1330_keyan10\mt\ADDENDUM07.txt | e598714a0e1989d9a1e8c5ee7f40eb5063e218aa7406c820d797a1b62bc98cba
C15 | sha | T5\cl1330_keyan10\mt\EXCEPTION_139.txt | da8b85f01958faee072c379449c568f66dc5c9e2783393e134e87935e2bdb0b7
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\final07b\issue07b.out | 4aa36b5ba574af4ed99f455aa8bbb3deda3afdf0026792ee189a6cba2ddc0e81
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\final07b\check2.txt | 23bf30e0b482296efe39ab7188a86cff64455f8e12cefa864892fddd580db006
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\recovery139\control.py | 2792f675fcded003d879dd1ddb76c49304ddbe76e9244f521757b54d08c0d515
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08r2\terminal07.py | 567106f161d85cf4210ada9ec2314d9c8da2a0b7c31c6ee6af460893859f903e
C20 | sha | T5\cl_mainline_check_1330_20261220_1225\STAGE139B.txt | bcf532493f69c0a9cbda62aa8c04ec44b2485486459e05061517276033c222e8
C21 | sha | T5\cl1330_keyan10\mt\PRIORITY3.txt | 10735290c2789e6c746d60345b30646943dd5c1683ce4857259c48af0eb5d2a3
C22 | sha | T5\cl1330_keyan10\mt\PRIORITY7.txt | ed807e0faca9363215ad82027638969c67579322f48e9d33c5984ee07566bf00
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\review7\code\site241.py | 1d74240d006885421c63a8706a67ed104b276bd8c33fcefd2a8ef4ed82ccda4e
C24 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10103_10.4.42.241\stdout.txt | cf0584e01a1721ecd01c49cc4890be155c29897f2180b6eafd31447608c8afd2
C25 | sha | T5\cl_mainline_check_1330_20261220_1225\STAGE241B.txt | 696cc3a23cdbd1540c80e9ed5fe58fe7a0ccbaf85ff5af8dc62504c2ab946f8d
C26 | sha | T5\cl1330_keyan10\q6\OWNER.txt | 8079d68a47705d4365c414698f3e7bccb759d29dc5a5a894ecebbeb8b3132069
C27 | sha | T5\cl1330_keyan10\q6\REQUEST.txt | 0f0b9ee3366a949c522de7c671596a3c5b9f56be3188dc7814e596e60b11fe5d
C28 | sha | T5\cl1330_hp_origin\ac2\ho_label.py | 2858a84b03aa127899aa8ee63365c0897e27a824e37fbc05a322e8e2bc76fb1f
C29 | sha | T5\cl1330_hp_origin\ac2\ho_common.py | a0a2efd1b9ef1f1a31e3d07184d21e2ebedfcfc22dfac55603ed355adceb0eaf
C30 | sha | T5\cl1330_hp_origin\records_r2\06_complete.txt | 51cf63bccd87e9fa3036d3f769ccb6bf3591ffd56790249ed98e8525b5bba793
C31 | sha | T5\cl1330_hp_origin\records_r2\07_authority.txt | cb76cbdaf582eeb11810b1187444cd801fd6eacc7f0b49116902af9ff0a2955b
C32 | sha | T5\cl_mainline_check_1330_20261220_1225\SNAP241.txt | f49721c2c12001feddf1ed13a7fd490df38c295fdb9143a3a9b6970d8d75e3e2
C33 | sha | T5\cl_mainline_check_1330_20261220_1225\PROGRESS139.txt | 883f24751c3ab3849c917a63bc0f28e02b4de383f11467f47e6572a9be213e7a
C34 | sha | T5\cl_mainline_check_1330_20261220_1225\PROGRESS139B.txt | 45e89092bf1481040f8ec15199709cb117902be8e746dc3e8d4b26a35d7fe2fe
C35 | sha | T5\cl_mainline_check_1330_20261220_1225\PROGRESS241.txt | f80bad5b2b7f93925c12da0eda6f2e6dac23efae05c72e09ceabdede53ce228f
C36 | sha | T5\cl_mainline_check_1330_20261220_1225\PROGRESS241B.txt | 568c4eb1a253ba75ae5891176174eed789a602adeefda18b72f8fff1db852345
C37 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\FILES.json | c1a7f7cf6b420a92119493af257aa0a949d09959864068a48f62873d5f859fd5
C38 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\outer30_r2.json | eda33294a258ab7732027bd357c36e9c4294b4bc3a2b075e343be03eee7391ec
C39 | sha | T5\cl1330_keyan10\mt\TRAIN_REVIEW.txt | 2286f76a7fbb927fe93d7167584e7403f9c6cf87e80688f885ed2d065bb52080
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\exception30\project.py | 046d05e3cd6e336c9e7f348177a4bb890a46f43c6d4c47a3ddf39ec6c9bcb76e
C41 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\final07b\exception30\project.py | 2915e1ed92660f18d5e0d88b0af37483a5660f20fdb47c5b89982b187f63786a
C42 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\final07b\exception30\receive07b.py | 65d9dd1a992ab77f4be6a2439e7736a3cd86ee1f6a1bf029c52ae6a953160807
C43 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\training\pair7b.txt | 07e29db71529dd001d12fd97fa44281725eed21dc16b3dcb30e740f91a4de4e0
C44 | sha | T5\cl1330_keyan10\q6\pc_register30.py | 0c4ee3fb91141a4b03de9aa71473663b4052a0f413c06195298e55fc3e235901
C45 | sha | T5\cl_mainline_check_1330_20261220_1225\LAST139.txt | be025c34e4c43b62fec88ffdd62d737ac388f0d3e7c4da3b9a1067bfa37ebf64
C46 | sha | T5\cl_mainline_check_1330_20261220_1225\LAST241.txt | 34017b62d4f30b7e101b3ee84d39bb4cd361709a13cc4393229ab16d3cc08683
C47 | sha | T5\cl1330_keyan10\records\q6_register01.txt | c4f6b9c567149e44a94e964193a0eab30aa9b6324ed6a51d05aa3d7a4c46bfc6
N01 | nocode | 复核边界、时间外推和推进建议。只读，不代表新授权
```

