# 079 P2 本地修复与合成测试报告

状态：实现与本机 WSL 合成测试完成，尚未复审。按用户要求不自审，等待 Claude 复审。

## 1. 变更范围

新增并保留版本：

| 文件 | 字节 | SHA-256 | 作用 |
|---|---:|---|---|
| `tools/formal_data_load_v6.py` | 14,694 | `fad526dd182859e6d8b64a95b4ff10d08fc3977329372cb929aa4da54893e5c2` | 在打开数值组前要求 canonical `summary.json`，核对其与 manifest、角色、计数及提取 provenance 的绑定；另以授权中的精确 SHA 固定 v6 loader 自身 |
| `tools/test_formal_data_load_v6.py` | 4,607 | `3624a91bdd24d9a9d9684ad04bb85d09bd40b0e94edc6b14d350acedc6b66185` | 覆盖 summary 缺失、不绑定、成功加载、loader 自身 SHA 不符 |
| `tools/deploy_server_v2_selftest_v2.py` | 11,372 | `a6a7674a10fcc78c0aa0ca3b65a582fe1ddb43d3fbe354e6969198e3a2eb90f2` | 部署自测第一实现；每步直接落盘、断言结果、传播非零退出码、失败保留证据 |
| `tools/test_deploy_server_v2_selftest_v2.py` | 3,856 | `a5f354a0ba39acb4578b8002e75bce43aa171aaed939cde7f18253fce1f40526` | v2 测试；在 Python 3.9 夹具初始化处暴露 `Path.write_text(newline=...)` 不兼容 |
| `tools/deploy_server_v2_selftest_v3.py` | 11,361 | `5a723d549c9ec5979f0f59c9614b4fe112decaa42f69fb3b804844f9a86731f5` | 保留 v2 后的新版本；仅把生成脚本改为明确 UTF-8 字节写入，修复 Python 3.9 兼容性 |
| `tools/test_deploy_server_v2_selftest_v3.py` | 3,786 | `d48627a15c996ac67de51a3e9d84145b67597516aff0fd2bd587944ba0c992eb` | v3 合成测试 |

旧版未修改：

- `formal_data_load_v5.py`：`877b4c522a8be2d63debd372679d9335908b46189fcb71d5e268fe988d4f18ac`
- `deploy_server_v2.py`：`000ee4479cc7d77ad874fe7ac1308a1b4acf53635bf86fc5f155d5209a98d2fb`
- 原 `DEPLOY_v2_selftest/selftest.py`：`23117130854878d15c71d83b8191901e77c966a6fbbacf7c89d77a9899259bce`

已验收的首个 D0 服务器运行目录及本地回读证据目录均未修改。

## 2. loader v6 的失败关闭条件

`authenticated_manifest` 在任何 `load_group`/`.npy` 打开之前完成：

1. 原 v5 提取 closure、授权、角色和 manifest SHA 核验；
2. v6 loader 自身精确 SHA 核验；
3. 同目录 `summary.json` 必须存在、不是符号链接、大小不超过 1 MiB，且是 canonical JSON；
4. summary schema/角色/父日志数/记录数/provenance 必须与 manifest 一致；
5. summary 中对应的 `inputs_manifest_sha256` 或 `targets_manifest_sha256` 必须等于实际已授权 manifest 的 SHA。

因此 manifest 已发布但 summary 缺失或不绑定时，会在打开任何数值数组前拒绝。成功目录仍能加载 inputs 和 targets。loader v6 没有在本轮对首个 D0 真实产物运行；本轮只用 tempfile 中的合成 SQLite/数组。

## 3. 部署自测 v3 的修复

- 每个子步骤使用新证据目录，`argv.json`、`stdout.bin`、`stderr.bin` 和 `exit_code.txt` 直接落盘。
- 成功路径逐项断言 bundle 确定性、stage 扫描、生产测试数量/独立 `OK`/无 skip、写入边界、无 partial。
- 预期拒绝路径明确断言退出码 2 和 `STOPPED:` 诊断。
- 意外非零退出码原样传播；若预期失败却返回 0，则自测返回 1。
- 无论成功或失败都不删除证据；失败时写 `SELFTEST_RESULT.json` 并包含 `evidence_preserved=true`。

本轮没有执行完整 4.36 GB 环境包部署排练；测试以合成子程序直接验证退出码传播、期望结果断言和失败证据保留。完整排练仍须以后单独决定，不能用本轮单元测试冒充。

## 4. WSL 运行环境

- 解释器：`/home/thsxw/skillformer_envs/sf_server_cu128/bin/python`
- Python：3.9.25
- NumPy：2.0.2
- PyTorch：2.7.1+cu128
- nuplan-devkit：1.2.2
- `CUDA_VISIBLE_DEVICES` 为空；未使用 GPU。

环境记录 SHA-256：`49a40baa37dccd3dd64bad50c7a174d2db46026c659f5315561e9c579b15a123`。

## 5. 测试尝试

### 启动层记录

最初的内联 PowerShell 命令在启动前因内层 Python 文本被 PowerShell 解析而失败；没有进入 WSL、没有运行测试，也没有创建 attempt 目录。随后改用固定 `.sh` 命令记录。第一次受限 `bash -n` 在进入解析前被 `WSL/E_ACCESSDENIED` 拒绝；只对同一份脚本提升本机 WSL 权限后，`bash -n` 通过。

### WSL_SYNTHETIC_ATTEMPT1 — FAIL，完整保留

- 命令记录：`run_wsl_synthetic_tests_v1.sh`，SHA `26c52f99195c514349fe864fdd61e099f2039556b70466cff1cde00190bc7bd7`
- 测试退出码：1；`exit_code.txt` SHA `4355a46b19d348dc2f57c046f8ef63d4538ebb936000f3c9ee954a27460dd865`
- stderr SHA：`0d1523096fd3f43c88b0e14022acc41e889fdd29956ebcbdfe0e24655ee9f93c`
- 结果：loader v6 的 4 项测试全部 PASS；部署自测的 4 项均在夹具初始化阶段 ERROR。
- 原因：Python 3.9 的 `Path.write_text()` 不支持 `newline=`；未进入部署自测被测逻辑。
- 处理：不覆盖 v2，新增 v3，只修生成合成脚本的字节写入方式。

### WSL_SYNTHETIC_ATTEMPT2 — PASS

- 命令记录：`run_wsl_synthetic_tests_v2.sh`，SHA `ea265c7542e78779a5498a6673e72df4be95631ad8e53330dd63471656ae9017`
- 测试退出码：0；`exit_code.txt` SHA `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa`
- unittest 输出在 stderr（Python unittest 默认行为），SHA `1121039965197a6850e12de5345fc82b58b75531a9944f4fa2adc268b5376b21`
- stdout 为空，SHA `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- 结果：8/8 PASS，耗时 3.502 秒，无 skip。

通过项包括：manifest 已发布但 summary 缺失拒绝；summary 与 manifest 不绑定拒绝；成功目录 inputs/targets 往返；loader SHA 不符拒绝；子进程失败码 7 原样传播；预期拒绝结果断言；成功 JSON/流/exit 落盘；主流程首步失败码 9 原样传播且失败证据保留。

## 6. 边界

本轮没有连接服务器、读取真实数据或 mini、运行真实 loader、安装依赖或使用 GPU。没有生成全量提取可执行请求。没有自审或 reviewer 调用；下一步仅由 Claude 复审这些新文件、测试证据和设计草案。
