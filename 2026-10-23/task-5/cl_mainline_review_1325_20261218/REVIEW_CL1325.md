# CL1325 独立复核｜先让 Wayformer 用上可用显存

Tier 2 - 错把可用显存当作生产保证，可能使一次性对照无法收货。以下为调度建议，原授权继续有效。[C13] 3–5，[C14] 33–47
Action: none

**建议优先有条件共卡跑 Wayformer WOMD 顺序对照 WF-O。** 允许它与其他计算进程共存有实际价值。若要在 MTR 06 验收前就跑，还须一并改掉两者的调度先后关系。只改启动检查会留下跑完却不能收货的风险。AutoBot 留出和 DenseTNT 目前主要受主机内存和 CPU 时间限制。[C01] 21–24、31–43，[C11] 123–128，[C13] 3–5

**执行以服务器为主。** 下文“本机”指负责人的电脑，241 和 139 均为实验室服务器。HP07 的受理入口限定在 241。建议在各自服务器完成已获准的签发、计算、接续、验收与异常停机，依据服务端记录推进。本机可离线，回来后看结果和处理确需裁定的例外。遇到原授权确实限定本机的步骤，单独指出，避免扩大到整条链。入口已安装不等于已自动触发。[C19] 52–77，[C28] 156–185，[C01] 21–25、31–39

截至 2026-12-18 台北 14:34，未见第二、第三个模型正式读数。CL1325 总报与本机 62 项来源摘要相符，241 两批安装回执的六件、两件与本机逐一匹配。尚无真实 WF-O 发令及收货实绩。本次核了本机原件和两台服务器的运行记录，未复验云端，未读真值、标签或封存内容，未改动实验。[C01] 7、21–31，[C05] 1–5，[C06] 16–33，[C29] 1–7

## 1　为什么先选 WF-O

**有同卡历史依据。** 241 GPU0 的 Wayformer 06 在批长 24 时，两种显存分配设置下的进程采样峰值为 4,882 和 4,870 MiB。5,858 窗按相同批重复，轨迹、概率和首选逐位一致。改成单窗时前 30 帧最大坐标差 0.022888 mm，首选未变。07 正式生产 67 次采样中有 10 次看见其他进程。前向参考程序和适配器与 O 同摘要。[C07] 4–13、22，[C09] 12–22，[C30] 6–11，[C05] 4–5、13–15

**推断。** O 每个非空窗实际批长 1–31。用批长 12、24、128 的两段历史斜率估算，批长 31 约需 5.93–6.24 GiB。241 实测空闲 23,576 MiB，值得提前排入。这个估算覆盖不了动态批次、缓存和并发峰值，不能充当 O 的实测上限或新的准入线。[C08] 24–27，[C10] 47–76，[C11] 106–114，[C06] 57–68，[C02] 34–38、86–95

**科学上保留现成的同输入对照。** 固定原卡、构建、权重、精度、确定性、分配设置和逐窗批摆放。沿用 O 末槽与原 F 首行 S0 的逐窗对照，报告两臂环境、坐标、概率及首选差异，附实际共卡时段、峰值和吞吐。不能把差异全归因于顺序或共卡。按冻结不删行、不扣底、不加门，无需另跑一轮全量对照。[C10] 58–84，[C11] 106–114，[C12] 33

**建议只合并处理一次调度变更。** 若 O 已就绪、资源足且预期不拖延 HP07，优先允许 O 在 MTR 06 尾段共卡。保留 06 独立验收，不提前签放卡。如赶不上尾段，06 真正交卡后即使还有其他进程，也按同一资源条件接 O。若原计划先满足，就沿原计划推进，不等改造。[C13] 3–5，[C14] 33–45

- 现有入口先写一次性登记，再取 06 终态和空卡凭据。启动前、逐颗生产前、提交时及交还时还会重复核进程。先在登记外核实可用资源，统一修正 O 的签发、运行和收货判断，保留唯一签发、设备和自身进程核验。不能虚填 06 已释放，也别改动 HP07 共用的原检查。[C15] 67–93，[C16] 74–84，[C28] 156–173，[C17] 109–118、132–150，[C11] 123–128，[C18] 145–157
- 签发端按原服务器订单实际触发。净前向约 11 分钟，全程原预排 120–150 分钟，共卡耗时未测。核六路及外层退出、39 项绑定，交还后合送冻结、时间戳和首读。获准且内存容许时，CPU 首读与 HP07 并行。若 O 仍有实质阻塞，已就绪的 HP07 先走。[C01] 31–37，[C14] 37–45，[C29] 3–7

## 2　用实际吞吐决定其余排程

14:31 同步只读观察。241 已有两个计算进程，占 2,070 MiB 的进程四次 SM 读数为 57%–72%，MTR 为 8%–32%。139 有四个计算进程。两卡十次短采样平均利用率分别为 86.4%、87.6%。[NVIDIA 的指标定义](https://docs.nvidia.com/deploy/nvidia-smi/index.html#utilization)衡量采样期内有内核运行的时间比例，无法据此推算剩余算力。[C02] 34–45、85–111，[C03] 14–31、35–63，[C05] 16–19

| 任务 | 独立复查与推算，台北时间 | 建议 |
|---|---|---|
| 241 MTR WOMD 06 C | 连续 5,140 窗、2,769,143 动作。近 200／50 窗为 7.41／7.63 动作每秒。假设维持当前速度，12/19 04:23–04:47 完算，加两小时约 06:23–06:47 可交卡。[C02] 73–81，[C05] 20–23 | 实际介入 O 后用新吞吐更新。原全窗及 32 窗验收照做。[C15] 67–80 |
| 139 MTR WOMD 07 C | 2,592 窗、1,453,158 动作。近 80／14 窗推至 12/21 20:49–23:35，短段波动大。以本机时钟为准，139 慢约 3 分 39 秒。[C03] 1、14–31，[C05] 24–25 | 08 仍须先做 F，按现令待 07 验收并排除共性问题后自动接续。即使空闲 21,065 MiB，也无 07 C 与 08 F 同跑能提前收齐的实测。[C25] 9–23 |

**139 的盈亏点。** 假设两份同速 C 工作并行，08 剩余工作更多，07 结束后 08 恢复原速。两者各保留原速一半才打平。各保留六成约省 26–27 小时，四成半反而多用 17–18 小时。这个简化情景未计 F、读写和验收，不能当作并行收益承诺。[C05] 24–25，[C06] 89–98

## 3　另外两处可减少等待

**AutoBot HP07 缺的是 241 服务器的系统内存（RAM）。** 12/18 14:33:42，241 的 /proc/meminfo 给出 MemAvailable＝64,940,188 KiB，即 61.93 GiB。现行准入预算约 99.69 GiB，相差 37.76 GiB。这个数与负责人电脑的内存及 241 GPU0 的显存均无关。10:10 同机可用 112.10 GiB，14:14 约 68.81 GiB。缺口会随负载变化，99.69 GiB 是计划下限，实际峰值待核。[C04] 24–25、29–43，[C05] 26，[C20] 5–10，[C31] 22、25–32

K6 当时常驻量约 17.1 GiB，单把这部分全额加回也还差约 20.7 GiB。实际回收要看共享页和同期负载。先在 241 核本组可释放的非在用占用及阶段峰值，不重复计已占内存。含替代号的 K6 退出后重测，HP07 不等其科学结论。三颗 CPU 核验通过再用权重，Q6 另批。[C02] 39–52，[C04] 39–43，[C19] 52–77，[C14] 45–47

**磁盘可少等一项。** 目标所在 /home 是 ext4，普通账户可用约 1.28 TB，用户、组、项目三类 Q_GETFMT 均返回 ESRCH。按 [Linux 6.8 配额实现](https://github.com/torvalds/linux/blob/v6.8/fs/quota/quota.c#L100-L109)，这支持该文件系统当时未启用上述配额。开件前复核实际落点，用可用字节扣未反映的承诺，若有更紧的站点限额取较小值。满足 2 GiB 后据实填有限额度，无需因缺少 quota 命令继续等待，不推定永久无限。[C04] 9–25、29–38，[C19] 69–73，[C20] 6

**DenseTNT。** 14:31 原号 a02 仍在计算，未见预算决定或终态。按修正公式 `ceil(I + 133.5 G) + 7200 ≤ 172800`，初始化 615.419642186 秒时，完整首组 G 上限 1,235.839553242 秒，增加 1 纳秒即超线。两组边界复算均正确。缓存后约 10,199 秒为观察间隔，若仍在首组，至少需约 8.25 倍提速。精简候选每组少 225 次拟合，四格交叉评分只经合成核对，尚无实速。[C02] 40–52，[C21] 27–55，[C05] 6–12、18，[C22] 107–137，[C23] 1–14，[C24] 1–5

保留 a02 原号收尾。若预算停止，记作计时结果，不能据此判正控失败或通过。合送精简版实测、一次私表用途和按首组预算自动停续。新号不占 HP07 时段。若成本仍超限，在看非零档结果前另议缩小科学问题，不能拿末七组代替完整认证。T1 待正控实测通过。[C01] 47–64，[C14] 45

## 4　论文判读

AutoBot WOMD 单次替换相对 N6 的 W2 为 **+1.209 mm**。95% 配对区间 [−0.573, 3.070] 与 AF 带 [−0.986, 3.466] 均跨零，上端均小于预设 3.789 mm，两项原判确为「丁」。方向仍未定，预设幅度的优势不受支持，不能写成等效或零收益。五模型的收益分解和逐窗事后对照沿用同次读取，不新增首读条件。[C26] 541–555、1923，[C27] 420、457，[C01] 11–13、64

---

下列编号对应本机 T5 相对路径与 SHA-256。现场命令及台北时间在 C02–C04，复算与公式在 C05–C06。

SUPERSEDED-OK order.py 同目录 order_origin.py 仅列三颗来源身份，顺序对照的执行逻辑在 order.py，二者分工不同。[C10] 47–84，[C32] 1–2

```claims
C01 | sha | T5\cl1325_keyan10\SUMMARY_CL1325_r2.md | ed1e61298246bdc94306199f1374512b0854eb46953977f614b584942579dcb2
C02 | sha | T5\cl_mainline_review_1325_20261218\OBS_241.txt | b85216ef1a3518e468c3a98e41b650c69abf378cf034bad1622222e26d0ba9ae
C03 | sha | T5\cl_mainline_review_1325_20261218\OBS_139.txt | 85475b3ca9c9c1881096a3ace7faa6789550c50c4926eb4f244afe7a14d2e21e
C04 | sha | T5\cl_mainline_review_1325_20261218\FS_241.txt | a4acc93ed2a7cf4b05a96043606149efa10029a120fea70f00f993c1988ff5c8
C05 | sha | T5\cl_mainline_review_1325_20261218\MATH25.txt | 04f15ee463f62863a90b90e52d3fd355a93a7d27e3f8242a312bca3208f00e96
C06 | sha | T5\cl_mainline_review_1325_20261218\recheck25.py | 4b68b10918dae62c8f05bdebca96bfc4dd74da99c7370fd79d346903ee347aca
C07 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\MEMTEST_SMALL_console.txt | 31a7580cc8725cfb94068427d4b64fb9e26696a7aee9543aa42aa70f7ba77a0a
C08 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIRST_RETURN_241.txt | 1f16c253145bed52e8755025daa1d00fc13655672a9793f3addd9c8a0039869a
C09 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_SECOND_RETURN_NUMBERS.txt | 9dc0ac6cd2dc27b33256ead79bb6b48799aa442a4fc1247ac02585893d4d960f
C10 | sha | T5\cl1314_wfo\entry\wayformer\order.py | 6bb831479004d28767e19d98f6d7a6b0fbfa13a2e01792557db7a71b0b048b4c
C11 | sha | T5\cl1314_wfo\entry\parent.py | e4c5303ddad13462dd62de06bb786867f1010eb80ce962991a077b36b5504869
C12 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C13 | sha | T5\cl1307_keyan10\OWNER_NEXT_CL1307.txt | b24cf9247928eaad8b6341e24e3c1d9f8fec8171f1a439c47022777cbb0e65e5
C14 | sha | T5\cl_mainline_next_after1324_20261218\NEXT_KEYAN10_AFTER_CL1324.md | 05110cfef21b5a98638f2a6f7024be246b48dfe20a5fcd709a8a4b1a878ad567
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1325_mt\supply25.py | d5893c678e3f2217601e8dc20bdd5c5a8c2b393de38ad1a3aad3cf59c548e07a
C16 | sha | T5\cl1325_keyan10\coord\registrar.py | 5c2a6e426f7af9aafe58efd1693590c8ba42833a969825a1b66ab9e356987481
C17 | sha | T5\cl1314_wfo\entry\run.py | 2eaaa4be5a9297ace8673b8af71a9c81970dac4e630591d0349d578ad3b06310
C18 | sha | T5\cl1324_wf_origin\operator24\schedule24\original24.py | 0379760996116e9553f28eda51748f8e61e8b555a3bbf360662b31e36bb03a24
C19 | sha | T5\cl1325_keyan10\coord_r2\hp25.py | c6d9608f2ce0522d409227636b0bcdc7f8af1411940af1650ec31005f7a15a69
C20 | sha | T5\cl1325_keyan10\work\holder25.txt | b3542f94a455004fa0a225fd10ea232049c05d0b7f2530d407fdf0d99ad99bc3
C21 | sha | T5\cl1325_keyan10\dense\closed_k6_25.py | ea30db4d304d069a85987b824ede14b6f0f32c345317326839cf85fa65f2ae56
C22 | sha | T5\cl1325_keyan10\dense\k6r3\capture19.py | 879f8eccb8482805b78c9deb735098480c6883a1c23a157dd09e56c946eecbfb
C23 | sha | T5\cl1325_keyan10\work\verify25_01.txt | 2187766181d86fee216bf2cc744cd410a88149acc055808503d12a9debd2d06f
C24 | sha | T5\cl1325_keyan10\work\cross25_01.txt | 034a5cbe2a7dfa0856d7798b2b697659af413d68b4b141c1c14f419285a55fcd
C25 | sha | T5\cl1311_keyan10\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C26 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C27 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C28 | sha | T5\cl1325_wf_origin\bridge25.py | a1fffe05100f8fd2ccc3f51d24735f65be520707beb9cbb3e93c744166a1cddd
C29 | sha | T5\cl1325_keyan10\work\wfpass25.txt | 606e8a7d908ae063289c4d4a3ac4fe24089ad93d8b8ef8211d1b22dd62ff1224
C30 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\scripts\make_memtest.py | a1e554bb7f16c1467d311e42e9d445f4f2ef16adb06bd41516e2a88ee84bf48d
C31 | sha | T5\cl1324_hp_origin\budget24\amounts.tsv | 8f06b0810af11db84a46c090da16d846265cf8dac1f2c31f1b3c56a649339c5e
C32 | sha | T5\cl1314_wfo\entry\wayformer\order_origin.py | 896c634d259e2fc41e96587e5601e5ba8090c023a57a8af27c123a1290acc133
```
