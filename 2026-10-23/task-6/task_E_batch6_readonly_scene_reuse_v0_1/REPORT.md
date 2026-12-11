# E 第6批固定只读场景复用：本机交付

实现完成；本机已执行用例无预期差异，但真实 hardlink/symlink/junction 三项夹具被 Windows 权限拒绝，覆盖未完成。不是 Linux 真实接合 PASS，不作生产放行判断。

## 变更与交接

仅修改 `code/external_approval_contract.py` 与 `code/run_dynamic_autobot_sample.py`。前者增加固定 batch6 来源绑定、恢复总计划投影、request/runtime 精确派生及只读域不重叠检查；后者增加显式 manifest allowlist 读取分支。新增批次字段为 `readonly_scene_reuse` 和用于校验新 `production_manifest.json` 的 `batch_index`。完整 D 传递契约见 CONTRACT.md；原 CLI/退出码/回执未变。

source_root 只能是现有 PROJECT 下原 `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0006/scenes`。固定3532身份、规范化物理路径、名字与完整 SHA 共同形成 allowlist；新旧 manifest 整行和列表顺序一致，再与冻结成员闭合。mapping 解析只能落到每个对应文件。新四份元数据仍必须在新 artifactroot/index 下，不能把 artifactroot 放大为 PROJECT。

source_manifest 只证明绑定的当前内容/来源，不补造213场景历史账本保证。原恢复批准、完成证明、风险接受、旧 HELD 精确例外等要求保持不变。所有真实样本、场景、manifest、mapping、C/D 文件及原交付均未改。

## 实际测试结果

| 检查 | 结果 | 原始证据 |
|---|---|---|
| 原 v0.13 常规批准回归 | 15 tests，0 failure/error | outputs/RAW_CASES_AND_RESULTS_FINAL.json |
| 原固定 batch6 恢复批准回归 | 51 cases，0 mismatch | 同上 |
| 新固定来源读取/派生/边界用例 | 70 项记录，67 项执行符合预期，3 项 NOT_RUN | outputs/READONLY_RAW_INPUTS_RESULTS.json |
| 原文件与不受影响函数 | 原哈希匹配；5份支持代码逐字节不变；不受影响函数 AST 相同 | outputs/ORIGINAL_SOURCES_AND_AST.json |

新增正例实际调用 `native_inputs`，读取3532份微小合成非 SDK 文件并核 SHA；实际调用共享 `validate_production` / `validate_boundary`，验证新旧索引分离、生产总计划派生和隔离写域。身份/路径/SHA 错、重复、多/缺、乱序、未知字段、错批/根/schema/binding、未登记同字节文件、mapping 绝对/缺项/多项/指错、四元数据错位置/哈希、生产 request/runtime 篡改及隔离 output/ledger/socket 越界均拒绝。

原 D v0.46 `prepare_writer` 与 E `execute` 的 batch6/batch7 非复用合成回归实际调用同一新版共享校验；E 随后仍被原冻结 formal-plan hash 闸拒绝，没有到 writer。**D 对新增字段的实际传播没有修改或执行**，只交付契约。未运行 C CLI、SDK、H5、GPU、账本 RPC、SSH、部署或生产。

测试 PROJECT 显式映射为 `D:\Codex\2026-10-23\task-6\e6ro02`；生产代码 PROJECT 常量未变。测试使用合成批准与非登记 formal SHA，不是可执行的生产批准。真实 pending 仍 false。

## 未完成的三项真实文件系统覆盖

- `os.link` 创建合成 hardlink：WinError 5，拒绝访问；首次夹具目录见 INITIAL_ATTEMPT.md。未重试。
- `os.symlink` 创建 `e6ro02/isolation/c049/scenes/link`：WinError 1314，客户端没有所需特权。未重试。
- `mklink /J` 创建 `e6ro02/isolation/c050/scenes/link`：returncode 1、stderr“拒绝访问。”。未重试。

这些都是**夹具创建被拒绝、尚未进入对应真实链接校验**，不是校验成功。另通过 actual native_inputs 做了明确标记的 nlink=2、S_IFLNK、reparse 0x400 故障注入，均报原拒绝错误；不等同于三项真实文件系统覆盖。未改系统权限、未提权绕过拒绝。其余独立批准/边界测试已完成，结果确定。

首次长路径夹具的正例被 Windows MAX_PATH 拒绝，随后缩短合成路径完成正例；原 no_link_realpath 未改。首轮随后被硬链接夹具权限错误中断，现场保留，详见 outputs/INITIAL_ATTEMPT.md。短路径轮被 junction 夹具权限错误中断后，使用 `tests/complete_safe_cases.py` 完成独立用例；逐项原始结果均保留，不重做被拒绝操作。

## SHA / 复现 / 剩余边界

- external_approval_contract.py：`4ba83f7c4e6b146341bf859b9abd091f9f2117121d51959b45336f95c3832f59`
- run_dynamic_autobot_sample.py：`74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c`
- 全部代码/配置/测试/结果 SHA：HANDOFF.json、FILES_SHA256.json；最小差异：MINIMAL.patch。

本机执行命令依次是 `python -B tests/run_local_cases.py`、`python -u -B tests/test_readonly_scene_reuse.py`、`python -u -B tests/complete_safe_cases.py`、`python -B tests/verify_readonly_sources.py`（来源核验在新代码定稿后执行，后续未改代码）。常规/恢复测试 exit 0，新增短路径首轮 exit 1（junction 夹具创建被拒绝），安全补全 exit 0（只表示已执行用例无不符，不掩盖3项 NOT_RUN）。脚本拒绝覆盖已有证据；不要直接重跑到同一目录。合成文件输入以 ZIP 保存，原始 JSON 含完整输入/错误/输出；夹具绝对路径是当次本机路径，不是生产来源。

其余待办：D 按 CONTRACT 绑定/传递新增字段、真正 Linux 隔离接合及未完成真实链接覆盖，均未由 E 执行；不是未知结果，也不代表生产权限。预处理、目标资格、checker、预占、账本、H5/fileobj、进程守卫、运行生命周期与四预算闸保持不变。此实现到此停止，不扩展通用外部数据来源管理。
