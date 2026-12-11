# mini 与 MTR 241 独立动作复审

复审日期为 2026-11-18（台北）。两项各用一名 fresh Codex reviewer。路由为 native Codex，申请 GPT-6 Astra、xhigh。实际服务模型和 effort 未向审查者暴露。两项均为同家族暂定复审，范围仅限本次所列动作。

## Mini 三锚点对齐

- 审查者 `/root/mini_action_review`。PASS，0 阻断项。
- 已审 [MINI_ACTION.json](MINI_ACTION.json) SHA-256 `bdbb2e8c08cb13d05cb359708e5d47fae7091869c7dee616b08d2054e70ba847`。
- 核对 live policy、精确摘要与有效期、固定的单次目录、三锚点 roster、R03 窗口校验及只查询选中的 90 行 XY。复审要求明确历史参与者、锚点交通灯、向量地图和采样包络元数据访问范围，已写入请求。通过的证据范围为 R03 存储与适配器的逐字节对齐。
- 执行方离线验证为合成 SQLite 4 项全部通过，确认有 90 次唯一 XY 查询，缺锚点时在未来 XY 查询前失败。WSL 隔离导入通过，已核对现有 nuPlan 的 ego rear-axle 使用数据库 ep.x/y。精确命令在真实 policy 全锁时拒绝，未创建尝试目录。

## MTR 241 工具链只读探测

- 审查者 `/root/mtr_action_review`。PASS，0 阻断项。
- 已审 [MTR_ACTION.json](MTR_ACTION.json) SHA-256 `103ac2a5c8531996c32f624ba154df98b88ad1d3f63c881c2f1761fb9e7f37f4`。
- 核对精确 SHA 与 live policy 拦截、一次 SSH、三把已知 241 主机公钥、远端 IP/端口核对、固定命令、超时、只读范围与回执条件。非阻断边界为工具链探测只能判断构建前提，PyTorch 头文件检查仅判断存在。
- 执行方离线验证为 Windows OpenSSH `-G` 解析及主机公钥检查、WSL `bash -n`、错误目标地址拒绝测试。精确命令在真实 policy 全锁时拒绝，未创建尝试目录。

两项动作均待用户分别批准。当前仅有本地合成、静态与拒绝路径证据。AutoBot-Ego 的 GPU 短跑等待真实 mini 对齐结果。
