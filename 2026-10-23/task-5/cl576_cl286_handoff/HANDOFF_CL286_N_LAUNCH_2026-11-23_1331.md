# 交接：CL286（nuPlan 噪声对照）N 启动把关，分给新的审查方会话

写前读钟：2026-11-23 13:31（UTC+08:00）。写的人：当前审查方会话（下称“主会话”）。主会话继续负责 CL417、CL462/CL471、CL447、CL298/CL436、CL308；**新会话只负责 CL286**，不对其它线下裁定、不给其它线写派发。

本文件里的每句话都标了来源：**已核**（主会话本轮在文件上核过）、**转述**（来自上一份交接或上一会话的记录，主会话本轮没有重核）、**推断**。转述和推断的内容，新会话用之前要自己对原文核。

## 1 这条线是什么、现在停在哪

- CL286 是 nuPlan 噪声对照的真值阶段包，执行方是 Codex 会话（用户按它最近交付的文件名认它）。它最近的交付是回执 `RECEIPT_CL286_CL572_AWAIT_LAUNCH_RULING.md`。
- 当前步骤是 **N：全规模合成演练**，按真实顺序、经生产代码路径、用合成真值跑完整条链。它不读真值，但属于 pre-launch-gate 的范围：运行约 12–13 小时（转述，执行方估计），而且它是真值读取前最后一次整链演练。
- **已核**：回执全文。执行方已核对裁定摘要，没有改 r1，没有生成批准文件，没有上传、准备或运行 N，没有连服务器，等另发的启动裁定。
- **转述**（上一份交接第 1 节第 3 条）：N 包 r1 已由审查方验收（cl572）。启动裁定发出后，执行方运行 `approve_n_r1.py` 与驱动。

## 2 启动裁定之前还欠的五件（转述自上一份交接，次序是主会话的建议）

1. **读完候选生产代码。** 目录：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision09_cl568_n_r1\n_payload\candidate`。行数（已核，`wc -l`）：`cl286_truth.py` 1131、`cl286_preflight.py` 685、`cl286_controller.py` 654、`cl286_constructed.py` 380、`cl286_analysis.py` 363、`cl286_roles.py` 351、`cl286_runtime.py` 193、`vendor\wrap_cl168.py` 195、`vendor\cl168_cross.py` 497、`config.json` 270。
   - 转述：`cl286_truth.py`、`cl286_controller.py`、`cl286_preflight.py` 只读了一部分，已读行号在下面第 3 节的 NOTES 第 1 节；`cl286_constructed.py`、`cl286_runtime.py`、`vendor\wrap_cl168.py` 全文未读。
   - 同样未读（转述）：r1 报告正文（1,029 行，已核行数）、r1 目录下的 `build_r1.py`、`run_probe.py`、`audit_r1.py`。
   - `approve_n_r1.py` 与驱动（`p14_native_driver.py` 等）是否已读，主会话不知道。它们是启动时实际运行的脚本，按一次性脚本逐行读。
2. **写预启动两份文件**（skill pre-launch-gate）：`WALK_CL286_N_<日期>.md` 与 `EVIDENCE_CL286_N_<日期>.md`。起点见第 3 节 NOTES 第 5 节的逐步走查草稿；转述：r1 改了其中第 3、6、8、10 步。11-22 的真值阶段两份文件（rev08）可作格式与条目的参照，不能当作 N 的走查。
3. **CL308 封存验收结束。** 这一件由主会话做（今晚读封存脚本与原始输出），做完后由用户告诉新会话。执行方估计 18:38–21:52（转述）。N 为什么要等它：主会话没有核过原因，新会话请从 cl572 裁定里读出来；读不出来就问用户，不要猜。
4. **用户同意时段。** 运行期间用户的电脑须开机联网约 12–13 小时（转述）。这件要问用户。
5. **启动裁定。** 以上四件齐了才写。

## 3 要先读的文件（路径与摘要均已核，本机重算）

```text
D:\Codex\2026-10-23\task-5\cl572_cl286_n_r1_accepted\RULING_CL286_N_R1_ACCEPTED_AWAIT_LAUNCH_RULING.md
315b391d083daa06b79825ed8ebd11a43433ade17064e5a6452908afe99271b9

D:\Codex\2026-10-23\task-5\cl568_cl286_n_package_r1_required\RULING_CL286_N_PACKAGE_R1_REQUIRED.md
b55945a662bbfeb360fdab9444dc90d3da77a8cb0eb8a3ea940a4cdc4c831fe9

D:\Codex\2026-10-23\task-5\cl568_cl286_n_package_r1_required\NOTES_FULL_READ_CL286_CL564_N_PACKAGE.md
db2d1d7b2866cbd9219c1aadc4db21415baa26f2b7364c6af099485a09ecee3d

D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\REPORT_CL286_CL568_N_R1_FOR_REVIEW.md
fc0fcecf429ef188a74d8bf9a4fc8166445b5c147142ae4a6b4b1a93d8a44b31

D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\SHA256SUMS_CL286_CL568_N_R1.txt
eb47af74657d768a1d36af8085a3cf241ad677a4714d387fceff3b888fb96339

D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\DESIGN_CL286_P14_N_SCOPE_CL563.md
188f028c716ca38b78c94c2e14360524711d4b6b0b9356b5f7027ee9a5576e61

D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\DESIGN_CL286_REVISION_09_FULL_SEQUENCE_CL560.md
fe4c2629b1a07dddd678565a8c2e9f95803d7c2a7f14660924859464589e9ae4

D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\RECEIPT_CL286_CL572_AWAIT_LAUNCH_RULING.md
9cfb6ec443e12cb7edb17f2907e49d482d8525b32a51dccad81a17d5cadc6d48

D:\Codex\2026-10-23\task-5\cl573_handoff\HANDOFF_2026-11-23_1243.md
a786b749a612096157460a82fdbeace2c3a32368f8ccaca75fbfca9b17330cbb
```

没有算摘要、但新会话要用的目录（已核存在）：

- r1 包：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision09_cl568_n_r1\`（用上面的 SHA 清单核，注意清单的相对路径基准）。
- 11-22 真值阶段的预启动文件：`D:\Codex\2026-10-23\task-5\cl523_cl286_prelaunch\`（`WALK_CL286_20261122.md`、`EVIDENCE_CL286_20261122.md`、`GATE_CL286_REVISION_08.md`）。
- 本线历次裁定与通读记录：T5 根下名字含 `cl286` 的 `cl507`、`cl510`、`cl511`、`cl512`、`cl517`、`cl519`、`cl523`、`cl524`、`cl529`、`cl531`、`cl533`、`cl535`、`cl540`、`cl558`、`cl560`、`cl561`、`cl562`、`cl563`、`cl564`、`cl568`、`cl572` 各目录。在向用户提任何一件事之前，先在这些目录和台账里查它是否已经裁过。

## 4 N 启动核对时要带上的事实（全部转述自上一份交接第 4 节，主会话没有重核）

- 准备阶段的代码（三颗合成原账本、合成 U32、配对表）从未运行过；N 是首次。
- CL152 写前停止在合成教师下可能触发；11-22 全规模彩排只证明种子 1、ε₀ 不触发。
- 比较脚本经 180 秒上限的重试包装运行，全规模耗时未实测。回执（已核）写明：这一项按裁定记为残余，不改；若超时，执行方停下、保留远端输出并报告。
- 驱动硬编码正式访问日志最后一条为第 46 条、摘要 `017709bb8eeb824d884bfc4244caca73f90ea9ab0dc7316155e5c5e18eeca416`；启动前确认日志未变。其它任务若在运行期间向这份日志追加，会怎样，要在 WALK 的“共享资源”一栏写清。
- 241 的 `/home` 余量要高于 1 TB 线（11:16 读数约 4.46 TB，执行方读数）。
- 运行约 12–13 小时（估计），期间用户的电脑须开机联网。

主会话自己的一条**推断**：在 r1 包里按字符串搜没有找到选 GPU 的语句，所以 N 可能不占显卡。这只是搜索结果，新会话要从代码里确认。它之所以要紧：241 的 GPU1 上 M_X v2 正在训练（任务 PID 3011940），M_X 结束后 M_Y 会自动接着起；同一账号在 GPU1 上出现任何别的进程，M_X 或 M_Y 会以 `stopped_card` 结束。N 若要用 241 的显卡，必须先停下来告诉用户和主会话。

## 5 同时在 241 上跑的东西（执行方读数，主会话不连服务器）

- M_X v2 训练，GPU1，估计 11-24 12:15–18:00 结束；之后 M_Y（约 4.5 天）。
- CL308 的 WOMD 第二波，N1b_2 自 12:29 在跑，今晚封存。
- WALK 的“共享资源”一栏要逐项写：N 与这些任务共用哪块盘、哪份日志、CPU 与内存，别人改动时 N 会怎样，N 会不会拖慢它们。

## 6 规矩

- 先调用五个 skill；先读台账（Google Doc `10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU`）11-22 与 11-23 里 CL286 的各条，再读本文件，再读第 3 节的文件。
- 回复用户用中文；给 Codex 执行方的派发用它一直在用的语言，并写明范围、允许动的文件、确切的测试清单、停下报告的条件。
- 全部读完再裁定；“没核对”一栏只许放从这台电脑读不到的东西。管辖文件没读完之前不请用户裁。
- 不连服务器；不读任何真值、标签、评分；交付过的文件不改，更正另存新文件。
- 设备桥只开了 `D:\Codex\2026-10-23\task-5` 这一个文件夹，不要申请更大的范围。在 T5 根上做递归搜索会超时，要点名子目录并加 `timeout`。
- 台账两边都会写：只在文末追加（`endOfSegmentLocation`），写前读钟，条目首行带 “CL286”。新目录编号从 `cl577` 起用，主会话从 `cl580` 起用，免得撞号。
- 新会话的每份裁定发出前，用户会知会主会话；涉及 241 资源或 CL308 时序的，写明依赖。

## 7 主会话没有做的

- 没有读 r1 报告正文和候选代码的任何一行（本轮）；第 2、4 节的内容除标“已核”的以外都是转述。
- 没有核 cl572 裁定的内容，只核了它的摘要。
