VERDICT: PASS（d0b08 local bundle / pre-execution binding PASS）

这个 PASS 不授权任何服务器动作，也不是数据验收或科学结论。

## 核对（全部成立）

1. **清单：** manifest（`fddbc2ed…`）列出 29 个文件，SHA 全部相符。真实 policy 是 `5c5a6f3f…`，其中没有 d0b08 条目。
2. **父日志：** 共 40 个，来自 D0 revision 184（`58395a29…`）。按字典序排列，没有重复，全部是 `NOT_STARTED`，正好是排除首个历史 D0 之后的前 40 个，和 d0b07 相同。其中 Pittsburgh 15 个、Singapore 25 个。
3. **时钟：** 使用 t8c1102b（`58c013be…`），真实 driver v13 接受。截至 13:20 测量时间不满 24 小时（今天 19:52 到期）。
4. **时间：** cutoff = min(12:30, 14:30 − 2880 s) − 300 s = 12:25。两个校验器和 policy 副本上的真实 `validate_plan` 都算出 04:25Z。40 份 control policy 都在 13:20 到期，满足不早于 cutoff + 3000 s。
5. **校验器：** 用 CLI 重跑 bundle validator v2 和静态检查器，都 exit 0，最长路径 232。控制脚本 801,455 B，小于 1 MiB。两次 canonical 格式失败的记录都保留了。
6. **init 草案：** `61c62662…` 精确绑定 gate v10、runner v4、driver v13、ledger v2、plan、manifest 和请求，role 为 D0。执行请求、准备报告和 VPN 原文 V2 里的每一个 64 位 SHA，我都和真实文件对过，没有未知值。
7. **共存字段：** 请求第 118–123 行把 `running` 写为 false，五个共存字段全部为 null，符合 T8 已结束这一事实和 gate v10 的规则。
8. **真实入口走查：** 等长路径、policy 副本、`running=false`、五项为 null，只替换 `Popen`。具体结果：
   - gate v10 用真实 init 草案完成 init 和 open；control-upload 走到 `ssh.exe`、`shell=False`；
   - 换新副本，登记合成 control PASS 后 open batch-extract，driver 给出的 cutoff 为 12:25；
   - worker `Popen` 被捕获，`worker_argv.json` 与捕获结果一致；close 后条目重新上锁；
   - 真实 policy、plan 和 ledger 都没有变化。
9. **VPN：** 请求第 129–132 行与用户原文一致：只对不带参数的 `rasdial` 申请提权；输出里没有 NEWSLAB442 就停下来交给用户；不重连，不输入凭据，不用 SSH。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。没有连接服务器，没有改真实 policy，临时目录已删除。
