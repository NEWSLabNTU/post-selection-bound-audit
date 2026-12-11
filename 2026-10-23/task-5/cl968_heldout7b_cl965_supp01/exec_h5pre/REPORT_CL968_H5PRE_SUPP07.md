# 补充 07 交付（CL968 前提）：55 个场景拉到 241，用绑定写入器建出 684 条记录；与现行 dev H5 比，10 条记录有归不进两类允许差异的字段差异，按约束停下 [C60][C63]

Tier 1 - 写错的代价是 7b 第 9 项“写 H5 这一段”被说成已经演练通过，或把这 10 条记录的差异归错类；恢复途径是按本文所列 SSH 记录与原始输出重核，241 上 `/home/thsxw/cl968_h5rehearsal/` 原样留着。
Action: none
写于 2026-12-05 20:58，执行会话「留出H5前提」。补充 07 [C01]，前一份交付是补充 06 的报告 [C02]。交给「留出线7b」把关。[N01]

## 0 第 0 步

- 补充旁的 `CLAIMS_SUPPLEMENT_07_CL968_H5_PRECHECK.txt` 第 2 行记的填时后摘要等于我收到的补充摘要，第 29 行 `RESULT: PASS` [C03][C04][C01]。没有 `_2` 回执。[N01]
- 补充第 0 节的理由与依据：负责人 20:10 的条件“尽量5小时内” [C05]；机器与位置按第 9 项草稿 [C06]，与统筹转告第 2 条一致 [C07]；现行 dev H5 在 241 上用绑定写入器建成 [C08]。没有发现与理由矛盾的文件或输出。[N01]
- 需要说明的三处（不构成矛盾，照下面的读法执行）：[N02]
  - 派发第 22 行写“不打开开发集 H5 与任何标签表” [C09]，补充第 1 节第 4 条要求与现行 dev H5 比较 [C10]，第 3 节第 1 条规定只输出计数、字段路径与记录身份 [C11]。我把补充视为针对这一步的后来指示：打开 dev H5 只做相等判断，不打印、不保存任何数值，不算指标。[N02]
  - 访问块里 241 的读范围是 `/home/thsxw` 与 dev H5 目录；按第 1 节第 3 条“按 CL133 第 6 节的运行方式”运行，要用 `/mnt/evo` 下的解释器与 UniTraj 源码目录 [C12][C13][C14]。这两处只读、只执行，没有写入。[N02]
  - 补充第 1 节第 3 条的写入器摘要出自登记文件第 341 行；那份文件我没有打开。核对用的 64 位摘要取自补充声明块的文字，与 REPORT_CL133 第 35 行记的值相同 [C15]。[N01]
- 我的记忆里有“241 到 243 不能直接 SSH”（CL237）。第 18 轮实测，241 用 CL133 的拉取密钥能列出 243 上的 `out_h0_a/`，返回码 0，场景文件 55 个 [C16][C17]，所以照 CL133 的路线拉取。[N01]

## 1 验收计划与结果

- 计划文件 `ACCEPTANCE_PLAN_CL968_S07.md` [C18]，摘要在本机 20:39:09 记下 [C19][C20]。[N01]
- 记摘要之前，我用脚本草稿跑过两次本地开发演练（dev1、dev2），计划里已写明。[N01]
- 记摘要之后的首跑依次是：本地正式演练 f1（工具调用时间 12:39:13Z，即 20:39:13）[C21]，然后 241 第 20 轮。[N01]

| 性质 | 241 真跑 | 应失败情形（本地正式演练 f1）[N01] |
|---|---|---|
| P1 只建这 55 个锚点 | 新 H5 有 684 组，ego 记录 55 条，无重复，与清单导出的 55 个键相同；provenance 一致；55 个场景的 sdc_id 都是 ego。PASS [C22][C23][C24] | 清单多放一行：FAIL [C25] [N01] |
| P2 写入器是绑定的那份 | 构建进程导入后记下的模块文件是 `/home/thsxw/cl133/code/base_dataset_provenance_cl133.py`。该文件现算摘要、构建前后快照摘要都是 651d3030，inode、大小、时间不变。PASS [C26][C27] | 回执改指另一份字节不同的副本：FAIL；改指另一路径、字节相同：FAIL [C28][C29] [N01] |
| P3 比较能分出不同 | 同一条 dev 记录读两次：SAME。一条 dev 记录与另一场景的新记录：DIFFERENT，报出 16 个字段路径。PASS [C30][C31] | 比较一律判相同：FAIL [C32] [N01] |
| X1（我加）就地读用的 CL133 目录与现行 dev H5 不被改 | `/home/thsxw/cl133` 的快照（目录 227、文件 1,520）前后逐行相同 [C135][C33]。dev H5 目录的 `ls -l -i` 列表前后相同 [C34]。dev 0.h5 现算摘要等于 ab698b23 [C35]。PASS [N01] | 同一 TCMP 判改过时间的树为 FAIL，已在补充 06 演练情形 D 中走过（计划里写明沿用，本件未另造）[N01] |
| X2（我加）拉到 241 的输入逐文件等于 243 源 | 57 个文件 `sha256sum -c` 全部 OK，文件数 57。PASS [C36] | 源端一个场景在取摘要后多一个字节：作业停在拉取核对处 [C37] [N01] |

发送路径的工具检查（不属验收）：[N01]
- 真实发送脚本在演练目录上：11 个摘要全对，作业启动后停在 c0（替身目录的文件与 241 的摘要不同）[C38][C39]。[N01]
- 同一目录再发一次被拒，退出 4 [C40]。[N01]

## 2 做法

1. 前提（第 18、19 轮，只读）：[N01]
   - 241 负载 22.76，24 核，`/home` 可用 2,481,850,249,216 字节，目标目录不存在 [C41][C42][C43][C44]。[N01]
   - CL133 在 241 上的 13 个就地文件摘要与 CL133 计划一致（写进 `s07_cl133_sums.txt`，作业 c0 再核）[C45]。[N01]
   - 源码树 1,473 个文件 [C136]，按路径以 C 顺序排序后，列表摘要与 CL133 的 `src_sha256.txt` 相同 [C46]。CL133 那份文件是按别的顺序写的，直接算摘要不同，见 `records\check_src_list_s07_01.txt`。[N01]
   - 243 的 `out_h0_a/` 有场景 55 个、mapping 值全为 `scenarios`、`.runtime` 之外没有比补充 06 第 A 遍结束更新的文件；三类文件共 223,945,687 字节 [C47][C48][C49][C50]。[N01]
2. 输入（本机，`make_s07_inputs.py`）：[N01]
   - 从 dev2915.cbound.json 取出与补充 05 的 55 行逐字段相同的行，作清单 [C51]。[N01]
   - 清单式 manifest 的 sha256 一栏取第 19 轮的 243 源端摘要。[N01]
   - 计划由 CL133 计划只改 6 个键得到：dataset_mapping、expected_scene_count、output_root、scenario_root、scene_manifest、work_dir [C52]。batch_id 保持 `dev-v1`，因为记录是 dev 锚点。[N01]
   - manifest 的 `path` 字段写成驱动程序要求的 243 dev 前缀加 `scenarios/<名字>`。驱动程序在内存里把这个前缀换成计划的 scenario_root，实际读的是 241 `scenes/` 下的文件，读前核摘要、读后核 scenario_id。[N01]
3. 241 作业（第 20 轮发送，20:40:58 启动 [C53]）：[N01]
   - 拉取：照 CL133 的 rsync 方式，243 端 `nice -n 19 ionice -c2 -n7` [C54]。拉的是 `scenarios/`、summary 与 mapping，不拉 `.runtime/` 与 `production_manifest.json`。[N01]
   - 构建：CL133 驱动程序 `run_cl133_b1.py` 原样就地运行，启动方式照 `stage_b_build.sh`（env -i、线程数 1、缓存放工作目录、`python -I -B`、`nice -n 19`、CUDA_VISIBLE_DEVICES 置空），只换路径；驱动程序的严格守卫只允许写 `h5/` 与 `work/`。[N01]
   - 比较：`s07_compare.py` 读 CL133 的 `cl133_compare.py`（先核摘要 25cea6d8），按 provenance 的（scenario_id, center_objects_id）配对，再逐元素比较。[N01]
4. 未归类差异出现后，按第 3 节第 5 条停下，没有重跑，也没有改参数；之后只做了一次只读刻画（第 22 轮，第 4 节）。[N02]

## 3 结果（241，SSH #5909、#5911、#5913、#5914；243，#5910）

- 构建：状态 BUILT，55 个场景读前核摘要、读后核 scenario_id 全部通过；provenance 自检 PASS，684 组 [C55][C56]。用时 22.86 s，内存峰值 1,111,852 KB [C57][C58]。CL133 建 2,915 个场景用了 21 min 16 s [C59]。[N01]
- 新 H5 摘要 1033df33…，provenance 1ad002c8…；dev provenance 现算 06a8e24c…3173，与 REPORT_CL133 第 271 行所记首尾相同 [C55][C61][C62]。[N01]

| 项 | 读数 [N01] |
|---|---|
| dev H5 中这 55 个场景的记录 / 新 H5 记录 | 684 / 684 [C64][C65] [N01] |
| 新 H5 中缺的 dev 记录 / 新 H5 多出的记录 | 0 / 0 [C66][C67] [N01] |
| 重复身份（dev 范围 / 新） | 0 / 0 [C68][C69] [N01] |
| ego 记录（新） | 55 [C70] [N01] |
| provenance 身份与输入字段差异 | 10 条，都在 slot_object_ids [C71][C72] [N01] |
| 第一类允许差异 | 0 个位置 [C73] [N01] |
| 第二类允许差异 | 0 个位置 [C74] [N01] |
| 归不进两类的差异 | 10 条记录，3,600 个位置 [C75][C63] [N01] |
| 归不进两类的差异，按字段 | obj_trajs 2,675、obj_trajs_pos 640、obj_trajs_mask 245、obj_trajs_last_pos 40 个位置，每个字段都在这 10 条记录上 [C76] [N01] |
| 有任何差异的字段 | 只有上面 4 个历史字段；未来字段、地图字段、中心字段都没有差异 [C77] [N01] |
| group_name 变化（不属身份字段） | 684 [C78] [N01] |

10 条记录的身份（场景令牌、中心对象）是两个场景各 5 条，全部列在第 21 轮输出里 [C79]。[N01]

## 4 未归类差异的只读刻画（第 22 轮）

- 第 22 轮只读两份 H5 里的这 10 条记录与 provenance。开始前先核对 dev H5 目录列表仍与作业开始时相同 [C80]。输出只有布尔值、计数、槽位序号与记录身份，plain-text 摘要见 `records\summarize_s07_01.txt` [C81]。[N01]
- 10 条记录都只有第 13、14 两个槽位的对象不同。这两个槽位上的对象在两份 H5 里都在最后一个历史帧无效 [C82][C83]。[N01]
- 写入器对最后一个历史帧无效的对象一律把距离设成 1e10，再用 argsort 取前 15 个（`base_dataset_provenance_cl133.py` 第 627 至 630 行）[C84][C85]。所以这两个槽位上的对象距离相等。[N01]
- 在最后一个历史帧有效的槽位，10 条记录的对象全都相同 [C83]。[N01]
- 两个场景的情况不同：[N01]
  - 场景 6652…：5 条记录的有效对象集合相同，只是第 13、14 两槽的顺序互换 [C86]。[N01]
  - 场景 efe8…：5 条记录的有效对象集合不同，各有 1 个对象只在 dev 里、1 个只在新 H5 里 [C87]。这一点是对象集合的差别，不止顺序。[N01]
- 两份 H5 都有的对象，在 6 个按槽位排的字段上逐行相等，10 条记录全部如此（含两个未来字段，只比相等）。其余字段 10 条都没有差异 [C83]。[N01]

## 5 读法

- 这 10 条记录的差异来自距离并列对象的取舍与先后。它与第二类允许差异同属并列排序，但不在第二类的定义里：第二类只说 `map_polylines`。场景 efe8… 还多了一层：进入 15 个槽位的对象本身不同。按第 3 节第 5 条，我不给它们归类，停下报告。[N02]
- 推断，未直接验证：并列的先后来自场景文件里 `/tracks` 字典的键序。依据有三：[N03]
  - 写入器按 `tracks.items()` 的顺序登记对象（第 179 行）[C88]；[N03]
  - 补充 05 的第 13 轮读到，重转场景与 dev 场景的 `/tracks` 键序在 55 个文件里都不同 [C89]；[N03]
  - 两台机器是同一台 241，CPU 排序内核相同。[N03]
  - 我没有打开 dev 场景文件去核对这两个场景的键序：dev 场景目录在 `/mnt/evo` 下，不在本件的读范围内。[N03]
- 对 7b 第 9 项的影响（推断，供把关方判断）：[N03]
  - 负责人 20:10 同意“场景键序造成的字节差”可以允许 [C90]。本件显示，这种键序差会传到 H5 记录：55 个场景里有 2 个、684 条记录里有 10 条受影响 [C75]。[N03]
  - 留出转换已定为设 `PYTHONHASHSEED=0`，同一条链两遍逐字节相同（补充 06）[C91]。所以留出 H5 在固定种子下应能再造。[N03]
  - 用留出 H5 和 dev H5 做跨集比较时，会碰到这类并列取舍的差别 [C75]。这里有一个判断，交把关方或负责人：要不要给它定第三类允许差异，或者另定判据（例如“只在最后一个历史帧无效的槽位上不同，其余对象逐行相等”）。[N03]

## 6 申报与工程记录

- **时间。** 第一次工具调用是 20:20:02 [C92]，计划里写的“20:15 读补充起”早了 5 分钟，估计不受影响。作业 20:40:58 启动、20:46:07 结束；其中对 23 GB dev H5 算摘要用了 248 s [C53][C35]。到交付约 1 小时，在 5 小时内。[N01]
- **改过的草稿：**[N01]
  - `s07_job.sh` 在开发演练 dev1 之后改过一次：文件数期望从写死的 57 改为“摘要表行数”。dev1 记录留着。dev2、f1 与 241 用的是改后的同一份 88b93ab0 [C93]。[N01]
  - `s07_slotdiag.py` 在本机冒烟测试第一次报错后改过一次：字段缺失时计数，不再抛错。发到 241 的是改后的 9092936e [C94]。[N01]
- **记录名出现在会话里一次。** 20:23:28，我在本机用 `head -c 600` 查看 `scripts\s05_rows.json` 的格式，把其中第一行（一条 dev 录制的 recording_id 与成员路径）未经过滤打印进了会话 [C95]。[N01]
  - 这违反“任何命令的输出若出现形如录制名的条目，按名字过滤挡下”。[N01]
  - 内容是 dev 清单的一行，不是留出材料；没有写进任何文件或记录。[N01]
  - 之后看这类文件只用 `grep -o` 列键名。[N01]
- **其他会话的 SSH 记录。** 20:24:31 我读了别的会话写的 `ssh_log\5908_10.4.42.241\meta.json`，只为确认 241 的地址写法 [C96]。[N01]
- **扫描标记。** `s07_job.sh` 第 3 行的注释里有 “sudo” 这个词，被拒绝词扫描标出 [C97]。作业不调用它；发送脚本 `r20_241_launch.sh` 里这个文件是 base64，扫描 0 处 [C97]。[N01]
- **约束遵守情况：**[N01]
  - 241 只在 `/home/thsxw/cl968_h5rehearsal/` 下写。作业结束时 `du -sb` 读数是：场景 223,953,879 字节，H5 目录 468,696,205 字节，work 160,999 字节，其余 750,662 字节（同一条 du 命令里已计过的子目录不重算）；合计 693,561,745 字节 [C98][C132][C134][C133]。[N01]
  - 现行 dev H5 只读，没有用 sudo，没有动其他进程。[N01]
  - 构建与比较都没有占 GPU（CUDA_VISIBLE_DEVICES 置空）；每轮先执行 `nvidia-smi` 与 `free -g`。[N01]
  - 243 只读 `cl968_rehearsal/`，没有解开压缩包成员，没有打开切分清单；输出都经过录制名过滤，`scan_rec_tokens` 在 16 个记录与输入文件里计数 0 [C99]。[N01]

## 7 前提文件节

底单由共用扫描脚本生成：`records\scan_session_08.txt`，覆盖从读补充 07 起的 104 次工具调用 [C100]。之后的调用（摘要脚本、本报告与提交检查）不在其中。[N01]

| 行 | 标记 | 支撑 [N01] |
|---|---|---|
| 补充 07 与回执；把关记录 `GATE_CL968_SUPP06.md`；负责人 20:10 消息；第 9 项草稿；统筹转告 19:51；派发第 22 行 [C09] | 前提 | 第 0 节 [N01] |
| `REPORT_CL133.md`；CL133 `tools\run_cl133_b1.py`、`cl133_compare.py`、`accept_cl133.py`、`base_dataset_provenance_cl133.py`、`list_403.py`、`diag_map.py`、`diag_full.py`；`deploy\stage_b_build.sh`、`stage_a2_import.sh`、`stage_a_sources.sh`、`stage_c_accept.sh`、`plan_cl133_b1.json`、`code\run_full_autobot_h5.py`；`tools\step1_transfer.sh`、`STEP1_TRANSFER.md`；`evidence\step2\src_sha256.txt`、`E_sha256.txt` | 前提 | 第 2 节的做法、第 3 节的两类定义与比较方法、第 4 节的代码行 [N01] |
| `deploy\inputs\dev2915.cbound.json`、`scripts\s05_rows.json`、`records\r19_243_console.txt` | 前提 | 清单、manifest 与拉取摘要的来源 [N01] |
| 补充 05、06 的报告；`ACCEPTANCE_PLAN_CL968_S06.md`；`scripts\s06_treesnap.py`、`s06_treecmp.py`、`make_r15_script.py`、`r15_243_launch.sh.in`、`r17_243_mplcache.sh`、`r1_241_env.sh` | 前提 / 背景 | 第 5 节键序依据；X1 沿用；其余是格式参考 [N01] |
| SSH #5909-#5914 与 `records\r18`-`r22` 控制台 | 前提 | 第 1 至 4 节 [N01] |
| `records\rehearse_s07_wsl_f1.txt`、`make_s07_inputs_01.txt`、`make_r20_01.txt`、`make_r22_01.txt`、`plan_digest_s07.txt` | 前提 | 第 1 节应失败情形、输入与发送路径、计划摘要时间 [N01] |
| `records\rehearse_s07_wsl_dev1.txt`、`_dev2.txt`、`slotdiag_smoke_wsl_01.txt`、`_02.txt`；`ssh_log\5908_10.4.42.241\meta.json` | 背景 | 第 6 节 [N01] |
| `ssh_log.py`、`scan_session.py`、`scan_rec_tokens.py`、`scan_deny_s05.py`、提交检查、WSL | 工具 | [N01] |

应有却不存在：这两个场景在 dev 场景文件里的 `/tracks` 键序读数（不在读范围内），所以第 5 节的原因是推断。[N02]

## 8 破坏性命令扫描

扫描标出的调用 [C100]：[N01]
- 写本任务 `scripts\`、`records\`、`s07_inputs\`、`rehearse_s07_inputs\` 下的新文件与本计划；[N01]
- 把输出重定向到 `records\` 下的新文件；[N01]
- 发送 SSH。[N01]

241 上只在 `/home/thsxw/cl968_h5rehearsal/` 下建 `inputs/`、`run/`、`scenes/`、`h5/`、`work/`、`tmp/` 并写入；243 上没有写入。演练在本机 WSL 的 `/tmp` 下。没有删除，没有改动交付过的文件。[N01]

## 9 文件

- 计划：`ACCEPTANCE_PLAN_CL968_S07.md` [C18]。[N01]
- 241 上运行的：`scripts\s07_job.sh`、`s07_compare.py`、`s07_p1check.py`、`s07_p2check.py` [C93][C101][C102][C103]，以及沿用的 `s06_treesnap.py`、`s06_treecmp.py`。[N01]
- 发送的 `r20_241_launch.sh` 由 `make_r20_script.py` 用 `r20_241_launch.sh.in` 生成 [C104][C105][C106]。[N01]
- 只读轮：`r18_241_survey.sh`、`r19_243_sums.sh`、`r21_241_status.sh` [C107][C108][C109]；`r22_241_slotdiag.sh`（由 `r22_241_slotdiag.sh.in` 生成）与 `s07_slotdiag.py` [C110][C111][C94]。[N01]
- 输入：`s07_inputs\s07_rows.json`、`manifest_s07.json`、`s07_pull_sums.txt`、`plan_s07.json`、`scripts\s07_cl133_sums.txt`，由 `make_s07_inputs.py` 生成 [C112][C113][C114][C115][C45][C116]。这两份 json 含 dev 录制名，只在本机与 241 的文件里，没有打印。[N01]
- 本机演练：`rehearse_s07_wsl_r2.sh` [C117]；替身目录 `rehearse_s07_inputs\`：`standin_driver.py` 标明 STAND-IN [C118]，`build_fixture.py` [C119]。[N01]
- 检查工具：`check_src_list_s07.sh`、`summarize_s07_records.py` [C120][C121]。[N01]
- 原始输出：`records\r18`-`r22` 控制台 [C122][C123][C124][C125][C126]，SSH 记录在 `cl131_post_seed2_tools\phase_b\ssh_log\`。[N01]
- 检查与演练输出：`records\rehearse_s07_wsl_f1.txt` [C127]、`scan_deny_s07_01`-`04.txt` [C128][C129][C97][C130]、`scan_rec_tokens_07.txt` [C99]、`scan_session_08.txt` [C100]、`summarize_s07_01.txt` [C81]。[N01]
- 241：`/home/thsxw/cl968_h5rehearsal/` 原样留着（场景 223,953,879 字节，H5 目录 468,696,205 字节）[C98][C132]，删不删由负责人定。[N01]

本报告交付后停下，等把关方的决定。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用变体，不是取代关系，按记录不用它

```claims
C01 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_07_CL968_H5_PRECHECK.md | b8f7c116ac3952e73eee2c367ed4155760608542e806bead1de7343071795d3a
C02 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP06.md | ca0412e990d20057914e927e618bd99d56a70f065e3dd2ea2d88954a31070dc4
C03 | line | T5\cl968_heldout7b_cl965_supp01\CLAIMS_SUPPLEMENT_07_CL968_H5_PRECHECK.txt | 2 | contains "b8f7c116ac3952e73eee2c367ed4155760608542e806bead1de7343071795d3a"
C04 | line | T5\cl968_heldout7b_cl965_supp01\CLAIMS_SUPPLEMENT_07_CL968_H5_PRECHECK.txt | 29 | contains "RESULT: PASS"
C05 | line | T5\cl968_heldout7b_cl965_supp01\OWNER_MESSAGE_2026-12-05_2010.txt | 3 | contains "尽量5小时内"
C06 | sha | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING.md | 5888ed279b00914e42a66a34570bd41849557a140b67475e8075be4e1369f7ac
C07 | line | T5\cl968_heldout7b_cl965_supp01\COORD_RELAY_2026-12-05_1951.txt | 5 | contains "不经 lab drive"
C08 | line | T5\cl133_dev_to_241_and_783\REPORT_CL133.md | 9 | contains "/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5"
C09 | line | T5\cl968_heldout7b_cl965_supp01\DISPATCH_CL968_H5_HOST_PRECHECK.md | 22 | contains "不打开开发集 H5 与任何标签表"
C10 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_07_CL968_H5_PRECHECK.md | 16 | contains "dev_cl133/h5_b1/0.h5"
C11 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_07_CL968_H5_PRECHECK.md | 30 | contains "比较只输出计数、字段路径与记录身份"
C12 | line | T5\cl133_dev_to_241_and_783\deploy\stage_b_build.sh | 4 | contains "envs/unitraj_cu128/bin/python"
C13 | line | T5\cl133_dev_to_241_and_783\deploy\plan_cl133_b1.json | 47 | contains "isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch"
C14 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_07_CL968_H5_PRECHECK.md | 15 | contains "源码目录加导入路径，不改环境"
C15 | line | T5\cl133_dev_to_241_and_783\REPORT_CL133.md | 35 | contains "651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7"
C16 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r18_241_console.txt | 116 | contains "[list top rc 0]"
C17 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r18_241_console.txt | 118 | contains "55"
C18 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\ACCEPTANCE_PLAN_CL968_S07.md | be64dae1c99bd6f061f954afbdd02a910a62f802a6e013d3967d55b7976c4a6f
C19 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\plan_digest_s07.txt | 1 | contains "2026-12-05 20:39:09"
C20 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\plan_digest_s07.txt | 2 | contains "be64dae1c99bd6f061f954afbdd02a910a62f802a6e013d3967d55b7976c4a6f"
C21 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_session_08.txt | 89 | contains "080 2026-12-05T12:39:13"
C22 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 79 | contains "new H5 groups 684; ego records 55 (distinct 55, duplicated keys 0)"
C23 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 82 | contains "premise: scenes 55; metadata.sdc_id == ego 55; metadata.scenario_id in list 55"
C24 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 83 | contains "P1 VERDICT: PASS"
C25 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s07_wsl_f1.txt | 408 | contains "P1 VERDICT: FAIL"
C26 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\summarize_s07_01.txt | 6 | contains "receipt base_dataset module /home/thsxw/cl133/code/base_dataset_provenance_cl133.py"
C27 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 76 | contains "P2 VERDICT: PASS"
C28 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s07_wsl_f1.txt | 418 | contains "P2 VERDICT: FAIL"
C29 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s07_wsl_f1.txt | 428 | contains "P2 VERDICT: FAIL"
C30 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 89 | contains "P3 same pair: SAME; mismatched pair: DIFFERENT with 16 field paths"
C31 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 90 | contains "P3 VERDICT: PASS"
C32 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s07_wsl_f1.txt | 432 | contains "P3 VERDICT: FAIL"
C33 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 138 | contains "X1-CL133 VERDICT: PASS"
C34 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 139 | contains "X2-DEVDIR VERDICT: PASS"
C35 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 86 | contains "ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa match (248 s)"
C36 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r20_241_console.txt | 183 | contains "OK lines 57; files under scenes 57"
C37 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s07_wsl_f1.txt | 365 | contains "pull: digest or count mismatch"
C38 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s07_wsl_f1.txt | 398 | contains "payload lines ok 11; BAD lines 0"
C39 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s07_wsl_f1.txt | 401 | contains "c0: CL133 file digest mismatch"
C40 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s07_wsl_f1.txt | 404 | contains "second launcher rc 4"
C41 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r18_241_console.txt | 21 | contains "22.76 23.68 30.92"
C42 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r18_241_console.txt | 22 | contains "nproc 24"
C43 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r18_241_console.txt | 34 | contains "2481850249216"
C44 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r18_241_console.txt | 37 | contains "absent: /home/thsxw/cl968_h5rehearsal"
C45 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s07_cl133_sums.txt | 25e1c42a4a534e1704fcd904c6246a1341cce36514e9fede3dc1c52684910392
C46 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\check_src_list_s07_01.txt | 4 | contains "SRC LIST VERDICT: SAME"
C47 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r19_243_console.txt | 26 | contains "scenarios/*.pkl 55"
C48 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r19_243_console.txt | 32 | contains "values {'scenarios': 55}"
C49 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r19_243_console.txt | 28 | contains "newer than run06/convert_end_a.txt: 0"
C50 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r19_243_console.txt | 29 | contains "223945687"
C51 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\make_s07_inputs_01.txt | 4 | contains "picked 55 (all equal to their cbound row)"
C52 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\make_s07_inputs_01.txt | 9 | contains "plan keys changed: dataset_mapping, expected_scene_count, output_root, scenario_root, scene_manifest, work_dir"
C53 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r20_241_console.txt | 36 | contains "job pid 3497832 launched 2026-12-05 20:40:58"
C54 | line | T5\cl133_dev_to_241_and_783\REPORT_CL133.md | 199 | contains "nice -n 19 ionice -c2 -n7"
C55 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\summarize_s07_01.txt | 2 | contains "build status BUILT; scenes 55; scene reads verified 55"
C56 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\summarize_s07_01.txt | 3 | contains "provenance check PASS; h5 groups 684"
C57 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 35 | contains "0:22.86"
C58 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 36 | contains "1111852"
C59 | line | T5\cl133_dev_to_241_and_783\REPORT_CL133.md | 52 | contains "21 min 16 s"
C60 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 101 | contains "new_records: 684"
C61 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 87 | contains "06a8e24cda9a623c5c0ded4a8622e1837abcf58184be564c848903185f8e3173"
C62 | line | T5\cl133_dev_to_241_and_783\REPORT_CL133.md | 271 | contains "06a8e24c"
C63 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 133 | contains "STOP: differences outside the two allowed classes"
C64 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 100 | contains "dev_scope_records: 684"
C65 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 101 | contains "new_records: 684"
C66 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 106 | contains "missing_in_new: 0"
C67 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 107 | contains "extra_in_new: 0"
C68 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 102 | contains "dev_scope_duplicate_identities: 0"
C69 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 103 | contains "new_duplicate_identities: 0"
C70 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 109 | contains "ego_records_new: 55"
C71 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 122 | contains "provenance_identity_field_diffs: 10"
C72 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 123 | contains "{'slot_object_ids': 10}"
C73 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 118 | contains "class1_positions: 0"
C74 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 120 | contains "class2_positions: 0"
C75 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 117 | contains "unclassified_records: 10"
C76 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 126 | contains "'obj_trajs': {'positions': 2675, 'records': 10}"
C77 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 125 | contains "{'obj_trajs': 10, 'obj_trajs_last_pos': 10, 'obj_trajs_mask': 10, 'obj_trajs_pos': 10}"
C78 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 124 | contains "group_name_changed: 684"
C79 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 127 | contains "unclassified_record_ids_first50"
C80 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r22_241_console.txt | 22 | contains "dev H5 dir listing equals devdir_pre.txt: yes"
C81 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\summarize_s07_01.txt | e39b03a2729dc38283aeda38eb4ce468f50f9534f3b2ee129aad0e582e37ab4b
C82 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\summarize_s07_01.txt | 8 | contains "differing slots 13,14"
C83 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\summarize_s07_01.txt | 18 | contains "common_ids_rows_all_equal_records 10; differing_slots_all_invalid_at_last_frame_both 10; no_other_field_differs 10; records 10; valid_at_last_frame_slots_same_ids 10; valid_id_sets_equal 5"
C84 | line | T5\cl133_dev_to_241_and_783\tools\base_dataset_provenance_cl133.py | 629 | contains "object_dist_to_center[obj_trajs_mask[..., -1] == 0] = 1e10"
C85 | line | T5\cl133_dev_to_241_and_783\tools\base_dataset_provenance_cl133.py | 630 | contains "topk_idxs = np.argsort(object_dist_to_center, axis=-1)[:, :max_num_agents]"
C86 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\summarize_s07_01.txt | 12 | contains "scene 6652327d14505c54 center ego; differing slots 13,14; valid id sets equal True; ids only in dev 0, only in new 0"
C87 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\summarize_s07_01.txt | 17 | contains "scene efe8ee964e3d5234 center ego; differing slots 13,14; valid id sets equal False; ids only in dev 1, only in new 1"
C88 | line | T5\cl133_dev_to_241_and_783\tools\base_dataset_provenance_cl133.py | 179 | contains "for k, v in tracks.items():"
C89 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r13_243_console.txt | 75 | contains "order /tracks: 55"
C90 | line | T5\cl968_heldout7b_cl965_supp01\OWNER_MESSAGE_2026-12-05_2010.txt | 4 | contains "同意"
C91 | line | T5\cl968_heldout7b_cl965_supp01\GATE_CL968_SUPP06.md | 23 | contains "PYTHONHASHSEED=0"
C92 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_session_08.txt | 10 | contains "001 2026-12-05T12:20:02"
C93 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s07_job.sh | 88b93ab0d9418e9c24666e4a632084e563b0df839eb1616f5da2e3fa57a6e24a
C94 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s07_slotdiag.py | 9092936e299074113ec45176ecd5357befdf5fa582889e4bd8cf734d8f2c2c32
C95 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_session_08.txt | 32 | contains "023 2026-12-05T12:23:28"
C96 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_session_08.txt | 181 | contains "5908_10.4.42.241/meta.json"
C97 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_deny_s07_02.txt | 31cdd5cef4e9382c5b54ea8dde3e1324db75dec0b818bf6cfb3a3ff4107f7d3e
C98 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 145 | contains "223953879"
C99 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_rec_tokens_07.txt | e57029b7da2b0a59f92634027b3b98bb7628d04c657744916c115e049076fc8d
C100 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_session_08.txt | 0d1075be4c3b76b3cb96457fbeb3c23c2b3b0cf32f4cec316ec655f7eeab8ec7
C101 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s07_compare.py | a4c28e8bea1ffe17c39cf2e3355f53aac9412b78bb5304166fcb8abd2aba7e0a
C102 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s07_p1check.py | 931e1099475c72efa5cb195f3058500e1cc9aa21818e46691c03600c9f09cb9f
C103 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s07_p2check.py | 109ec956ad33dcd5002c720ce51856bac1e676f9d81c23429c9d5c7c715bada7
C104 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r20_241_launch.sh | 9782ebf3ddcdd8a8bf8e38466ff67b254a4b66269f2c32f0c3c5884c1473cae7
C105 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\make_r20_script.py | 2ca71f771a2fd4c61d2be80e828db1c2e7e7d8d5601a2ab84b23278bf0baefb7
C106 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r20_241_launch.sh.in | 1a9825fc0b355db283dfd946969a4f3751ba0bd698d89f698e8b8edf6a55a997
C107 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r18_241_survey.sh | 2cd0e91db2065bb7502b5ae8b6f4a3dbbcc38d0d746292d0332ad98b35cf8f66
C108 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r19_243_sums.sh | 777246d6819e34dd6e948ee202bb2dae7075c056a212bfef82a7410be02b3570
C109 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r21_241_status.sh | 8c7133554e258f1f33d4df0f2694a40598124b59e179732d87cbce2da2137978
C110 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r22_241_slotdiag.sh | 4feaef4a8bcd25315f8a752546e7e067790af2374b5a2230f94626c644b43c28
C111 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r22_241_slotdiag.sh.in | 536cf7e68c16970786b8be310765403ca1e5df8c2bf9dcb63a3cdd9fe908138f
C112 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\s07_inputs\s07_rows.json | 179a585896bc8bca33b1c88d60285faf91b774aee25b3cfcddd64e4711963210
C113 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\s07_inputs\manifest_s07.json | f008007e4b8ceb31fedc8c4dfb553aad0c77076b257b8f0201bb8f6f7f57612c
C114 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\s07_inputs\s07_pull_sums.txt | a55f7270b0cc86813082e464182befdf79df1236d54258e86dcad4804bae38cd
C115 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\s07_inputs\plan_s07.json | 110eb73e66a7aa38e665478f5f8f370d74562f88d014364070da431b6430628e
C116 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\make_s07_inputs.py | ed434275b89fe2b03d38212b62afab54ce9ae494ca8b60a6727372fc80efdcda
C117 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\rehearse_s07_wsl_r2.sh | d42e45bf5f3296899106b33742006fae461316666f0db81afb8c6bf6efd434ba
C118 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\rehearse_s07_inputs\standin_driver.py | 1 | contains "STAND-IN"
C119 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\rehearse_s07_inputs\build_fixture.py | 40e3882e0da76d547484d3ccd974d1d1bb9db82b5dcd683faad294a923986e95
C120 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\check_src_list_s07.sh | a17239633ebab843a964b45004eda9e87fc8f1299ebf7020723d004aac9bb60f
C121 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\summarize_s07_records.py | 782ad9a390c2e301e49e1ef5f5774dab6e58211e9bb677cac06384c347e9aa6d
C122 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r18_241_console.txt | 550ff0ddec1589708a87f1278f3e732d79ec1538d9e9f4f48170c2e108274632
C123 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r19_243_console.txt | 4df3065b20dfa53888482727b4218a8c7f1655efdf5ba36efef255a49db08323
C124 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r20_241_console.txt | 5b3ddc571bfae37732b50e2c80a21e48f09dcf882681629eefca124fc6922246
C125 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | f2879a4f7bab260b6956b29789c4127a3e86b664d45377382705d49490d2cf00
C126 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r22_241_console.txt | 4d96b85eecbdb70605c253d24669bb80e7a62da3fb7c969c16df33b26731988c
C127 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s07_wsl_f1.txt | 16f979ea916c925b928a6d489d56dc18a35779998ac85f51b4a972410d20e49f
C128 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_deny_s07_01.txt | 19904375ad1b8be7de188b4a831a29e730428c2716b69be554aa350bc60aae2d
C129 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_deny_s07_03.txt | c9e6e08c7474fbfe4c71edff118f95b5369d111ef2ed4ab7a8abd1f5e4dd4cc6
C130 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_deny_s07_04.txt | 76f7d70a21d1b98be6b4e62d093ff5c754cef6e64a664c45270871913923f570
C131 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C132 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 146 | contains "468696205"
C133 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 148 | contains "750662"
C134 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 147 | contains "160999"
C135 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r20_241_console.txt | 86 | contains "snapshot: dirs 227, files 1520"
C136 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\check_src_list_s07_01.txt | 3 | contains "round 18: src lines 1473"
N01 | nocode | 执行方的读数出处、申报与工作记录；不是对代码行为的断言
N02 | nocode | 判定与停下的位置，以及对指示的读法；不是对代码行为的断言
N03 | nocode | 由读数推出的读法与对 7b 的影响，标为推断或未查
```
