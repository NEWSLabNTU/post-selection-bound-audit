# CL770 Supplement 02b 合成逐窗比对交付

级别 1 - 若误报会带着边界分歧进入评估准备，合成比对可整轮重做。
Action: run
写于 2026-11-30 12:27，采用 `cl635_skills_release_active` 核对纪律 v4。[C01]

**结论 PASS。6 个合成窗口，219 条动作，注册逐值容差 1e−9 mm。** [C02][C03]

| 量 | 相等窗口 | 最大绝对差（mm） |
| --- | ---: | ---: |
| J | 6 / 6 | 0 |
| H | 6 / 6 | 0 |
| Hdel | 6 / 6 | 0 |

输入是本轮独立生成的动作表、窗口表、合成 store、cache 和特征索引。写入限 `cl770_supp02b/`。本次在 Windows 本机 CPU 完成，Python 3.9.13、NumPy 2.0.2，台北采样 12:20:15–12:20:16，主进程 rc=0。交付为评估准备提供合成一致性证据。[C04][C05][C06]

## 结果

1. **P1，同表逐窗。** 两个独立子进程均退出 0，各自读取同一份 `fixture/actions.csv` 和 `fixture/windows.csv`。CL173 切片头记录了原表摘要、合成 store 与 synthetic 标记，切片数组逐件核摘要。参照按设计取 `JS0` 的 Top-1、合法替换 `D` 的非负最大值，以及 N>14 时合法删除 `Gdel` 的非负最大值。比较键覆盖全部 6 窗。两个车日各有两个录制。覆盖 N=3 和 N=14 结构零、N=15/L=1、并列最大、全负、混合、首末槽位获胜和小数 mm。逐窗值见 `positive_comparison.json`。[C02][C03][C05][C07][C08][C09][C10]

2. **P1，单动作反例。** 把 N=15 窗 slot 1 的获胜替换 `D_mm` 从 1.25 改成 1.250001，CSV 仅这一格不同。该副本送 metrics 时因未改的 `H_w_mm` 与新动作不一致被拒收（rc=1，`window summary differs`）。另在原切片数组的内存副本上，将同一动作的 Top-1 `D` 增加相同幅度，再调用原比较器。H 降至 5/6，最大差为 9.999999999177334e−7 mm，J 和 Hdel 均为 6/6。CSV 拒收和切片副本的数值检出各有原始记录。[C05][C11][C12]

3. **P2，拒收与覆盖。** 正例中两个读入器接受全部窗口。独立非法副本只改删除行 `G_del_mm`，CL173 因 `G_del_mm != D_mm on a deletion` 退出 1，未写切片。保留拒收回执和副本。[C03][C05][C13]

4. **P3，输出。** 三个量均按数值写出相等计数和最大差。仅把 Hdel 最大差字段改成字符串的反例被输出校验拒绝。[C03][C11]

## 验收计划和前提

`ACCEPTANCE_PLAN.md` 的 SHA-256 为 `e3b461ac418ec1fc4386aa22f47adefae81dc8ca81ece1a704a461796065369f`。台北 12:20:15.057 先记录计划和三份脚本摘要，再运行；首次比较过程按该摘要核实，退出前复核同一批文件。输入及生成关系见冻结记录和夹具清单。[C06][C14][C15][C16][C17][C18]

| 分类 | 读取、执行或写入 | 支撑结论 |
| --- | --- | --- |
| 前提 | Supplement 02b、相邻回执与设计 v1.0。原 `metrics.py`、`convert.py`、`common.py`、包入口在运行前后核对。[C01][C02][C05][C10][C19][C20][C21][C22][C23] | 1–4。固定范围、独立读入与窗口统计口径。 |
| 前提 | 同表两子进程回执、CL173 切片头、三项统计与反例原件。[C03][C04][C05][C09][C11][C12][C13] | 1–4。真实的合成运行结果。 |
| 背景 | 既有 CL770 交付、旧本地核对与 CL173 测试源码，只参考合成夹具格式。旧 Supplement 02 只核摘要，按 02b 执行。[C05][C16] | 背景与格式。 |
| 工具 | `verify_bindings.py` 核源，`make_fixture.py` 生成并核单格变更，`run_compare.py` 编排比较，`scan_codex_operations.py` 本地审计。[C17][C18][C24] | 1–4，另覆盖范围。 |

缺件：执行所需的绑定件齐全。报告、夹具、对照结果、合成切片、原始输出和审计的全部交付摘要列在 `SHA256SUMS.txt`。[C05][C15][C25]

## 范围和写入记录

`records/scope_codex_operations.json` 取自本 Codex 回合实际工具项，`records/scope_codex_scan.txt` 是该快照的原始词法扫描。快照覆盖 47 项，扫描发现 10 个写入工具项、零删除指令、零 SSH 指令、零截断命令。对子进程内部写入，另读本轮保存的脚本和回执核对。审计导出后发生的写入为两份本地审计副本、审计输出、报告、门禁回执与最终摘要清单；第一次传输审计大字符串在 Windows 启动层失败，实际导出文件改为本地补丁写入。[C05][C24][C25][C26]

本项写入为四份运行与审计脚本、验收计划、`fixture/` 内合成输入、`records/` 内时间与进程回执及合成切片、报告与交付摘要。没有删除操作。没有打开真实 H5、真实打分输出、真实或正式种子 store 与切片文件，也没有读取 dev、确认、封存或留出标签。结论覆盖本报告列出的合成窗口。[C05][C15][C25][C26]

```claims
C01 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | cl770_cl417_eval_implementation/SUPPLEMENT_02b_CL770_SYNTHETIC_METRICS_VS_CL173.md | af33576293e254509ad01ca701f48161cd1cd8b0a71422462c99c5a4aa104aa5
C03 | sha | cl770_cl417_eval_implementation/cl770_supp02b/records/comparison_01/positive_comparison.json | f3739326779ee32c7dee973286dc2df3c0b6e2830ac695260d1899ead44dc002
C04 | sha | cl770_cl417_eval_implementation/cl770_supp02b/records/00_run.meta.json | 3890255cdc531a6d7bef5537c3a1a340d9adc278229da8c795397efa78ee1486
C05 | sha | cl770_cl417_eval_implementation/cl770_supp02b/records/00_run.stdout.txt | adc8d1fe3b7641331d43870c3bbc83615d0ec06e7968e8b6a2ea10a1ae839e82
C06 | sha | cl770_cl417_eval_implementation/cl770_supp02b/records/00_pre_run.json | 8c958b23e66544fc8667eda41c540117eaf68e773e1a5ec03ed8b42c316bbce4
C07 | sha | cl770_cl417_eval_implementation/cl770_supp02b/fixture/actions.csv | 5899014b3dd9cac757b96396de4c2d5bc32605956cb0985f8db3b56cb89dca72
C08 | sha | cl770_cl417_eval_implementation/cl770_supp02b/fixture/windows.csv | ca21d3c252868b1addd34262f1dc44a0e9b43fb86146c22ba92f34885b8825ac
C09 | sha | cl770_cl417_eval_implementation/cl770_supp02b/records/comparison_01/slice_positive/HEADER.json | 2dc7cb4e74cd1ee4061c46eb7b3f39083a4c7e28d434f82a16218d02d2833412
C10 | sha | cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C11 | sha | cl770_cl417_eval_implementation/cl770_supp02b/records/comparison_01/controls.json | 4943d69987b10bfc1631c1ec12af56265312493e6ab2d9d277b84b8754fed96e
C12 | sha | cl770_cl417_eval_implementation/cl770_supp02b/records/comparison_01/03_metrics_d_shift.stderr.txt | b315cc6b3c85810e6542c9ffedee113e80c982c03bae26225c452977425fe288
C13 | sha | cl770_cl417_eval_implementation/cl770_supp02b/records/comparison_01/04_convert_bad_deletion.stderr.txt | e096411ec0335e2e6d5e126d850b7a0af5cc9ac70e53bb434ead9d239d5c6c7b
C14 | sha | cl770_cl417_eval_implementation/cl770_supp02b/ACCEPTANCE_PLAN.md | e3b461ac418ec1fc4386aa22f47adefae81dc8ca81ece1a704a461796065369f
C15 | sha | cl770_cl417_eval_implementation/cl770_supp02b/records/comparison_01/fixture_pins.json | 14bb1c54f9f4ef5ce067e79921040cdefd99fdf4fb23f296b4a05696c72a9b4d
C16 | sha | cl770_cl417_eval_implementation/cl770_supp02b/verify_bindings.py | 1792d9efd3c7e9525270fd2a4595e1b805a69822a58bd6901306f6a503953741
C17 | sha | cl770_cl417_eval_implementation/cl770_supp02b/make_fixture.py | 203032810dec3e57c4e32750f3c5dfb919a566bf1f0bbb5fc46078a67a2c4878
C18 | exec | cl770_cl417_eval_implementation/cl770_supp02b/run_compare.py | 326d3eca34b637f98a55918d1a91ab5a6cf3130d5c1882f6a4eac973e2e5df3a
C19 | sha | cl770_cl417_eval_implementation/CLAIMS_SUPPLEMENT_02b_CL770_SYNTHETIC_METRICS_VS_CL173.txt | 4fb152183ff00c8e56bead9d763a64bf738e7dd3a6b5e2bf6945c35b2c82345b
C20 | exec | cl770_cl417_eval_implementation/cl770_resume_01/b_eval/metrics.py | 98ee4f8f029aa2a451be0ddc4fece1442c09d9c23b49883dd0bc4f4c655562e4
C21 | exec | cl173_label_converter/code/cl173/convert.py | 42e191d5d361abc8daef513d86e70f150009be4e76df1305f6ef87c58e643233
C22 | sha | cl173_label_converter/code/cl173/common.py | 429a7af0e7da0a8430cf51a9e392b1d2b1341923e165e4fc03bc042372a11c50
C23 | sha | cl173_label_converter/code/cl173/__init__.py | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C24 | sha | cl770_cl417_eval_implementation/cl770_supp02b/scan_codex_operations.py | 3aa790f1cee63c627ef1d850a143438f6bb81d4d6ec2fec49ec61d109361c5b2
C25 | sha | cl770_cl417_eval_implementation/cl770_supp02b/records/scope_codex_scan.txt | 235303e056bd44876836787a043cd06038ac72a73b247b97f99bf715ea8b7fcd
C26 | sha | cl770_cl417_eval_implementation/cl770_supp02b/records/scope_codex_operations.json | 6dc4e01ca0b292fd11f84569ca26a00d98e324af9feaca96ec46e29b68c49b16
```
