# 批准附言：CL v0.90 P2（一次只读 SSH）与 P3 报告

批准时间：2026-10-31 09:15（UTC+08:00）。批准人：用户（研究负责人）。

绑定：远端脚本 `remote_c2r_0001_readonly_fix2.py`（= stdin）607087f1483259261265a16f218738fa5db30866bfe0c8ca2cea9d9bea39c40b；runner `run_c2r_0001_readonly_fix2.py` ae3def295893001c7ddd61b30e9661fc5ed1abb29466b0d38408a5424ea5ab46（其 `APPROVAL_LINE` 第 39 行为「批准 CL v0.90：0001 失败只读核查」，第 41 行 `EXPECTED_STDIN_SHA` 同上）；fix2 附言 `APPROVAL_NOTE_CL_v0_90_P1_fix2.md` 2dc70fd2…；fix 附言 bcac418d…；P1 附言 bde2403f…；提示 `PROMPT_CL_v0_90_c2r_0001_readonly_check.md` fa3c3979…。冲突时本附言优先，其次 fix2、fix、P1 附言与提示。

## 用户原文（逐字）

fix2 审阅通过，可以进入 P2。
我已读修正说明、关键代码与夹具证据；新清单 197/197、fix1 的 105/105、原版 35/35 个 SHA 均一致，测试未重跑。两处缺口已闭合：实际读取量受限且失败读取照样扣预算；任何未完成项都会使汇总 complete 为 false。
你提出的两项语义和三处连带修改都接受。产物根不存在时的 complete:true 仅表示空哈希组检查完整，不表示残留正常或证据齐全；P3 必须结合目录状态单列异常。checker_plan.json 的完整性单独判断。旧用例数量差一已核清，是套件自检的元断言，不是漏跑功能用例。
为与 runner 的授权词完全一致，批准原文如下：
批准 CL v0.90：0001 失败只读核查。
本次仅授权 P2 一次只读 SSH，以及随后 P3 报告，绑定：

* 远端脚本：remote_c2r_0001_readonly_fix2.py
* stdin SHA：607087f1483259261265a16f218738fa5db30866bfe0c8ca2cea9d9bea39c40b
* runner：run_c2r_0001_readonly_fix2.py
* runner SHA：ae3def295893001c7ddd61b30e9661fc5ed1abb29466b0d38408a5424ea5ab46

新开执行会话，只认已绑定文件，不使用旧记忆里的版本。SSH 前重新核 SHA，并由用户在执行会话确认其他会话与闲置终端已处理、VPN 已连接；这条批准不代替现场确认。远端先按脚本执行 nvidia-smi。
只允许一次尝试。失败、255、超时或结果不明，保存证据、报告后停，不重试、不补查；成功则完成 P3 后停。链接拒绝、无权限、超限或缺失如实保留，不现场放宽读取范围。
P3 按既定计数可比性与 ActiveEnterTimestamp 解释规则逐级判断；不把退出码 0、空组 complete 或当前时间戳当作历史证明。产物根若确认不存在，单列异常。
不运行 EXPECT、VERIFY 或残留验收，不重跑批次，不更改资源、账本或产物。CL92 P2 仍在本次报告交付后另批。

## 审查方附注（非用户原文；与上文冲突以上文为准）

- 审查方已在设备上核对 runner 第 39 行 `APPROVAL_LINE = '批准 CL v0.90：0001 失败只读核查'`，第 292–293 行要求 argv[1] 与之逐字相同；第 41 行 `EXPECTED_STDIN_SHA` = 607087f1…。审查方 09:1x 建议的批准行「批准 CL v0.90 P2：一次只读 SSH……」与 runner 授权词不一致，用户已改用一致的原文。
