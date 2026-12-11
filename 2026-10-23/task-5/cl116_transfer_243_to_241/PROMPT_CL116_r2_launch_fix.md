# CL116 r2：启动脚本修正后重新启动

## 本补充的效力
本文件只改动 CL116 的启动工具。除下列改动外，其余一切（目的、依据、工具行为、已知影响、禁止事项、状态读取方式、报告格式、停止条件）仍按原 PROMPT：`PROMPT_CL116_transfer_243_to_241.md`（`91b89f44219d5d570175344670dcc0dc2373b33d65081580c421e447b3901eb0`）执行。两者冲突时以本文件为准。

## 第一次启动的结果与原因（审查方已核）
- 第一次启动（`evidence\launch\`，stdout SHA256 `9c5ce5a5176857edc74cbb40b3691bb8958829b81a31ab75ebb19bcc9fd81dc9`）rc=0、无结束标记，输出在 `avail=… need=…` 行后中断。执行方按停止条件停止并报告（`REPORT_CL116.md` `6ab4bc68b49bbbc6c8ed62592bf49f7d8df964963786269d7f477da139398c56`）。
- 原因：`tool\launch_241.sh` 第 17 行检查 243 连通性的 `ssh ... thsxw@10.4.42.243 true` 没有加 `-n`。启动脚本本身是经 stdin 送进 `bash -s` 的，这条 ssh 把脚本剩余内容当作自己的输入读走并送给 243 上的 `true`（`true` 不读输入），bash 随后读到结尾正常退出。审查方在本地用"会读 stdin 的假 ssh"复现了完全相同的输出（停在 avail 行、rc=0、无结束标记）。
- 由此推断（依据脚本顺序与复现）：243 上只执行了 `true`；241 上没有创建任何目录或文件，也没有启动后台任务，因为 `mkdir` 和启动都在第 17 行之后。r2 启动的第一项预检（`/mnt/evo/thsxw` 已存在则 STOP）会直接验证这一点，所以重新启动前不需要单独的状态读取。

## 改动（只有这一处逻辑改动）
- `tool_r2\launch_241.sh`：第 17 行改为 `ssh -n ... thsxw@10.4.42.243 true < /dev/null`；第 2 行注释注明 r2。其余逐字相同（`diff` 只有这两行）。
- `tool_r2\run_cl116.py`：绑定新的启动脚本 SHA；启动输出写到 `evidence\launch_02\`（已存在则拒绝），不复用也不覆盖第一次的 `evidence\launch\`；状态读取仍写 `evidence\status_K\`。
- `tool_r2\status_241.sh` 与 `tool_r2\expected_h5.sha256` 与原版逐字相同。
- 原 `tool\` 目录保留不动，作为第一次启动的证据；不再运行。

## 绑定文件（禁止修改）
工作目录：`D:\Codex\2026-10-23\task-5\cl116_transfer_243_to_241\`
- `tool_r2\launch_241.sh`      SHA256 `bd639b4040a9d9cb3951c209f0d57a1e42a5fdff8caabb70ef7ffee9011e0565`
- `tool_r2\status_241.sh`      SHA256 `c8c7cef4c57d1f511ecd10d64e2b128e2aaaf5ab38b7c8bf0792a277b7cabe34`
- `tool_r2\run_cl116.py`       SHA256 `5317ed788255a49e410626a4059fecca7d79edfdb3f593d92e3f263dfbfda494`
- `tool_r2\expected_h5.sha256` SHA256 `5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db`

## 审查方本地测试（假 ssh 会读空 stdin，模拟真实行为）
- 旧版启动脚本：输出停在 avail 行，rc=0，无结束标记，什么都没有创建（与第一次启动一致）。
- r2 启动脚本：打印 `243 reachable with key`、`launched_pid`、结束标记；后台任务在数据与期望值一致时 40/40 OK、`STATUS=DONE`；源目录缺失时 `STATUS=FAILED` 并停在出错项。
- r2 runner：第二次启动被拒绝（`evidence\launch_02\` 已存在）；第一次的 `evidence\launch\` 存在时不影响 r2 启动。

## 步骤
0. 请用户确认 VPN 已连接。
1. 核对上面四个绑定文件的 SHA256，任一不一致 → 停止报告。
2. 运行一次 `python tool_r2\run_cl116.py launch`。在 `REPORT_CL116.md` 追加"启动 r2"一节，摘录内容按原 PROMPT 步骤 2；如出现 `STOP`（包括 `/mnt/evo/thsxw already exists`），原文报告并停止。
3. 之后的状态读取改用 `python tool_r2\run_cl116.py status K`，每次须用户发出「批准 CL116 状态读取 #K」。
4. 每次更新报告后重写 `SHA256SUMS_CL116.txt`，覆盖 `evidence\` 下全部文件、报告和本文件。

启动批准语句：「批准 CL116 r2：243→241 传输重新启动」
