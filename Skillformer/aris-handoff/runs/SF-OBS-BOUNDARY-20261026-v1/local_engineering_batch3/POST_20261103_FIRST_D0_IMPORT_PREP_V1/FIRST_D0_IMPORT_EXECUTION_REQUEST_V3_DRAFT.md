# 历史首个 D0 回执请求 V3：WK 已结束分支，仍未授权

对象：D0 `2021.05.14.00.01.18_veh-30`。

当前事实依据是 `USER_WK_ENDED_CONFIRMATION_V3.md`：WK 已于 2026-11-04 05:00 结束。当前分支因此固定为 `running=false`，五项共存字段全部为 `null`；`CURRENT_BRANCH_SELECTED_V3.json` 选定 `WK_ENDED_FALSE_APPROVAL_NOT_AUTHORIZED_V1.json`。V1/V2、旧 WK=true 选择和原用户确认均保留为历史，不能作为当前事实使用。

门禁绑定的原 V5 请求 SHA 仍为 `1df92be5dd7a0546b4221e1acdf6fea3756eb397de3aef0dab6e1be8e6a9c2f8`；gate v3 SHA `487d99f68c9b0f348d88319f71ca7fef5044c4fc9cfeec66179d01d4b09384c5`；runner v4 SHA `48525288dc93d1197ee82c91fb4d88087f280e4bf1c240d3f7b988f4b6409714`。本封面不修改这些已审工具或原请求字节。

未来若获逐项批准，唯一 runner 命令仍为 Python 3.9.13 `-I -B aris-handoff/tools/first_d0_metadata_receipt_runner_v4.py metadata-receipt`，且只对该命令申请网络权限。当前模板保持 `NOT_REVIEWED`，review SHA、用户执行批准、hold、VPN、awake、具体窗口均未填写；因此不可执行，也不得初始化真实条目。

原只读边界保持：只读固定 JSON/文本并对数组做 `lstat`，不打开数组内容、DB、地图、模型或 GPU；四项门槛等待、工具 600 秒、远端 2,520 秒、本机 2,580 秒、单次 runner、先 close 再验收/登记、无重试/清理/自动重连均不变。WK 共存分支关于服务器起止时钟的承诺不适用于当前 `running=false` 分支；任何未来请求仍须如实写明当时适用的时间记录要求。

真实回执在生成、验收并经用户另行批准导入前，读取二 catalog 中这个父日志继续留空。本草案不授权服务器连接、真实数据读取、policy 写入、回执导入、K、A4 或训练。
