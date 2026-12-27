# CL1326 独立复核｜Wayformer 何时能启动，DenseTNT 该省哪部分时间

Tier 2 - 将调度等待、预算停止或内部收货当作正式读数，会误判论文进展。本件供负责人决策，未发令。[C01] 7–9、56–61
Action: none

**还没有第二个模型的正式读数。Wayformer 已能共卡，下一步要保证服务器在等到资源时能发令。DenseTNT 与 MTR 谁先满足正式读取条件谁先交。** 2026 年 12 月 18 日台北 15:37 复查，241 上的 WF-O 调度进程仍在，未见生产发令或交还。K6 a02 仍在计算，未见预算决定。AutoBot HP07 尚无实际开件证据。[C01] 56–62、77–83，[C04] 58–100，[C50] 40–82

## 1　Wayformer 已能共卡，服务器等待有时限

核过 11 件安装、18 件 O 入口文件和实际订单，现场六份关键代码与清单摘要相符。启动和逐颗生产核原卡及可用显存，提交时核本任务 PID，交还时确认本任务的计算进程已经退出。允许其他计算进程留在卡上，未借用提前验收的 MTR 回执。服务器承担发令，本机断网不会中断这段等待。正式运行及完整收货仍待实证。[C06] 1–3、31，[C08] 100–117、164–195，[C10] 134–139、289–303、353–382，[C11] 110–118、131–166，[C12] 123–132，[C48] 1–12，[C49] 1–3

**本轮新增的等待来自 241 系统内存。** 可用量须严格大于 Wayformer 24 GiB、其他负载增长预留 4 GiB 和 K6 尚未占用的预算之和。K6 按 70 GiB 扣除匿名页和去重后的三份缓存。未发现重复计入这两项。4 GiB 是科研（10）的排程选择。以下为同一算法的快照复算，负载变化会同时改变可用量和准入线。[C08] 20–46、57–81、166–188，[C29] 3–5，[C38] 17–28

| 台北时间 | 241 可用 GiB | WF-O 准入线 GiB | WF-O 缺口 GiB | HP07 缺口 GiB | 假设 K6 已计部分全释放后 HP07 仍缺 GiB |
|---|---:|---:|---:|---:|---:|
| 15:15 | 52.05 | 54.16 | 2.11 | 47.64 | 3.80 |
| 15:20 | 52.33 | 54.11 | 1.79 | 47.37 | 3.48 |
| 15:27 | 54.96 | 58.32 | 3.36 | 44.73 | 5.06 |
| 15:30 | 56.56 | 58.32 | 1.77 | 43.14 | 3.46 |
| 15:33 | 54.23 | 57.45 | **3.23** | **45.47** | **4.92** |
| 15:37 | 53.09 | 57.42 | **4.33** | **46.60** | **6.02** |

两项原报缺口各自正确，采样时间相差约五分钟。15:37 空闲显存 23,570 MiB，高于本单 14,336 MiB。若去掉 4 GiB 的波动预留，15:33 仅多约 0.77 GiB，15:37 仍缺 0.33 GiB。不建议直接删掉保护条件。K6 真正退出后，这版 WF-O 的主存线将降到 28 GiB，届时不必再等 MTR 结束。[C04] 58–93，[C06] 9–14、26，[C09] 1，[C30] 5–10，[C35] 7–17，[C36] 59–92，[C37] 60–93，[C50] 40–75

**为什么系统可用内存增加了，WF-O 反而更难启动？** K6 运行期间，判断式等价于「有效可用主存＋K6 已计占用 > 98 GiB」。如果只有 K6 归还 1 GiB 匿名页，可用量和为它保留的未用预算会一起上升，差额几乎不变。要看其他负载下降或 K6 完整退出。15:37 的 K6 已计占用为 40.58 GiB，两项相加约 93.67 GiB。[C08] 29–46、57–81、174–188，[C50] 53–75

**优先处理两个接续问题。**

1. 现程序只打印第一次不足。后台每分钟检查，满足后隔 5 秒复核。订单至 12/19 01:18:27 有效，但扣除四小时运行和两分钟交接，最后一次准入检查须在 **12/18 21:16:27 左右** 前开始。还要留出轮询和复核时间。到期会退出，不会自行续期。建议现在就让原端备好无重叠的后续安排，原进程仍有效时不改它。到时先查旧进程、正式登记和发令状态，确未登记、未发令才沿原权续排。已登记或状态不明则保留原号核清，不能起第二个签发端。[C06] 9，[C08] 168–206，[C10] 353–381、423–425，[C38] 19–28
2. K6 退出交接的一瞬，若三份缓存已关或子进程已退而父进程尚在，现有检查可能走异常退出。此为代码推断，未见现场发生。若需续排，核清这一分支即可。CPU 首读端还核定了 C2 的清单摘要、会话名及实际退出。变更等待实现时同步核受影响处，避免 O 已收却无法首读。[C08] 20–46、174–206，[C13] 39–75

## 2　首读之后如何拿到论文表

按原单，O 的三颗生产及独立回读预计共 120–150 分钟，其中净前向约 11 分钟。若 21:16 左右发令，条件推至 23:16–23:46 交还。正式首读及制表耗时未查到实测。原端按 39 项绑定、六路及外层退出核收。O 末槽对 F 首行 S0 的同输入参照只报告偏差，不从换对象收益中扣除，也不据此筛窗。[C01] 56–57、73–75，[C13] 56–75，[C43] 33

对照 CL1323，81 件中 78 件未改，变化在启动、原端接入及收货核验。收益分解调用和事后二选一对照仍在首读链中。安装回执明确未发令。已证实程序接入，未证实三颗真实运行通过。[C06] 3–7，[C15][C16][C31] 3–8，[C41] 1

**合送首读时就说清哪些汇总能交给负责人。** 当前 CPU 入口返回内部收货摘要，`downstream_release=False`。这不能单凭代码断定禁止合规汇总，也不能据此认定已可出表。优先沿用既有合规汇总出口。若用途确有缺口，随冻结、时间戳、首读和表用途一次列清，避免事后再读。原始逐窗、私表及键不出域。原端可先落实服务器父进程身份和调用位置。[C13] 76–92、110–119，[C14] 22–34、85–97，[C42] 19–27，[C47] 15–49

## 3　DenseTNT 精简方向成立，计时还不能回答关键问题

15:37 原进程仍在，累计峰值约 19.67 GiB。缓存就绪后已过约 14,120 秒。按初始化 615.42 秒计算，48 小时原预算最多容纳完整首组 G＝1,235.84 秒。若仍在首组，以观察间隔作情景至少需约 **11.43 倍**提速，需省去约 91.25% 的时间。正式 G 和预算以服务器回执为准。若因超预算而停止，只说明现有成本不支持继续，不能判正控成败。保留 a02，不干预。[C04] 65–100，[C06] 27，[C19] 96–110，[C20] 142–157，[C29] 7–15，[C32] 1，[C50] 46–50、67–82

- **18 段计时的盲点。** 精简候选仍处于未启用状态。每颗两视图的主拟合、独立重拟合、提取和逐窗整理都在 `score_both` 结束前完成。名为 `independent` 的时段另测后续核对。建议下次获准计时时，只在现有首组顺手分记 `fit`、`refit`、`tap` 累计耗时，保留原总时钟和预算判据。无需新增一轮计时实验。[C21] 43–67、147–171，[C22] 73–97，[C23] 27–35，[C46] 1
- **不能把 389.64 万次组合当作整窗读取次数。** 三颗、两视图、五折、五个正则值、3,247 个可替换窗，共 487,050 次窗循环，每次同时算八个系数。该循环使用已构建的轨迹数组。重复取整窗字节发生在另一处，已选替换时同一窗分别取原预测和替换预测，两次都读整窗并核摘要。若这里确实耗时，独算端可在本窗内一次核字节、独立取两行首选，保留原校验。不要据调用次数承诺提速。[C06] 25，[C24] 82–126，[C25] 28–44，[C26] 29–34，[C27] 25–29，[C28] 124–139、156–165，[C39] 9–11

若 a02 预算停止，用实测 G 反推必须节省的时间。精简版新号、私表次数及客观停续条件合并处理，避开 HP07。保留四格交叉评分、独算、同抽同剂量打断与恢复判据，不把末七组当成完整认证。T1 仍待正控实测通过。[C01] 87–93，[C03] 19–28，[C21] 51–66

## 4　AutoBot 与 MTR

**HP07 的 99.69 GiB 下限指 241 服务器系统内存。** 上轮我只按常驻内存回收估计仍差约 20.7 GiB，未计常驻量之外的三份缓存共约 27.06 GiB。这次改按匿名页与去重缓存计算，其他负载也随时间变化。若两项全部释放且其余不变，按 15:33、15:37 快照估计分别还差 4.92、6.02 GiB，实际以退出后重测为准。[C03] 33–37，[C04] 85–92，[C50] 53–75

磁盘额度适配已过静审，未见部署实收。现在即可在原权内推进这项适配，沿用服务器受理。待 K6 实际退出、MTR 验收交卡、O 排程交清后重测。若与 Wayformer 首读不能同时容纳，错开高峰即可，不转移到负责人电脑。HP07 不必等 K6 科学通过。三颗 H 同次 CPU 准入后再前向，分别交摆放影响和两项收益偏移上界。真实 Q6 另批。[C01] 75–83，[C06] 26，[C17] 1–9，[C18] 22–32

| MTR WOMD | 台北 15:33 左右已提交 | 保持各段速度的完算情景，另计验收 |
|---|---|---|
| 241 的 06 C | 5,216 窗、2,807,831 动作，89.12% | 近 50／200 窗推至 12/19 00:28–03:46。O 介入后重新估。 |
| 139 的 07 C | 2,648 窗、1,476,975 动作，46.88% | 近 45／70 窗推至 12/21 15:08–17:36。验收且共性风险核清后接 08。 |

139 主机时钟较本机慢约 3 分 39 秒，按同机间隔测速、本机采样时刻推算。两个预计区间均为情景，不能当放卡回执。[C04] 107–119，[C05] 1、8–27，[C06] 28–34，[C40] 9–23，[C44] 9–14，[C45] 4

AutoBot 旧主表 64 个点值或缺格、九行区间及四行分解核符。WOMD 单次替换相对 N6 为 +1.209 mm，方向未定，两带上端均低于 Δ_W，两项原判均为「丁」。目前不能推广到其他架构。[C01] 7、17–47，[C06] 24，[C33] 2–65，[C34] 2–5

---

核验范围为 CL1326 本机报告及 72 项摘要、相关程序和既有汇总，241 与 139 只读现场记录。未复核云端，未触碰受限研究件、真值或标签，未变更任务或联系其他会话。首次 241 采样中 MTR 的目录检查失败，已纠正并独立重采，表内使用重采数据。复算见 [CHECK26](./CHECK26.txt)，执行记录见 [241](./LATEST_241.txt)、[241 复查](./FOLLOW_241.txt) 和 [139](./LATEST_139.txt)。[C01][C02][C04][C05][C06][C07]

```claims
C01 | sha | T5\cl1326_keyan10\SUMMARY_CL1326_r1.md | 2493c45a10d4f066a81f317bc467a3a29752a78319feeee0174f04956c65295a
C02 | sha | T5\cl1326_keyan10\CLAIMS_SUMMARY_CL1326_r1.txt | dd7ad972a31cb90235c327ad8d539bcb0a6f72b67b40391c68165e28a1ee08aa
C03 | sha | T5\cl_mainline_next_after1325_20261218\NEXT_KEYAN10_AFTER_CL1325.md | 04c3c07a98faf65ed54323183f77b3aeed9a528babd7ce99a7372b5d06c012f8
C04 | sha | T5\cl_mainline_review_1326_20261218\LATEST_241.txt | fe78d6ffaf1ed7fbb1c0278d8c52b564de342238ec03fe609a6854852cf5ebb7
C05 | sha | T5\cl_mainline_review_1326_20261218\LATEST_139.txt | d791904cd264a3da60844a85f88ef595bc040e6c667ddce133173e041fcc4007
C06 | sha | T5\cl_mainline_review_1326_20261218\CHECK26.txt | 56a63f9179408aa62f8e2d0ed7c9e897d87e02c795e7f12eec6e56b93fcfb7cc
C07 | sha | T5\cl_mainline_review_1326_20261218\verify26.py | 13b660d0ada8f6749b6f93dfd19045f7292f2ead578785c4c5216b4f092bb95a
C08 | sha | T5\cl1326_keyan10\coordC\registrarC2.py | caa46129adfcc132cafdc1d53f2afe8911bbdd04537f10bbecf50756e30552a1
C09 | sha | T5\cl1326_keyan10\coordC\event26.json | 24b1c2cd41f3004003ef15553f788e7b6903a36a797cd0a3a94e80dd8096ff6c
C10 | sha | T5\cl1326_wf_origin\C2\bridge26.py | 9eacba36a373a953a9946667ae0246650797d9bc3c71e7e03bfc0c99364e9086
C11 | sha | T5\cl1326_wf_origin\changed\run.py | 0cc2d0d718d523df04e7b493d10e44d4319fb1d124c5227118a91e8f7bd54b35
C12 | sha | T5\cl1326_wf_origin\changed\parent.py | fd294af0ed64e08b413c775f853f52143a98c8ce6a997dd84f0b5f348eecec0b
C13 | sha | T5\cl1326_keyan10\firstC\wf24\control24.py | 6d6294b81a5aa06d657d8013bae098b4ecc268a349faba74586766333baf4ccb
C14 | sha | T5\cl1326_keyan10\firstC\wf24\cpu23.py | c45a4c2dd9f24b5f74edaf32d2f013cd31fbc6e1125d36f4cc5116f5d646fc11
C15 | sha | T5\cl1326_keyan10\firstC\wf24\WF21_tree.zip | 04797f073a549bdc9f5aa8056b9c377568c0f06c83e8c7237e1b0379fae85627
C16 | sha | T5\cl1323_keyan10\work\WF21_tree.zip | d8cc3679b893c502b3fec744c3167e41917aab4e98263188e70f0496482045a7
C17 | sha | T5\cl1326_keyan10\work\hpCpass.txt | dc4557f3fe90939ff08219bf3b43e9a285f29b4826160c6c33937fa4b7577137
C18 | sha | T5\cl1324_hp_origin\budget24\amounts.tsv | 8f06b0810af11db84a46c090da16d846265cf8dac1f2c31f1b3c56a649339c5e
C19 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\budget21_r2.py | 454af4eb3849f0c97e69e46c05374e49416fccf9ce9989982b2a6c5ab2573873
C20 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\series19.py | 7d824dba106d9ded8785845cba078cad32a369b8037c70a18bf691e0f8eee231
C21 | sha | T5\cl1326_keyan10\dense\k6r3\series19.py | e0439e4fe7200d34817843cfc2e3d305649284162f951f98ffa5070215e8e4b3
C22 | sha | T5\cl1326_keyan10\dense\k6r3\capture19.py | c78f5bc07dd2cfdc42d5ab45852a325f11525dfffb35f1451ca7bb53a32cc778
C23 | sha | T5\cl1326_keyan10\dense\authority24.py | 25b97f67398afe68f6cb50a22be5b936ded7f90c25c940515f8cd5f555fc8726
C24 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\refit19.py | e24dafdb8d20774ec25ce4048a435971403dc2e5ee4b315f5bc3bc53243acd1e
C25 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\fixed19.py | 9e3993808f289501776247d7820c321ec05bc0972ca74f13bfad7fbb22730553
C26 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\bank19.py | 8c8aca011b5de95f48ab8ddf290e669f4180df668e71181c5a2eb6ee2fab84b1
C27 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\targets19.py | 7991b369a54f8d492a67325eed0dc20221ff74d89fea9219e2c8b08ff2f1db8b
C28 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd
C29 | sha | T5\cl1324_keyan10\OWNER_E9_A02.txt | d2a33da4605c3139f1130398c370cc40760c72404ddf1ce5fd49fc88d609f30d
C30 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9752_10.4.42.241\stdout.txt | 3008047d8b9e09d4f535655a8fc5e3fa48d8c80873129895b0d14d75ee1c7282
C31 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9753_10.4.42.241\stdout.txt | ae0fa682e67de17e7ba66ca1ab3029d4880779fd6f4a5e605f8d15afc5ab36de
C32 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9749_10.4.42.241\stdout.txt | cf8934968e502b02cc8f2cf116753529de25c95407d8f511863bb4a3fbadad04
C33 | sha | T5\cl1324_keyan10\AUTOBOT_MAIN.tsv | 748e54c6f6055651ea37b327bb23aab696728bb72f7d14184796404aabe4e090
C34 | sha | T5\cl1324_keyan10\AUTOBOT_SWINGS.tsv | 9731577c2ba3efc9c657434a9c701f193036e2a018501a8a8e9306a807cf968f
C35 | sha | T5\cl1326_keyan10\work\hostC.txt | 80df4a74ecbc77a2f85941af910ec9c6ae591e874b1488185b7b2c6fd354886f
C36 | sha | T5\cl_mainline_review_1326_20261218\OBS_B241.txt | 97f1c85949428310e353aa05eb94b01200dfcc31df15419a584efdd812643c92
C37 | sha | T5\cl_mainline_review_1326_20261218\READ_241.txt | 6f273490888fb44fa9ff93facd1ef8bec4a9c9e0b6d2febac5e531be8b0c3bdf
C38 | sha | T5\cl1326_keyan10\work\orderC.py | 4c937e97baef8cc97c9063abcef71c2a7819105b2464adf14312c733642e18ee
C39 | sha | T5\cl1326_keyan10\work\quantC.py | 8a8f5c27ad6f875d065af7cf40940f4d5ba1248eb7b94e7fe61a26296ef13a43
C40 | sha | T5\cl1311_keyan10\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C41 | sha | T5\cl1326_keyan10\firstC\MANIFEST.json | e8d43667a95d8e499791fed5c1c856e7c66bf5c760ff1e31c190e8b8b2ea8c88
C42 | sha | T5\cl1315_keyan10\REQUEST_WF_CL1315_r2.md | 257401b2a6a4c477f7d6653f986a06ec34686d1eac9d9071d3020970c2f78684
C43 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C44 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9739_10.4.42.241\stdout.txt | 096585ef34266ec3d05e54f1cb1e5190db4dd55041877e3254b7c04dc5d6a7cf
C45 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\c1312016_139.out | 2f5562154570d0214e9d6891eb08700a69e2f12d3faaf6474ac98899cf8e2b4a
C46 | sha | T5\cl1326_keyan10\dense\OVERLAY.json | f1b1970025481d9f29e19f3166725cb87ab9db09550d6f69a429e4a47b2d2016
C47 | sha | T5\cl1326_keyan10\firstC\wf24\hook24.py | 9b5c64201110cceda62386d68c27705c566bb3f5b37ccd7e8d723b3b9fdbe44e
C48 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9750_10.4.42.241\stdout.txt | 2c715eef5ce36ad0ca9bc3deb3819cacfa87a40721acfb3097eb0a11881a1898
C49 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9751_10.4.42.241\stdout.txt | d2d4ecb68f81a59637f48f9a80431de982cf6cc48fe65c8b54787cc83e891fc8
C50 | sha | T5\cl_mainline_review_1326_20261218\FOLLOW_241.txt | 059ee0a0ba022a5f7f85244c00138340d90e3fc9ed5e83ce41e5141fd9888cb9
```
