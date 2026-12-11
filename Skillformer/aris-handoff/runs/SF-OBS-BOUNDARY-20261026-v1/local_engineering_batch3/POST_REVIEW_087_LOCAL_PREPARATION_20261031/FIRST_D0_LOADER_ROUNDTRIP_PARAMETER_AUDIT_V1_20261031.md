# 首个 D0 loader v6 往返：参数与授权字段静态核对

状态：`STATIC_ONLY / NO_SERVER / NO_ARRAY_READ / PENDING_CLAUDE_REVIEW`。

## 1. loader v6 API 与调用

- `formal_data_load_v6.AUTHORIZATION_KEYS` 继承 `formal_data_load_v3`，包含 `formal_data_extraction`；D0 允许 `inputs` 和 `targets`。
- 调用固定为 `InputSequence(... role="D0", authorization_key="formal_data_extraction")`，随后 `load_targets(... role="D0", authorization_key="formal_data_extraction", inputs=inputs)`；没有 B/A 或其他父日志通路。
- `InputSequence` 先进入 `authenticated_manifest(kind="inputs")`，`load_targets` 再进入 `authenticated_manifest(kind="targets")`。两者均在 `load_group` 前调用 `_completion_summary`。
- `InputSequence` 构造时逐记录调用 `validate_input_record`；`load_targets` 对 future 调用共享的 `validate_times` 并检查父日志内实际位姿非重叠。完整返回才将时间检查记为通过。
- `InputSequence.recheck()` 对 memory-mapped `agents`、`matrix` 重新核对 inode/size/time 和 SHA；最后 `close()` 释放映射。

## 2. request JSON

`FIRST_D0_LOADER_CHECK_REQUEST_V1_20261031.json` SHA-256 为 `d1ea06487e1fe718d2e08b1976e2e324745f8653dfe60c10dbbaebfad245f7ef`。

- `code_sha256` 的键集合与 `formal_data_boundary_v5.CODE_FILES` 的 12 个文件完全相同；值逐项来自首个 D0 manifests，因而与产物 provenance 相同。
- `data_artifacts.D0.inputs.path` 的 basename 是 `inputs_manifest.json`，SHA 为 `20e0d35e…17a7`；targets 对应 `targets_manifest.json`，SHA 为 `f5b07aaf…d027`。
- 两个 `parent_logs` 都是仅含 `2021.05.14.00.01.18_veh-30` 的已排序非空列表；冻结表将其归为 D0。
- 两个路径均是本线首个 D0 已验收目录的绝对路径；没有 DB、地图、h5、runtime 或其他父日志路径。

## 3. 候选 control policy

`FIRST_D0_LOADER_CHECK_CONTROL_POLICY_V1_20261031.json` SHA-256 为 `76d220eb4605de21354701a95dc2b1faa00bf14c56d4f3a7ffc0982aa5e8fd53`。

- `formal_data_extraction.authorized=true` 是 loader API 的候选控制字节，不是 `execution_policy.json` 当前授权。
- `request_sha256` 精确等于 request 文件 SHA。
- `control_sha256` 精确绑定 freeze `e3450a0c…44392`、parents `ff525b69…24b4ca`、contract `7889bf9a…74354`。
- `roles=["D0"]`；`tool_sha256` 与 request 的 12 项完全相同。
- `loader_sha256=fad526dd…e5c2`，使 v6 在打开 artifact 前回读核对自身，而 manifests 仍绑定原 v5 code closure。
- expiry 有时区且到 `2026-11-03T23:00:00+08:00`；过期会由代码失败关闭。

## 4. summary/manifest 实际字段兼容性

已回读 summary schema 为 `skillformer_formal_extract_summary_v5`、role D0、parents 1、records 239，并同时包含 `inputs_manifest_sha256=20e0d35e…17a7` 与 `targets_manifest_sha256=f5b07aaf…d027`。其键集合等于 loader v6 的 `SUMMARY_KEYS` 加 targets 键。

inputs/targets manifests 均为 `skillformer_formal_manifest_v5`、`per_parent_npy_v5`、nearest_grid_v3、D0、239 条，code closure 与 request 相同。summary 的 `input_sha256` 与 manifest 的原提取 control 完全相同；loader v6 比较的是 summary 与 manifest 的历史 provenance，不要求当前 loader-check request 改写既有产物。

086 已单独确认监督器工程验收；runner 还要求 policy 中精确记录 086 回复 SHA `267045c8…1b44`。因此本请求没有把“summary 存在”或“loader 可加载”替代监督器验收。

## 5. 数值统计路径

- inputs 统计来自已认证 `InputSequence._groups[0]` 中的 store arrays；该私有读取只用于工程报告，不改变 loader 逻辑。
- targets 先由 `load_targets` 完整验证并返回 `xy`；随后在相同 `authenticated_manifest` 下用 `formal_data_store_v5.load_group` 读取所有 target 字段，断言其 `xy` 与 loader 返回逐元素相同。
- `load_group` 对每个 `.npy` 先核对 manifest SHA、禁止符号链接、`allow_pickle=False`，再核对 dtype 和 tail shape；没有未认证的直接 `np.load(path)`。
- 浮点报告 finite min/max 以及 NaN/+Inf/-Inf；整数报告 min/max 和零异常计数；布尔报告 min/max、true 数和比例；Unicode 标识只报告 unique 数和排序值 SHA，不输出字符串 extrema。
- mask 比例以完整 padded store mask 为分母，报告中明确这一点；不把它解释为模型性能。

## 6. runner 与权限

- `first_d0_loader_check_runner_v1.py` 只接受 `loader-v6-upload` 或 `loader-numeric-check`，记录目录分别唯一且必须不存在。
- 两动作均要求 087 loader PASS；数值动作额外要求 086 工程验收状态、完成记录和回复 SHA 精确匹配。
- 上传动作要求 server write=true，但 real/numeric/loader execution=false；数值动作相反，server write=false、real/numeric/loader execution=true。
- 两动作共同拒绝 formal extraction、DB、地图、mini、安装、GPU、模型和科学分析授权。
- SCP 只指向本线 code 目录的 `formal_data_load_v6.py.partial`；numeric shell 中没有 SCP、重定向到服务器文件或文件写 API。
- runner 使用 frozen v3 的 OpenSSH/SCP argv、`subprocess` `shell=False`、原始 stdin 流和二进制 stdout/stderr 落盘；私钥路径不写记录。

## 7. 当前结论

静态参数、路径和授权字段与 loader v6 的解析/校验代码一致。尚未执行 upload 或 loader，尚未读取任何数组；本结论等待 Claude 复审，不能作为服务器授权。
