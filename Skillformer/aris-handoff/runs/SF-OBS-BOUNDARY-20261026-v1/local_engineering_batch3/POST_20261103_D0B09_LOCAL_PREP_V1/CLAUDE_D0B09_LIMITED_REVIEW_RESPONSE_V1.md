VERDICT: PASS（d0b09 local bundle / pre-execution binding PASS）

这个 PASS 不授权任何服务器动作，也不是数据验收或科学结论。

## 核对（全部成立）

1. **清单：** manifest（`fe336387…`）列出的 28 个文件 SHA 全部相符。真实 policy 为 `ca95213b…`，里面没有 d0b09 条目。
2. **父日志：** 41 个，来自 D0 revision 264（`4224a335…`）。按字典序排列、没有重复、全部是 `NOT_STARTED`，正好是排除首个历史 D0 之后剩下的全部 D0，共 41 个：Boston 15、Pittsburgh 13、Singapore 13。plan 固定了这个 revision 和 SHA。
3. **时钟：** 使用 t8c1102b（`58c013be…`），真实 driver v13 接受；到 14:50 测量年龄仍不满 24 小时。
4. **时间：** cutoff = min(14:00, 18:50 − 2880 s) − 300 s = 13:55。两个校验器和 policy 副本上的真实 `validate_plan` 都算出 05:55Z。41 份 control policy 都在 14:50 到期。
5. **校验器：** 我用 CLI 重跑了 bundle validator v2 和静态检查器，都 exit 0；最长路径 232。控制脚本 807,188 B，小于 1 MiB。
6. **init 草案：** `6ac22ca9…` 精确绑定 gate v10、runner v4、driver v13、ledger v2、plan、manifest 和请求。包内所有文档里出现的 64 位 SHA，我都和真实文件对过，没有未知值。
7. **共存与 VPN：** 请求第 122–127 行写的是 `running=false`、五项全为 null。VPN 检查引用 d0b08 的 V2 用户原文，方式相同。
8. **真实入口走查（等长路径、policy 副本、`running=false`、只替换 `Popen`）：** control-upload 走到了 `ssh.exe`、`shell=False`。batch-extract 的 driver cutoff 为 13:55，worker 的 `Popen` 被捕获，argv 和记录一致；close 之后重新上锁。真实 policy、plan 和 ledger 都没有变化。

## 提醒

41 个父日志按上午的速度大约要 2 小时。如果 11:30 前后启动，13:30 左右结束，离 13:55 的 cutoff 有余量；遇到门禁等待时，最后几个可能会保持 NOT_STARTED。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。没有连接服务器，没有改真实 policy，临时目录已删除。
