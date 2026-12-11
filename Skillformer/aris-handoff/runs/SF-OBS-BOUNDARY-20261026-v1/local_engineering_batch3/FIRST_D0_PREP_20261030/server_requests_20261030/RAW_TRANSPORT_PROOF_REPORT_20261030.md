# Python 原始字节传输本机证明

日期：2026-10-30（北京时间）  
合同：`SF-OBS-BOUNDARY-20261026-v1`  
状态：`PASS / LOCAL_WSL_ONLY / SERVER_NOT_CONTACTED`

## 结论

新的固定执行器使用 `subprocess.Popen(..., stdin=PIPE, shell=False)`，以二进制模式打开脚本并逐块原样写入 stdin；不经过 PowerShell 字符串、管道或编码转换。

同一份无害脚本 `raw_transport_probe_v1.sh`：

- 文件大小：238 B；
- 文件/发送端/WSL 接收端 SHA-256 均为 `774db087a3a9fa7c9fed2988c4efd5326485a54560fad75643aed39b075ef6db`；
- `PROBE_EXIT_CODE=0` 时，WSL 内层 `bash -s` 返回 0，Python 观察到的直接 returncode 为 0；
- `PROBE_EXIT_CODE=7` 时，WSL 内层 `bash -s` 返回 7，Python 观察到的直接 returncode 为 7；
- 两次 `tee` 返回 0，stderr 均为空。

因此本机证据支持：该传输路径没有增加 BOM、CRLF 或尾部字节，且非零退出码不会被 PowerShell 丢失或改写。

## 实际解释器

- 路径：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`
- 实现：CPython
- 版本：3.9.13
- 参数：`-I -B`

执行器：`aris-handoff/tools/first_d0_server_request_runner_v2.py`，SHA-256 `14964b6479bddcc1d54b89297bf26155a22dca94170888313c98ade6e88fb6f5`。

## 证据

- 机器可读报告：`RAW_TRANSPORT_PROOF_V1_20261030/REPORT.json`，SHA-256 `5446466655987233b28319cf99e9b637fc003200f0b0ebeae6c1ac0eafbd479f`；
- exit 0 回执 SHA-256：`9da32ade77b32b023afd5d2e3f87ababb0655ef298247449f1e1e2fda3bf22c9`；
- exit 7 回执 SHA-256：`64c06bb2c0656a20a504cbbfebb6efe58971fe7bce710b37dd407cbce76ae5e2`。

本次没有连接实验室服务器，没有读取真实数据或 mini，没有安装依赖，没有使用 GPU。测试完成后，local-proof 授权已重新置为 false。
