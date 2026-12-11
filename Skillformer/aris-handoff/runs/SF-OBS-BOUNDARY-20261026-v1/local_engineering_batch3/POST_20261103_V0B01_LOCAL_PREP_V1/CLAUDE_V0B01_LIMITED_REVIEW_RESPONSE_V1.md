VERDICT: PASS（v0b01 local bundle / pre-execution binding PASS）

这个 PASS 不授权任何服务器动作，也不是数据验收或科学结论。

## 核对（全部成立）

1. **清单：** manifest（`82c5c9c7…`）中 29 个文件的 SHA 全部相符；policy 里没有 v0b01 条目。
2. **父日志：** 40 个，来自 V0 revision 6（`a19669b7…`），按字典序排列，没有重复，全部为 `NOT_STARTED`，正好是 130 个未开始 V0 中的前 40 个，全部属于 Las Vegas。plan 固定了这个 revision 和它的 SHA。
3. **V0 链路：** 40 个父日志的 extraction request 都是 `role=V0`、`targets=true`。control policy 的 roles 都是 `[V0]`，地图版本是 `nuplan-maps-v1.0`，`CUDA_VISIBLE_DEVICES=` 只出现一次，并且为空。
4. **时钟和时间：** t8c1102b 被 driver v13 接受，18:20 时测量年龄仍不到 24 小时（19:52 过期）。cutoff = min(17:30, 18:50 − 2880 s) − 300 s = 17:25，两个校验器和真实的 `validate_plan` 结果一致。40 份 control policy 的到期时间都是 18:20。
5. **校验器：** bundle validator v2 和静态检查器的 CLI 都 exit 0，最长路径 232。控制脚本 996,004 B，低于 1 MiB，余量约 52 KB。
6. **init 草案：** `e0be5eb3…` 绑定 gate v10、runner v4、driver v13、ledger v2、plan、manifest 和请求，role 为 V0。文档中的 SHA 都和真实文件对得上；唯一一个不在本包里的是我的全量读取一核对回复，SHA 正确。
7. **真实入口走查：** 用等长路径、policy 副本，`running=false`，只替换 `Popen`。control-upload 和 batch-extract 都走到了 `ssh.exe`；driver 的 cutoff 是 17:25；close 后重新上锁；真实 policy、plan 和 V0 ledger 都没有变化。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。没有连接服务器，没有改真实 policy，临时目录已删除。
