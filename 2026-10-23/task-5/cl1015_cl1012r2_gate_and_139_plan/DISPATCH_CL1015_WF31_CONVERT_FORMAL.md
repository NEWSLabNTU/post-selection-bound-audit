# 派发 CL1015：Wayformer nuPlan 31 槽第一轮，正式转换（241 CPU，脱离会话）[C01]

Tier 2 - 判错的代价是三颗开发打分已经打开，转换却失败或留不下首次打开时刻，那几颗要另批访问、换新根 a02 重做；恢复途径：逐颗结账，不自动重跑 [C02]。
Action: launch [C03]

写于 2026-12-11 16:59，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\wayformer_posttraining_ports\policy31\cl1012_r1\REPORT_CL1012_PRERELEASE_CPU_r2.md` 的会话 [C04]。

- **发出即放行。** 放行依据是 16:52 的用户指令快照：“要，开始吧” [C05]。
- **只放行转换。** 拟合（wrap_fit）不在本件，授权文件也只对 stage=convert 有效 [C06]。
- **输入、写入目标、去向与花费：** 输入见第 2 节，写入目标见访问块。转换回执交回后，我写拟合放行。花费是三颗开发打分各打开一次，外加 241 CPU 数小时（用时没有估计）[N01]。
- **允许用子代理和工作流：** 代理的结论要由保存下来的脚本重新推出，才能写进交付；交付附代理工具调用的范围记录 [N01]。
- **检查纪律 v4：** `T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md`，从 `---` 一行读到末尾 [C07]。

## 0 第 0 步

- 本件旁边要有 CLAIMS 文件，末行是 RESULT: PASS，记录的摘要等于你收到的字节；否则停下 [N01]。
- 下列理由中，有文件或原始输出与之矛盾的，指出来并停下：
  - 运行包、配置、授权、快照四份字节就是第 2 节列的那四份；
  - 三条预留已写进访问记录，第 85 到 87 条；
  - 转换不用 GPU [N01]。

## 1 第 1 步：241 只读前提（一次查完，一起报告；全部满足就接着做第 2 步，不用回来问）

1. `nvidia-smi` 只记录，不作判断 [N01]。
2. 输出根 `/home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01` 不存在。存在就停，因为入口建根用的是 exist_ok=False [C08]。
3. 记下 /home 的可用字节和 MemAvailable [N01]。
4. **内存前提：** 用 stat 读三颗打分目录里 ACTIONS.jsonl 与 WINDOWS.jsonl 的大小，不打开文件（目录见配置的 seeds.scores [C09]）。最大一颗两文件之和乘 12，超过当时的 MemAvailable 就停下报告。这个系数是我定的工程门槛，理由在 WALK 的 V5 行 [C10]。

## 2 第 2 步：部署（241，新目录，在输出根之外）

- 部署目录：`/home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015`。不能放在输出根里，否则建根会失败 [N01]。
- 运行包 `T5\wayformer_posttraining_ports\policy31\cl1012_r1\CL1012_RUNTIME.tar.gz` [C11]：解开后，包内 RUNTIME_SHA256.txt 的摘要要等于清单摘要 [C12]。
- 配置 `T5\wayformer_posttraining_ports\policy31\bindings_20261211\FORMAL_PROFILE_CANDIDATE.json` [C13]。
- 授权 `T5\cl1015_cl1012r2_gate_and_139_plan\AUTHORITY_CL1015_WF31_CONVERT.json` [C06]。
- 访问快照 `T5\cl1015_cl1012r2_gate_and_139_plan\ACCESS_SNAPSHOT_CL1015_CONVERT.bin` [C14]。它是我在追加三条预留后，按字节复制的访问记录。用这份，不要另取 PC 上的原件：原件之后还会追加别的条目，摘要会变 [N01]。
- 三份文件复制到部署目录下的 `inputs/`，到 241 后逐个核摘要 [N01]。

## 3 第 3 步：正式启动（不加 --rehearsal，不加 --fake-fail-mode）

- 调用 `inputs` 旁边解出的 `policy31/cl1012_r1/wrap_convert_241_r2.sh` [C15]，参数如下：
  - `--profile`、`--profile-sha256`：配置的 241 路径及其摘要 [C13]；
  - `--authority`、`--authority-sha256`：授权的路径及其摘要 [C06]；
  - `--manifest-sha256`：清单摘要 [C12]；
  - `--pc-log`、`--log-sha256`：快照在 241 上的路径及其摘要 [C14]；
  - `--run-dir /home/thsxw/cl788/wayformer_nuplan_policy31_convert_cl1015_a01`。
- 包装会建运行目录，以脱离会话的方式起 worker，然后打印 WF31_DETACHED_SUBMITTED 和进程号 [C16]。

## 4 第 4 步：首段进度，然后放开等待

- 启动后几分钟读一次运行目录里的 stdout.ts.log。应依次见到这些标记：
  - 清单核验 47 项 [C17]；
  - 快照两边摘要相同 [C18]；
  - 31 槽计数通过 [C19]；
  - 三颗预检全部通过，并且建了输出根 [C20]；
  - 第一颗的 WF31_PROJECT_BEGIN [C21]，随后出现带时间戳的 WF31_ACTUAL_SCORE_OPEN [C22]。
- 看到第一颗的首次打开标记后，会话这边就不再持续等待。之后约每 60 分钟只读一次，直到出现 EXIT.json [C23]。

## 5 失败处置

- **一律不自动重跑，不沿用旧预留，不覆盖 a01** [C02]。
- 出现 EXIT.json 且返回码不为 0，就停下报告。报告逐颗分三类：
  - 已打开：有首次打开标记；
  - 开始调用但打开与否不能确认；
  - 未调用。
  失败原因以 stdout.ts.log 为准，EXIT 的首条报错只记了标头 [C24]。
- 第 1 步的前提不满足，或部署摘要不符，就停在启动之前，什么都不打开 [N01]。

## 6 交付（交付后停下）

交付文件写在 `T5\wayformer_posttraining_ports\policy31\cl1015_convert\`，内容：

- 第 1 步的读数；
- 部署摘要；
- 启动输出与进程号；
- 每颗的三个时刻：开始标记、首次打开标记、完成；
- EXIT.json 原文；
- CONVERSION_RECEIPT.json 原文与摘要；
- 快照摘要行和清单核验行；
- 第 85 到 87 条的闭合条目**草稿**，格式照访问草稿 [C02]。草稿由我核对后追加进访问记录，你不要直接写入 PC 上的访问记录 [N01]。

交付末尾附 claims 块，并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。

## 7 授权与禁止

- **工程问题自行处理：** 部署路径、解包层次、复制方式之类，在本件约束内自己解决，事后记录 [N01]。
- **运行包字节、配置、授权、快照一律不改。** 哪个不符就停下 [N01]。
- **禁止：**
  - 运行 wrap_fit；
  - 使用 GPU；
  - 绕开入口直接打开打分目录里的文件，第 1 步的 stat 除外；
  - 读任何真值 H5、确认集或留出集；
  - 改动别人的进程；
  - 用 sudo [N01]。

```access
READ   | pc  | T5\cl1015_cl1012r2_gate_and_139_plan
READ   | pc  | T5\wayformer_posttraining_ports\policy31\cl1012_r1
READ   | pc  | T5\wayformer_posttraining_ports\policy31\bindings_20261211\FORMAL_PROFILE_CANDIDATE.json
READ   | pc  | T5\cl635_skills_release_active
WRITE  | pc  | T5\wayformer_posttraining_ports\policy31\cl1015_convert
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015
WRITE  | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01
WRITE  | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01.CL1012.lock
WRITE  | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_convert_cl1015_a01
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211
READ   | 241 | /home/thsxw/cl788/full01_20261130_s05/full/cache
READ   | 241 | /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/inputs
READ   | 241 | /home/thsxw/cl812_s06_rehearsal_01/ledgers/formal
READ   | 241 | /home/thsxw/cl812_s07_rehearsal_01/ledgers/formal
READ   | 241 | /home/thsxw/cl812_s08_rehearsal_01/ledgers/formal
READ   | 241 | /home/thsxw/cl812_s06_production_01/real_score_06_01/primary/formal
READ   | 241 | /home/thsxw/cl812_s07_rehearsal_01/real_score_07_01/primary/formal
READ   | 241 | /home/thsxw/cl812_s08_rehearsal_01/real_score_08_01/primary/formal
```

```claims
C01 | sha | T5\cl1015_cl1012r2_gate_and_139_plan\GATE_CL1015_CL1012_R2_CPU_REHEARSAL.md | 9e2764633e01fa160008e47de38e0d02333cea55f25daa245596db522bdad494
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\DEV_ACCESS_ENTRIES_POLICY31_DRAFT_CL1012_r2.md | 5b96470fb17339ffffaf9553b9e82516199d298447c8b706a0215bc7e35a8cb4
C03 | exec | T5\wayformer_posttraining_ports\policy31\cl1012_r1\wrap_convert_241_r2.sh | cdfc2013ceed5eb3828603926de3958cd6b13aa0c0a24c2af9964cbac8ba2d60
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\REPORT_CL1012_PRERELEASE_CPU_r2.md | f4cde633fe78979f822d673c2056742513035316ce82c3c6d39f0514a6672099
C05 | ruling | T5\cl1015_cl1012r2_gate_and_139_plan\USER_INSTRUCTION_20261211_1652_WF31_CONVERT.md | 5 | contains "要，开始吧"
C06 | sha | T5\cl1015_cl1012r2_gate_and_139_plan\AUTHORITY_CL1015_WF31_CONVERT.json | cff8604498bb01559b51e817b2278914335e5b619a12c2674a655e51582ca208
C07 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C08 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\bound_launch_r4.py | 142 | contains "root.mkdir(exist_ok=False)"
C09 | line | T5\wayformer_posttraining_ports\policy31\bindings_20261211\FORMAL_PROFILE_CANDIDATE.json | 35 | contains "real_score_06_01/primary/formal"
C10 | sha | T5\cl1015_cl1012r2_gate_and_139_plan\WALK_CL1015_WF31_CONVERT_r2.md | f5c9e1565d8d2146889c9351596bb92672d6707c796fd684bdf4470472eddf38
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\CL1012_RUNTIME.tar.gz | 551b5d0f3d986909dcd280b40556054f8ac37ebdd20693f1bd990da21bad5a9a
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\CL1012_RUNTIME_SHA256.txt | cc34e4ca16b3ea9b755c0e984a3ebef39e549cbb876c2f433d938adf18ebef49
C13 | sha | T5\wayformer_posttraining_ports\policy31\bindings_20261211\FORMAL_PROFILE_CANDIDATE.json | d576452a7cad5de61ebfc5860a0052b1716a1d1ff23ca68f2887d0f72aba1cd0
C14 | sha | T5\cl1015_cl1012r2_gate_and_139_plan\ACCESS_SNAPSHOT_CL1015_CONVERT.bin | 88fb7a407bebcd7309fea975af03fb2a579032a8417bf617296f5c695a5fa964
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\wrap_convert_241_r2.sh | cdfc2013ceed5eb3828603926de3958cd6b13aa0c0a24c2af9964cbac8ba2d60
C16 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 176 | contains "start_new_session=True"
C17 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 40 | contains "WF31_RUNTIME_CHECKED"
C18 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 82 | contains "if copied!=observed:"
C19 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\bound_launch_r4.py | 281 | contains "if counts!=p['expected_counts']:"
C20 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\bound_launch_r4.py | 143 | contains "WF31_ALL_CONVERT_PRECHECKS_PASS"
C21 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\bound_launch_r4.py | 146 | contains "WF31_PROJECT_BEGIN"
C22 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\score_store_r4.py | 37 | contains "WF31_ACTUAL_SCORE_OPEN"
C23 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 100 | contains "json_write(jobdir/'EXIT.json'"
C24 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6806_10.4.42.241\stdout.txt | 77 | contains "Traceback (most recent call last):"
N01 | nocode | coordinator's release of the convert stage under the owner's 16:52 instruction; executor engineering stays inside the listed constraints
```
