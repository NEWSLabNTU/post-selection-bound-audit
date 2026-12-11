# CL107 r5：按跨家族复审 v6 修正（只做本地工作）

工作目录 `D:\Codex\2026-10-23\task-5\cl107_formal_v3\`。复审原文在 `cl108_cross_review\cross_review_06\response.md`（`1360a2c7…`），先核 SHA，再逐条对照原文修改。
规则：不连服务器，不发 SSH；`cl104_repack\`、`cl98_server_test_d0_tools\`（含 rev10 入口）只读，不改。改动前先备份当前版本（清单 `24c972b6…`）。

## 必改
1. **P3（BLOCKER）PSS 采样有效性**，改 `job_prerun.py`：
   - `_PssSampler.loop` 捕获任何异常，记下异常文本并停止采样。不允许线程静默死掉。
   - `record()` 增加三项：`error`、`expected_min_samples = max(3, floor(wall_s / interval) − 1)`、`valid`。`valid` 为真的条件：没有异常，线程一直运行到 `stop()`，`incomplete == 0`，且 `samples ≥ expected_min_samples`。
   - `workers_verdict`：workers 2 和 4 两次中任一次 PSS 记录 `valid` 不为真，结果都是 `inconclusive`，并写明原因。只有两次都有效，才进入原来的比较规则。规则写进 docstring 和 `PRERUN_REQUEST_DRAFT.md`。
2. **E3 生成器的标志**，改 `make_addendum.py`：
   - `v3_freezable` 改名为 `evidence_complete`，含义只是「证据齐全」。
   - 另加逐根的 `evidence_valid`，要求：summary 和 verdict 都是 `passed is True`，`problem_count == 0`，root 和 mode 对得上；任何一根不满足就停下，不生成表。
   - 共享的 order-only 只单独核一次：读 read_05 的 `order_only.jsonl`，SHA 必须是 `5aa2b4b5…`，`passed` 为真，行数 705,832，0 处不一致。表中写明是「一次共享结果」。
3. **C1 与 P1(1) 加日志和源码审计**：
   - `job_prerun.py` 的身份核对子进程额外记录：解析后的 `train_shuffle`；loader 的 sampler 与 batch_sampler 类名；`getattr(loader, 'in_order', None)` 以及 torch 版本；dataset 的完整类继承链（`type(ds).__mro__`）；`collate_fn` 的限定名。这些只做记录，不作判定。
   - 另写 `SOURCE_AUDIT_C1_P1.md`，只做静态审计，不改代码，逐条给出文件、行号和 SHA：
     - (i) `train_entry.py` 里 `seed_all`、`build_dataset`（含 base_dataset 第 528 行打乱）、模型构建三者的先后顺序。模型构建若在数据集打乱之后，就写明「模型构建不可能影响数据顺序」；若在之前，就停下报告。
     - (ii) 实际 dataset 类（含 `IdentityTrackingDataset` 包装）和 collate 路径中，有没有任何 `random`、`np.random`、`torch.rand*`、`torch.randperm` 或 worker_init 相关调用，有就列出每一处。
     - (iii) 申请 v3 里 `train_shuffle` 的值，以及它对 sampler 类型的决定。
4. **P2 启动前核对预跑**：新写 `check_launch_vs_prerun.py`，输入是预跑结果文件（路径加 SHA）和正式 v3 的启动材料。
   - 预跑结果必须同时满足：身份核对通过，且 `workers4_confirmed`。
   - 对比预跑实际测过的根表和配置与启动时的根表和配置。只允许以下差异：每根 basis 的签字版 SHA，冻结记录或 frozen 清单中按 a4 规则在启动时生成的字段，`MADE_AT_START` 标记。其余任何字段（根、artifact 或 file_list 的 SHA、顺序相关配置、源码绑定、workers）不同，就判定失败。
   - 在申请 v3 中把它写成启动前的必做步骤，输出结果附在批准材料里。不改 `run_formal_v3.py` 的检查逻辑。
5. **措辞**：
   - E1：补充中「只有 h5_path 不同」改为「h5_path 为绝对路径并解析到对应的新 0.h5，其他字段不变」。
   - E2：在补充中加一句：字节比较的对象是数据集的逻辑值字节（变长字符串比较带长度前缀的元素内容），不是 HDF5 原始存储字节。
   - A1：在补充末尾预写签字段落草稿，说明三点：签字只是在「内容等价」这一范围内接收所列的新文件；原有的接收条件保留（0001、0008 为残余接收）；签字不证明第 ③ 环，也不授权训练。
   - P4：`PRERUN_REQUEST_DRAFT.md` 中「不碰旧运行目录」改为「不修改旧运行目录、不加载其 checkpoint，只读取已绑定的旧 manifest」。
   - P1(2)：在申请和预跑申请中写明，预跑只证明数据集索引序列的身份，不重新哈希 H5，文件字节由正式入口核对。
6. **评估侧登记草稿**：新建 `EVAL_SIDE_REGISTRATION_ADDENDUM_v0_DRAFT.md`。原样收录复审中 (a) V1 和 (c) V3 的 Minimal wording，连同各自的说明（V1 的「observed over the evaluated action set」，V3 的「vehicle-day 分组不能消除共享车辆/日期依赖」）；(b) 写「不加入，理由见复审 V2」。文件头标明「待用户裁定，未冻结」，不要写成已登记。

## 测试（只加这些）
1. P3：
   - 采样线程抛出异常 → `inconclusive`；
   - `incomplete > 0` → `inconclusive`；
   - 样本数低于 `expected_min_samples` → `inconclusive`；
   - 两次都有效且满足原规则 → `confirmed`；
   - 两次都有效但 workers 4 更慢 → `not_confirmed`。
2. E3：
   - 证据齐全，但有一根 verify 失败 → 停下；
   - order-only 的 SHA 不符 → 停下。
3. P4 脚本：
   - 只有允许的差异 → 通过；
   - 任一根的 artifact SHA 不同 → 失败；
   - workers 不同 → 失败；
   - 预跑结果为 `inconclusive` → 失败。
4. 重跑原有第 1–4 项。

## 交回
- 新的 `FINAL_SHA_CL107.txt` 及其 SHA。
- 本轮 diff。
- `SOURCE_AUDIT_C1_P1.md` 全文。
- 测试输出的末尾几行。
- 新的预跑启动 stdin SHA。
- 复审各条（P3、E3、C1、P1、P2、E1、E2、A1、P4、V1–V3）的处理情况对照表，写明改了哪个文件、哪一行。

不申请启动。遇到以下情况就停下报告：静态审计发现模型构建早于数据集打乱，或数据路径中有随机调用；修复需要改 rev10 或 `run_formal_v3.py` 的检查逻辑。
