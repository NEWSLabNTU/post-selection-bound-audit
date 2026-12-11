# Claude 复审请求 — 非有限步方案 A 与历史占用收尾

合同 `SF-OBS-BOUNDARY-20261026-v1`。请记录审查者身份、模型家族、是否 fresh、blocking 和 non-blocking。交付是本地候选，预注册具体文本和占用写入分开批准。

## 1. AMENDMENT 与精确预注册草案

- 派发 SHA-256 `752a8e1a5ce581c34c5c67a5aad437c3b853e2dca6c1298cfb99c2cb9f331b9c`。用户原文「向原版对齐」摘录 SHA-256 `72f02e6fe85d76828691eda53151b215915786040a1327a532fa1f084f699675`。
- `aris-handoff/AMENDMENT_REQUEST.md:662` 已改为「用户已选方向 A，待批准具体文本」。完整条目 diff 在 `NONFINITE_ALIGN_AMENDMENT_DIFF_V1.patch`，SHA-256 `88d1a5b82372babe9d197f38ce6f62e93c4f91ebcbb49fe111009a25f146235a`。
- `NONFINITE_ALIGN_PREREG_DIFF_DRAFT_V1.patch` 只新增 `/unresolved/training_updates_optimizer_scheduler_precision/decision/nonfinite_step_handling`，SHA-256 `3714a3f82b02f5629ae1a628f785f5e1c6cd14148d2f9e8a72c9a0a00dbe9e0e`。真实预注册基线 `d9d617a75a55c6161451d46f799bd632b14bcb7080d90b3b821051d6fff99809`。内存候选为 `b321a1e4452d4c37160fe56ab17607cc62368e0ab1a423e277081961bf1171b6`，插入外字节一致。证据 `NONFINITE_ALIGN_PREREG_DIFF_EVIDENCE_V1.json`。
- A1 的原版证据来自捕获的 `history_audit/run02/scan/exports/train_wf.py:35–47` 和两套 WSL 环境的 `pytorch_lightning/plugins/precision/precision.py:163–166`。本机同款安装文件独立核对 SHA-256 `9651372ff90383370474c5d0a8c3d0cbff7c19c7fb50608126e71da2cb731c70`。第 14,676 步记录 SHA-256 `8afa09120160206e4b2d48c495ae36e037ef8d9fdd063786125835bb6a916795`，`gradient_norm_before_clip="inf"`，`nonfinite_gradient_parameters=[]`。
- 建议在 v1 内显式修订已登记的更新规则。合同 §1 和 §9 的冻结核心、预算公平、选择规则和失败记账可保持原样。Claude 向用户提出选项时说「形成新版本合同」，请复核两者的区别。版本选择和写入均待用户决定。K 写入先例提供的是机械写入控制。旧 raw 失败保留。codec-1 的验收及复用条件保留，已有 codec 是独立登记的 Adam/batch 128、无 norm-5 裁剪，未来如要给该训练增加裁剪或调度须另行登记。

## 2. 本地训练候选

| 新版本 | 复审重点 |
| --- | --- |
| `formal_s6_train_v4.py` | 沿用 v2 的 seed、批次、FLOPs 和验证函数。每步拒绝非有限 loss 和梯度元素。元素有限时，原样调用 norm 5 的 PyTorch 裁剪。只有总范数溢出为正无穷才生成清零证据，优化器和 scheduler 均照常推进。float64 只用于清零前的 top-10 参数范数证据。 |
| `formal_training_boundary_v9.py` | 继承 v5 的角色、工具、设备、时间、产物和正式 U 校验，增加精确预注册规则检查和新模块 pin。旧预注册会拒绝。 |
| `formal_training_run_v9.py`、`formal_calibration_run_v8.py` | 分别接正式 S6 和 A4 raw/output_only 的入口。清零记录逐次写到任务输出目录的 `gradient_norm_zeroed.jsonl`，计入已有产物上限。成功 provenance 记录次数、事件、日志 SHA 和大小。受控失败带此前计数，已经落盘的证据保留，产物未晋升。 |

本机 WSL 同款 conda Python 3.9.25、PyTorch 2.7.1+cu128，`-I -B`，`CUDA_VISIBLE_DEVICES=`。7 项 CPU 合成测试通过。有限路径与 v2 的 checkpoint 张量、损失、验证、LR 和 FLOPs 报告逐位一致（时间和新证据字段除外）。溢出路径的梯度、参数、AdamW 状态和 OneCycle 状态与 Lightning 及直接 PyTorch 调用逐位一致。另验了非有限 loss、NaN、±inf、真实训练循环上的继续与失败、日志落盘及旧 prereg 拒绝。

整包 Lightning 导入受本机 `torchvision::nms` 缺失阻断。对照测试通过 AST 执行同款安装中原样的 `Precision.clip_grad_by_norm` 和继承的 `main_params` 方法，避免加载无关包依赖。原始文件及行号都在 `test-evidence/NONFINITE_ALIGN_V1/WSL_TRAINER_WORKER_FINAL.txt`。GPU 数值和资源开销仍待后续获批时核对。现有部署包和回传清单的 pin 仍指向历史版本，后续若部署新版需单独交付绑定，含清零日志的产物约定。

## 3. Occupancy 收尾

**N11。** 用同款 WSL Python 运行 supervisor v6 与 watchdog，真实子进程和真实 `/proc`。在故障案例中，测试钩子只安排真实退出和回收发生在读取 environ 与第二次 stat 之间。读取、分类、信号和截止由原代码执行。合成 worker 仅生成夹具文件，无 GPU 探测。第一次僵尸进程方案实测归为 unreadable，原测试输出保留。

| 情形 | Supervisor | Watchdog | 扫描 |
| --- | --- | --- | --- |
| 正常退出 | COMPLETE | NOT_NEEDED | 1 轮，unknown 0 |
| 短暂 unknown | COMPLETE | NOT_NEEDED | 8 轮，末轮 unknown 0 |
| 持续 unknown | CLEANUP_UNVERIFIED | CLEARED | 45 轮，最后一轮距 TERM 约 1.226 秒，保留既有写入余量 |

实证 `test-evidence/NONFINITE_ALIGN_V1/WSL_N11_FINAL.txt`。N12 的后续 launch 措辞继续单独处理。

**N13。** `a4_raw_replay_cleanup_apply_v1.py` 用已审 preview 的三项证据规则，绑定独立用户批准原文、清场复审 SHA-256 `a9573c810a6e75eb39931c3f24273c1df565c99390db6f29d098463d3f06981d`、本次交付复审 PASS 和写入时的精确 policy SHA。仅在本地写入，独占快照和审计，原子替换，复核目标两字段、目标外字节和全锁。其它旧 gate 不使用此工具的独占锁，实际写入必须按批准文本与其它 writer 错开。

Windows Python 3.9.13 走真实 apply CLI 的 `test-copy` 分支，验证拒绝缺授权、BLOCK、错 SHA、竞争锁、测试授权指向真实 policy，以及实际 ATTEMPT2 证据的两字段修改。保留 `N13_POLICY_COPY/RECORD` 下的快照、准备审计和提交审计。真实 policy SHA-256 `1479ef79508b62b83d2cb410dd580cb3eadaf070369d2f0e0bde657663de6f88`，真实条目仍 `LAUNCHED`，hold 有效。批准草案为 `RAW_REPLAY_CLEANUP_APPLY_APPROVAL_DRAFT_V1.md`，待本次 PASS 后再由用户批准。请以 `Verdict: PASS` 或 `结论：PASS` 独立行记录明确结论，建议复审文件名 `CLAUDE_NONFINITE_ALIGN_REVIEW_V1.md`。

附件和 SHA-256 见 `NONFINITE_ALIGN_MANIFEST_V1.json`。
