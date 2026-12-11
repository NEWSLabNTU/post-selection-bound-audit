# CL989 正式联合读数交付

Tier 1 - 本报告记录既有正式产物上的单次后处理和文件核验。
Action: none

241 在指定目录核对定稿脚本与正式配置后，用演练第三版的解释器和资源设置对正式运行根执行了一次后处理。SSH 回执 6105 记录退出码 0，脚本正常完成。标准输出与标准错误已按原字节保存。[C01][C02][C03]

回执 6106 取回 joint/READINGS.json，共 46,464 字节。241 复制前的 SHA-256、正式联合目录清单中该文件的摘要、PC 落盘后实算的摘要三者一致，均为 `1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6`。逐场景文件留在 241。[C04][C05]

```claims
C01 | line | cl131_post_seed2_tools/phase_b/ssh_log/6105_10.4.42.241/meta.json | 7 | contains "rc"
C02 | sha | cl989_keyan3_dispatch_womd_open_readings/exec/POST_READ_STDOUT.txt | 14a61ec5a52b27ed37c345ec1227124e457b5e4a8420736d2f3b554fcafba5b6
C03 | sha | cl989_keyan3_dispatch_womd_open_readings/exec/POST_READ_SSH_STDERR.txt | c3e9df8d0ccd0d38a93c0b3bfcb23e9f9cc826eea8782616e4c2b1f46aca3f3b
C04 | sha | cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C05 | sha | cl989_keyan3_dispatch_womd_open_readings/exec/HASH_CHECK.json | bf68a3f0f2cebc640a206d93c90e76dd7670d847ccb521ce1ee7e56d749b0361
```
