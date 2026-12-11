# Manifest：k_read1_sup upload唯一执行与验收

合同SF-OBS-BOUNDARY-20261026-v1。日期2026-11-02。
SHA-256按原件字节计算；本manifest自身SHA另在交付消息给出。

| 路径（相对本目录） | 字节 | SHA-256 |
|---|---:|---|
| `CLOSE_AUDIT_V1.json` | 806 | `cb53333cf8d6573087ed7083ac12edf6ea37b2f0e36bad0061be63adc156628a` |
| `HOLD_RELEASE_RECORD_V1.json` | 836 | `41e1404de71b113ce61b8b552e3e181793cb87e40c215d5121703b43a0eaabe3` |
| `INIT_AUDIT_V1.json` | 805 | `563e9db161dd59a3be8333277af531f73465b2e8cde91bdada9bc455ee04e1b7` |
| `METHOD_AFTER_V1.md` | 1281 | `103ed72d0f486896a738a0020a63a5c0fe8d4b90be6d5c7d7dde0922c2b51bd7` |
| `METHOD_BEFORE_V1.md` | 1131 | `8c6e0e61c9c5cb65747e807d50543504f2875f59dc1fffa57439e01c7564dbc6` |
| `OPEN_AUDIT_V1.json` | 984 | `bb94a7258d5d55f0372a78b5d16ff6f759bd38fcc78d78fd17613a13db05ffb4` |
| `RESULT_AUDIT_V1.json` | 837 | `594219bf9da9a35b17e31bba71ab816da20b0b6c012b1d014b6f7fa42ebf9110` |
| `UPLOAD_EXECUTION_AND_ACCEPTANCE_REPORT_V1.md` | 4515 | `ffd91d2ad937979dc7def1d11ccc3586d4bd7491654ba201cdcef70680643c0f` |
| `USER_APPROVAL_V1.json` | 4827 | `f6f974807b3f7794bc0d48ec2b408092c701ee08e2b4f7ee336cc2a8caf132af` |
| `../../KR1/k_read1_sup/ATTEMPT1/METHOD.json` | 1636 | `89a18db12e7119e1605da1d65ef0108e742599e2e46e9756e1b87b0a5700bed2` |
| `../../KR1/k_read1_sup/ATTEMPT1/stderr.bin` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `../../KR1/k_read1_sup/ATTEMPT1/stdout.bin` | 1623 | `55f453955d0b5f920e5d43c7c6aec1ea8c564bebd582dc33b3c23c7f51302c8d` |
| `../../KR1/k_read1_sup/ATTEMPT1/SUMMARY.json` | 667 | `51ccc70c52d174bab51f98a50117c8ee73f1d3250db92eac60614964eb27435f` |

结论PASS，用户预定hold已自动释放，全部policy开关全锁。
最终policy SHA `cce3a984afa4ef8c99d8f6f8917c1c6108c817952389ac8e6b997f608f59c1db`。
read条目不存在，未执行read、DB读取、GPU、K/A4或训练。服务器仅一次upload，10/10 SHA通过。

执行链复审回复（原件位于本目录上一级）SHA：
`6e6946033dbad6b1a124c8d4f4001f462d283b5928b5da009d2980604c154c20`。
身份Claude Opus5.5 / Anthropic / Claude，cross-family，非fresh；non-blocking已登记tracker。

本地起止（+08）：23:06:58.929587–23:07:30.504089。
服务器原始UTC：15:02:58.194103–15:03:28.311179。
Hold释放（+08）：23:08:13.521220。
