# control-upload record-result 本地拒绝说明

- 第一次本地 `record-result` 调用把 `SUMMARY.json` 的 SHA-256 末尾字符 `a` 漏抄，传入
  `08f062575145cdb5d5ff813ed1d80eba73a3e642114b71b235f0a5cda0d2152`。
- 固定 gate 因 `runner SUMMARY SHA-256 differs` 返回非零；当时 policy SHA-256 仍为
  `d2115062d6c352be86b258d1686cc7b5630d968dfcf75db1c3b6d5c934ab7e7c`，目标 audit
  文件不存在，因此没有 policy 或 audit 写入。
- 从本地文件字节重新计算得到正确完整 SHA-256：
  `08f062575145cdb5d5ff813ed1d80eba73a3e642114b71b235f0a5cda0d2152a`。
- 随后使用正确 SHA 调用一次并成功登记 `FAILED`；成功 audit SHA-256 为
  `77889f71f9ca40fab75137c95e3811b99e18f6192f22a6da30a562d4c9795cb2`，最终 policy
  SHA-256 为 `ef54af565cb3321940778bdeb8beeb4208722fe5791e6813b28f3f121830a1a2`。
- 这两次都是纯本地 policy 门禁操作；没有因此连接服务器、重试上传或运行 batch-extract。

