# APPROVAL NOTE — CL v0.94 rev1 补充裁定 2

- 记录时间：2026-10-31 15:25（Asia/Taipei，UTC+08:00），用户消息原文如下，逐字保存。
- 并入同一轮 CL94 rev1。优先级：本附言 > APPROVAL_NOTE_CL_v0_94_rev1_supp1.md > APPROVAL_NOTE_CL_v0_94_rev1.md > 提示。补充裁定 1 第 2 项中「沿用绑定后端的身份判据」一句，以本附言为准：后端把读取失败当作退出，不能照搬；结算入口先做更严格的四态检查，再调用原接口。
- 绑定：
  - APPROVAL_NOTE_CL_v0_94_rev1_supp1.md `8592e232782e1d23f79a3563f7979ea2e33dc14d41ac2f4d48f58ea5bb6be99f`
  - APPROVAL_NOTE_CL_v0_94_rev1.md `e96e6304b5335a3d065cf2eac3bec745bc47816f3c16922503bf389cdbce8fe5`
  - PROMPT_CL_v0_94_rev1_local.md `a25802a8a848aabe2f54023293f57d905d95e3eec7a9bb97675b91bbcd7a738c`
  - src/entry_ledger.py `58c539c3e867546754a9df8b245e4adba9ea21b8f19a809fc85728eb65f47021`
  - 账本 cross_stage_ledger.py `81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f`

## 用户原文（逐字）

同意在 open_run 增加 boot_id 和 PID 命名空间身份，让这条可比较性要求有实际输入。我上一条“沿用后端判据”说得不准确：后端把读取失败也当退出，不能照搬；结算入口应先做更严格的四态检查，再调用原接口。这个纠正我会记下，仍并入同一轮 rev1。

派发文本可以用，末尾加下面这段即可，优先于此前关于“沿用后端判据”的表述：

**补充批准：CL94 rev1 的 open_run 记录实际 worker 自身的 boot_id 与 PID 命名空间标识，并与本次 PID、start_ticks、运行身份及 token 绑定。不能拿 launcher 的身份代替 worker。**

身份信息在申请预占前读取；读不到就停止启动。若预占已创建而绑定记录保存失败，保留未结状态并停止，不自动结算。

结算入口先验证同一可比较的 boot／PID 命名空间，再进行四态判断。缺失、不一致、权限拒绝或读取失败均为未知，拒绝调用 close_held；同一启动身份仍存在时也拒绝关闭。确认原进程退出后，才继续既有接口的其他检查。

本次新运行的关闭路径统一经过这个前置检查，始终传入绑定的 PID 和 start identity，不退回 

LEGACY_UNBOUND_PATH_QUIESCENCE。账本后端本轮不改；其余进程引用扫描的既有局限按原要求披露。

我说的不一定对，你要独立思考和辨析，也可以挑战
只补本次新记录和对应反例，不给历史记录补造 boot／namespace 身份，不处理旧 HELD。仍在 rev1 内一次交付，不增加新的准备任务。

三份存档 SHA 目前按你的设备核验记录；执行方开工前按派发文本复核即可。

## 审查方核对（不改变上文，仅供执行方定位）

- [已核] `entry_ledger.py` 第 142–157 行：`open_run` 先调用 `reserve`（第 153–154 行，载荷里没有 worker 身份），之后才在返回值里读 `os.getpid()` 和 `_start_ticks`（第 157 行）。`_start_ticks` 读不到时返回 None，不拒绝（第 195–203 行）。按上文，这些读取要移到 `reserve` 之前，并补上 boot_id 和 PID 命名空间；任一项读不到，就在 `reserve` 之前停止。
- [已核] 账本 `reserve` 不接收 worker 身份，本轮也不改账本。所以绑定记录保存在账本之外，正是上文「预占已创建而绑定记录保存失败」那种情形会发生的地方。绑定记录写在哪里、按哪条已批准的写入路径写、是否计入预占字节，由执行方在报告里写明。
