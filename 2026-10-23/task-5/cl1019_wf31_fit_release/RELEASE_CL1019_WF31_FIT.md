# 放行 CL1019：Wayformer nuPlan 31 槽第一轮，正式拟合（241 GPU1，脱离会话）[C01]

Tier 2 - 判错的代价是拟合在 241 GPU1 上跑十几到几十小时后作废，某个模式的开发标签表已经打开，要另批预留才能补跑；恢复途径：按模式结账，只补跑失败的模式，写到新的 fits 目录，不重跑 own [C02]。
Action: launch [C03]

写于 2026-12-12 13:27，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\wayformer_posttraining_ports\policy31\cl1015_convert\REPORT_CL1015_WF31_CONVERT_r2.md` 的会话 [C04]。

- **转发即为负责人签字。** 依据是 13:24 的用户指令快照 [C05]。
- **放行范围：** 拟合，mode=all，依次跑 own、additive、loso_mean 三个模式。预留是访问记录第 88、89、90 条，已写进 PC 上的访问记录，快照见 [C14]。
- **转换已完成：** 12-11 18:19:45 退出码 0，三颗都已闭合 [C07]。拟合表头摘要取自转换回执 [C08]。
- **用时：** 估计 18 到 38 小时，依据是倒排表 [C09]。
- **允许用子代理和工作流：** 代理的结论要由保存下来的脚本重新推出，才能写进交付；交付附代理工具调用的范围记录 [N01]。
- **检查纪律 v4：** `T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md`，从 `---` 一行读到末尾 [C10]。

## 0 第 0 步

- 本件旁边要有 CLAIMS 文件，末行是 RESULT: PASS，记录的摘要等于你收到的字节；否则停下 [N01]。
- 下列理由中，有文件或原始输出与之矛盾的，指出来并停下：
  - 授权、解锁、访问快照三份字节就是第 2 节列的那三份；
  - 运行包与配置和转换时相同；
  - 241 上的输出根里已有 labels，且没有 fits 目录 [N01]。

## 1 第 1 步：241 只读前提（一次查完，全部满足就接着做第 2 步，不用回来问）

1. `nvidia-smi`：记下 GPU1 上的进程 [N01]。
2. 输出根 `/home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01` 下的 `labels/HEADER.json`，摘要要等于授权里的 label_header_sha256 [C08]；`fits` 不存在 [C11]。
3. 记下 /home 的可用字节和 MemAvailable [N01]。

## 2 第 2 步：部署

- 复制到 `/home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015/inputs_fit/`，到 241 后逐个核摘要 [N01]：
  - 授权 `T5\cl1019_wf31_fit_release\AUTHORITY_CL1019_WF31_FIT.json` [C12]；
  - 解锁 `T5\cl1019_wf31_fit_release\UNLOCK_CL1019_WF31_FIT.json` [C13]，在 241 上的文件名不改，因为授权按这条路径核它；
  - 访问快照 `T5\cl1019_wf31_fit_release\ACCESS_SNAPSHOT_CL1019_FIT.bin` [C14]。不要另取 PC 上的原件，原件之后还会追加 [N01]。
- 运行包沿用转换时在 `wayformer_nuplan_policy31_runtime_cl1015` 里解开的那一份，配置也沿用 [C15]。

## 3 第 3 步：等卡，然后起跑

- **241 GPU1 归这次拟合。** MTR WOMD 08 训练结束、GPU1 上没有 MTR 的计算进程之后才起跑。用服务器端的 tmux 等待，每 2 分钟看一次 nvidia-smi，最多等 6 小时，不靠本机 [N01]。
- 包装自带卡规则：空闲显存 ≥8192 MiB 才进入一个模式，否则每 30 分钟再看一次，最多 12 小时 [C16]。
- 调用 `policy31/cl1012_r1/wrap_fit_241_r2.sh` [C03]，参数如下：
  - `--profile`、`--profile-sha256`：转换用的那份配置及其摘要 [C15]；
  - `--authority`、`--authority-sha256`：第 2 步的授权 [C12]；
  - `--manifest-sha256`：清单摘要，与转换时相同 [C15]；
  - `--pc-log`、`--log-sha256`：第 2 步的快照 [C14]；
  - `--run-dir /home/thsxw/cl788/wayformer_nuplan_policy31_fit_cl1019_a01`；
  - 不加 `--mode`（默认 all），不加 `--rehearsal`，不加 `--fake-fail-mode` [C19]。
- 起跑后读 stdout.ts.log，应见到三条预留核完之后才建 fits，再见到 own 的 WF31_MODE_START 与 WF31_ACTUAL_FIT_TABLE_OPEN [C17]。见到这两条就放开等待，之后约每 2 小时只读一次，直到出现 EXIT.json [N01]。

## 4 失败处置

- **一律不自动重跑，不沿用旧预留，不覆盖 a01 的 fits** [C02]。
- EXIT.json 返回码不为 0：停下报告，逐个模式写明已打开、开始但不能确认是否打开、未调用。失败原因以 stdout.ts.log 为准 [C02]。
- 补跑另请批准，只跑失败的模式，写到新的 fits_resume_ 目录，对原 own_base 摘要 [C18]。

## 5 交付（交付后停下）

交付写在 `T5\wayformer_posttraining_ports\policy31\cl1019_fit\`：
- 第 1 步读数与部署摘要；
- 启动输出与进程号；
- 每个模式的开始时刻、首次打开时刻、完成时刻；
- EXIT.json 与 FIT_COMPARISON_RECEIPT.json 原文；
- 第 88 到 90 条的闭合条目**草稿**。草稿由我核后追加，你不要直接写 PC 上的访问记录 [N01]。

交付末尾附 claims 块，并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。

## 6 授权与禁止

- **工程问题自行处理：** 部署、等待脚本之类，在本件约束内自己解决，事后记录 [N01]。
- **运行包、配置、授权、解锁、快照一律不改。** 哪个不符就停下 [N01]。
- **禁止：**
  - 用 GPU0；
  - 绕开入口直接打开标签表；
  - 读任何真值 H5、确认集或留出集；
  - 改动别人的进程；
  - 用 sudo [N01]。

```access
READ   | pc  | T5\cl1019_wf31_fit_release
READ   | pc  | T5\wayformer_posttraining_ports\policy31\cl1012_r1
READ   | pc  | T5\wayformer_posttraining_ports\policy31\cl1015_convert
READ   | pc  | T5\cl635_skills_release_active
WRITE  | pc  | T5\wayformer_posttraining_ports\policy31\cl1019_fit
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015/inputs_fit
WRITE  | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01
WRITE  | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_fit_cl1019_a01
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015
READ   | 241 | /home/thsxw/cl788/full01_20261130_s05/full/cache
READ   | 241 | /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/inputs
```

```claims
C01 | sha | T5\cl1015_cl1012r2_gate_and_139_plan\GATE_CL1015_CL1012_R2_CPU_REHEARSAL.md | 9e2764633e01fa160008e47de38e0d02333cea55f25daa245596db522bdad494
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\DEV_ACCESS_ENTRIES_POLICY31_DRAFT_CL1012_r2.md | 5b96470fb17339ffffaf9553b9e82516199d298447c8b706a0215bc7e35a8cb4
C03 | exec | T5\wayformer_posttraining_ports\policy31\cl1012_r1\wrap_fit_241_r2.sh | 5da520baad8d32fc4d3b20b3136717c6dfdd4472c28a615802740e0bc0aba5a1
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1015_convert\REPORT_CL1015_WF31_CONVERT_r2.md | d39631652ba1587a22698593348757c8dff561ccfefeaf9b48c80e9e730fa635
C05 | ruling | T5\cl1019_wf31_fit_release\USER_INSTRUCTION_20261212_1324_WF31_FIT.md | 4 | contains "马上写"
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6823_10.4.42.241\stdout.txt | 65 | contains "18:19:45.857+08:00"
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1015_convert\records\CONVERSION_RECEIPT.json | 13b668166893b456e4930e9003d5cf371f4202e21f1c770521895db0bddaec5e
C09 | sha | T5\cl1011_schedule_and_handoff_keyan_7\SCHEDULE_TO_1229_20261211.md | 05f5bf6976ab6d5581420e4e38cce96609fd1b077eadb9f87ec4f2326c00f1c7
C10 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C11 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\bound_launch_r4.py | 217 | contains "fits.mkdir(exist_ok=False)"
C12 | sha | T5\cl1019_wf31_fit_release\AUTHORITY_CL1019_WF31_FIT.json | 2f26a79acbf53f5ec4fb496ca5a62cee3a43fa0451214d841a264736a2260c28
C13 | sha | T5\cl1019_wf31_fit_release\UNLOCK_CL1019_WF31_FIT.json | 6e8d6ff60fbdb458cb90d4ef3136b52aa94908250b216846f27afc43c3450baa
C14 | sha | T5\cl1019_wf31_fit_release\ACCESS_SNAPSHOT_CL1019_FIT.bin | bcfab7953882bd2d0b8d9ccf70e2e3f1e6bf3e25fd61364c260bea5e2a09eaa7
C15 | sha | T5\cl1015_cl1012r2_gate_and_139_plan\DISPATCH_CL1015_WF31_CONVERT_FORMAL.md | ad371e3fec481768db2a6669f82e353cb412d7505fd21ee95c342a54273abb39
C16 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 58 | contains "if int(row[4])>=8192: return"
C17 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\labels_r4.py | 137 | contains "WF31_ACTUAL_FIT_TABLE_OPEN"
C18 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\bound_launch_r4.py | 203 | contains "resume paths must preserve original own_base and use a new sibling"
C19 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 157 | contains "default='all'"
N01 | nocode | coordinator's release of the fit stage; executor engineering stays inside the listed constraints
```
