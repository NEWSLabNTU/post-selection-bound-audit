# Amendment 04 可复现发行程序（未执行）

本次 CL401 修订派发 02 只交付程序、候选源码和一次性合成元数据测试，不批准、不生成正式发行文件。构建者为“Codex 执行会话（后续独立发行派发）”；独立核对者为“原复审会话（CL401 第 12–17 条消解核对）”。审查方必须在后续派发中确认这两个身份与精确输入 SHA。未经审查的源码、构建器或核对器变动一律停止，重新复审。

构建器：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\tests\release_revision01.py`，SHA-256 `133e343008946fc0c5b92344a931563fdf87446fed8b35b0e7fc18265a4468f4`。
独立核对器：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\tests\verify_release_revision01.py`，SHA-256 `a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4`。两者均在部署包外，不被生产入口导入；本次已按第 15 条将两个脚本原样复制到一次性合成任务，完成构建、独立核对与生产 freeze_time/receipt_text 读取测试；正式发行命令未执行。结果见 amendment04_work/revision02_release_metadata1/results.json。
源码候选：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision02_checks\SOURCE_REVIEW_CANDIDATE.json`，SHA-256 `cc0cb9633e64b0e194f696147b09eef24aad61f53d34b64988eaf4db4ba6411a`。审查方核准它后，候选字节保持不动；另出 `RELEASE_APPROVAL.json`，其 SHA 在发行派发中独立给出。审批记录必须有 `approved: true`、`source_snapshot_sha256`、`builder_script_sha256`、`verifier_script_sha256`、`approved_by`、`builder`、`reviewer`、`review_reference` 和 `signed_at`；不得由构建器自签。
v2 输入：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\BINDINGS_CL286_TRUTH_v2.json`，SHA-256 `a56f5ac16b18e63dc280e6129c90a448761ce69f7a59b1c188aa6e6244347c1f`。

## 精确成员与排除项

下表是待复审的完整源码成员集合；tar 另增加唯一生成成员 `amendment04/manifest.json`。manifest 只列 `amendment04/` 内的源文件相对路径，覆盖全部生产导入模块、vendor、配置与内部依据。外部两份 T8 依据列于完整成员表，独立校验。所有测试、构建/核对脚本、历史 manifest、pycache、日志、接续载荷、冻结记录、绑定文件和本回报均排除，避免自引用。tar 不允许目录项、软/硬链接、重复名、绝对路径或 `..`。

| tar 源码成员 | 审查候选 SHA-256 |
|---|---|
| `amendment04/authority/CODE_FREEZE_CL286.md` | `c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f` |
| `amendment04/authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md` | `ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504` |
| `amendment04/authority/RULINGS_2026-11-19_1658_addendum03_freeze.md` | `e95a1b7209e32dee3f93a5dea9d8f7744c15b96aeb61f3a26e12c49b7bdb2dfc` |
| `amendment04/authority/SPEC_CL286_AMENDMENT_01_v1_0.md` | `c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85` |
| `amendment04/cl286_analysis.py` | `c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e` |
| `amendment04/cl286_constructed.py` | `f3e2b60c72a1eef6fd42b6af4f46581ceff3b76da95b59b5ca2d01418a21d3ba` |
| `amendment04/cl286_controller.py` | `bc8f67c7b35e9692c31fa5559857e3792af1698d6aa4173f587f7ba6b1af6e1c` |
| `amendment04/cl286_preflight.py` | `52aad52afdcba5593a687225244bb51580f812218c91083e27ed38ea7375ecae` |
| `amendment04/cl286_roles.py` | `98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d` |
| `amendment04/cl286_runtime.py` | `d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f` |
| `amendment04/cl286_truth.py` | `a79f3f532ee6fcb08b034c9e26b3927fae98560cea3e1d212eb7955d8f8d9b7b` |
| `amendment04/config.json` | `09ad3222f6368b73b1a391fbfbdb3ebfa2aca7752719d6adc2522d26448f5f03` |
| `amendment04/vendor/cl168_cross.py` | `ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902` |
| `amendment04/vendor/wrap_cl168.py` | `2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301` |
| `amendment04_authority/CHECK_CL286_TRUTH_STAGE_TRANSPORT.md` | `417f8395574206a7ecedd95df8f8791cd4656106d39c2def44999aca8424bc4a` |
| `amendment04_authority/PROMPT_CL286_AMENDMENT_04_DISPATCH.md` | `25471634da884fe4c70f0f49064ea132630effa19a4a430a842a41abb9b8d798` |

## 后续获准后的命令与顺序

1. 审查方确认 CL401 第 12–17 条消解通过并发布审批记录 SHA；执行方先验证所有上列 SHA。保留旧包、旧记录和当前候选；新输出目录必须不存在。
2. 已批准源码 → manifest → 确定性 tar（mtime=0、uid/gid=0、mode=0644、排序成员）→ 含 manifest/tar 摘要、构建/审查身份、审批引用及时间的签署冻结记录 → 引用该冻结的 v3。
3. 在本机 PowerShell 执行下面命令。`APPROVAL_SHA_FROM_DISPATCH` 必须替换为后续派发的摘要；未给定就不得执行。输出仅到新目录，绝不覆盖旧发行。

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\tests\release_revision01.py' --approval 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\RELEASE_APPROVAL.json' --approval-sha APPROVAL_SHA_FROM_DISPATCH --snapshot 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision02_checks\SOURCE_REVIEW_CANDIDATE.json' --snapshot-sha cc0cb9633e64b0e194f696147b09eef24aad61f53d34b64988eaf4db4ba6411a --v2 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\BINDINGS_CL286_TRUTH_v2.json' --v2-sha a56f5ac16b18e63dc280e6129c90a448761ce69f7a59b1c188aa6e6244347c1f --output 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_release_reviewed_01'
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\tests\verify_release_revision01.py' --release 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_release_reviewed_01' --approval 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\RELEASE_APPROVAL.json' --approval-sha APPROVAL_SHA_FROM_DISPATCH --snapshot 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision02_checks\SOURCE_REVIEW_CANDIDATE.json' --snapshot-sha cc0cb9633e64b0e194f696147b09eef24aad61f53d34b64988eaf4db4ba6411a --v2 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\BINDINGS_CL286_TRUTH_v2.json' --v2-sha a56f5ac16b18e63dc280e6129c90a448761ce69f7a59b1c188aa6e6244347c1f --extract-new 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_release_verify_01' --tree 'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_release_verify_01'
```

4. 原复审会话独立运行第二条核对命令：核对 manifest 的完整成员集合、tar 每项类型/路径/字节/SHA，限定新任务目录才提取，再核对已安装的本机树。审查方另将源码候选每一项直接与本机源码文件比较，防止候选或脚本被替换。构建器自身也在写出前比较整个源集合和每个摘要；任何新增/缺失/变动都失败。
5. v3 与 v2 逐字段比较：只改顶层 `freeze_sha256`；在 `files` 新加 `authority_amendment04_dispatch` 与 `authority_amendment04_transport` 两条，其 path/SHA 必须等于配置最后两份 T8 依据。其余值（包括 CL168 许可、种子、数据路径、历史摘要、容量与训练规则）全部相等。构建器不读取任何真值、结果或远端输入。
6. 输出是 `manifest.json`、`amendment04_deploy.tar`、`CODE_FREEZE_CL286_AMENDMENT_04.md`、`BINDINGS_CL286_TRUTH_v3.json`、`RELEASE_INPUTS.json`；执行方把全部摘要、确切命令、环境、身份及逐成员核对结果写入后续发行回报。冻结 JSON 身份块的 signed_at 必须由构建器在实际生成冻结记录时取当前带时区时间；source_approved_at 单独保留审批记录 signed_at。批准人、构建者、核对者、审批引用及四份 SHA（审批、源码快照、构建器、核对器）必须与独立钉住的审批逐项一致。核对器拒绝未来或早于源码批准的冻结时间。生产 freeze_time 与回执格式保持原样。

## 后续部署核对

用户已告知训练结束；后续派发如获准部署，第一条远端命令仍是 `nvidia-smi`。本次没有执行。届时先上传到新的本任务自建校验目录；先核对 tar 与审批 SHA，再用同一独立核对器的 `--tree` 对本机及远端安装树逐成员核对，不能直接覆盖旧包。远端执行标准形式：

```text
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl131/cl286_noise_controls_execution/release_tools/verify_release_revision01.py --release NEW_REVIEWED_RELEASE_DIRECTORY --approval INDEPENDENTLY_PINNED_RELEASE_APPROVAL.json --approval-sha APPROVAL_SHA_FROM_DISPATCH --snapshot APPROVED_SOURCE_REVIEW_CANDIDATE.json --snapshot-sha cc0cb9633e64b0e194f696147b09eef24aad61f53d34b64988eaf4db4ba6411a --v2 PRESERVED_BINDINGS_CL286_TRUTH_v2.json --v2-sha a56f5ac16b18e63dc280e6129c90a448761ce69f7a59b1c188aa6e6244347c1f --tree NEW_TASK_OWNED_INSTALLED_TREE
```

上述远端解释器必须以已批准 `config.launch.python` 为准（本地核对后填入命令）；目录参数须在后续发行派发中给出绝对路径并核实属于本任务。独立核对者须记录两份 T8 依据在两端的摘要一致；按后续派发逐条重核允许读取的非真值绑定 SHA，不能用本次源码字符串检查冒充远端实测。未获得所需非真值输入读取权限或资料就停止，不能跳过。实际文件系统、SSH、训练身份、容量和 a–j 预检仍需后续真实环境验证；truth 必须另行派发。
