# LOCAL_SYNTHETIC_TEST_ATTEMPT4 封套失败记录

- Windows Python 3.9.13 与 WSL `sf_server_cu128` Python 3.9.25 均实际运行了 18 项合成测试，两个测试进程退出码均为 0；原始 stdout、stderr、版本和退出码文件原样保留。
- 编排脚本随后在生成 `summary.json` 时失败：PowerShell 把 `True` 当成命令，而不是布尔字面量 `$true`。因此本目录没有 `summary.json`，封套状态为 `INCOMPLETE_ORCHESTRATION_FAILURE`，不能作为完整的一次 PASS 封套。
- 本次不覆盖、不清理、不重跑；修正后的脚本另存 v5，并使用新的 `LOCAL_SYNTHETIC_TEST_ATTEMPT5`。
- 本次没有连接服务器，没有读取真实数据、mini、数值数组或 208 字节排除文件，没有使用 GPU，也没有修改 execution policy。
