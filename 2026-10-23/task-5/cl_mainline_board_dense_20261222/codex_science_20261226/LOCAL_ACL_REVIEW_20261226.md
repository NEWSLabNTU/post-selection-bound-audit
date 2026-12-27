# 本机旧件访问权限核查 · 2026 年 12 月 26 日

Tier 2 - 若其他本机账户依赖现有继承授权，撤销后可能影响访问。已留存原访问控制列表，可按具体对象核对。本文仅记录核查和建议。〔[C01]〕
Action: none

**建议先收紧下表六处，仅保留当前本机账户。** 等待负责人明确选择。为本次核查只取目录结构、文件名、所有者和访问权限，不取咨询正文。普通用户组继承读取和执行权限，已验证用户组继承修改权限，另有系统和管理员组授权。权限表只表明存在访问授权，不能据此判断有过读取或外泄。〔[C01]〕

## 已逐项核对的范围

| 从任务目录起算 | 目录数，含自身 | 文件数 | 依据 |
| --- | ---: | ---: | --- |
| cl_mainline_board6_20261225 | 1 | 17 | [C01] |
| cl_mainline_consult_baseline_20261226 | 6 | 35 | [C01] |
| cl_mainline_consult_deepen_20261225 | 5 | 33 | [C01] |
| cl_mainline_consult_second_use_20261226 | 5 | 30 | [C01] |
| cl_mainline_consult_strengthen_20261225 | 5 | 34 | [C01] |
| cl_mainline_ruler_audit_20261225 | 5 | 34 | [C01] |
| 合计 | 27 | 183 | [C01] |

13:34:30 保存的清单含全部 210 个对象的相对路径、所有者和原访问控制列表。未见个别对象自设权限。本文只记核查时的状态，未改变原件、任务根目录或任何运行中程序。〔[C01]〕

## 只查过顶层权限的旧目录

13:46:51 另核指定的十二个目录。目录自身同样存在较宽的继承权限。未以此次权限检查列取其子项，不能据此判断各文件的实际授权或所含材料，不把它们自动并入上表的处理范围。〔[C02]〕

- cl_mainline_board_20261221 [C02]
- cl_mainline_conditioning_20261221 [C02]
- cl_mainline_k2_20261221 [C02]
- cl_mainline_overlap_20261221 [C02]
- cl_mainline_selection_note_20261221 [C02]
- cl_mainline_short_step_20261221 [C02]
- cl_mainline_step_design_20261221 [C02]
- cl_mainline_step_limits_20261221 [C02]
- cl_mainline_synthesis_20261221 [C02]
- cl_mainline_t_value_20261221 [C02]
- cl_mainline_quota_gate_20261221 [C02]
- cl_mainline_rate_20261221 [C02]

## 如获同意，如何限定影响

只处理负责人指定目录。变更前先核所有者、原权限和路径有无变化，保留当前账户访问，变更后逐项核对允许的账户、继承及文件数。有其他服务账户确需使用时再单独处理。原清单保存在仅原账户可读的目录。〔[C01][C02]〕

```claims
C01 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\ACL_BEFORE_6SETS.json | 79550239deaae4815a856fa4bd5e385c56bad8db6b3e17620ba3354bc2bfa1fb
C02 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\ACL_21_FOLDER_ONLY.json | f9d04a0199ad3896ad8413c7662cd92c9dd05854ee632145e2a509cd1f18582e
```
