Approve codec-1（续）：我批准以下两项服务器动作按顺序执行，批准在 2026-11-06 23:59:59+08:00 前有效。codec-1 task 必须在 15:45 前 open；过了 15:45 还没 open 就停，交给我。

依据：之前的 codec-1 task 批准原文及其中各项依据（2aebeef2…、fb5fb905…、eff6ce54…、84598ccf…），以及 Codex 停止证据 CODEC1_TASK_REBIND_FIELD_DIFF_AND_BLOCK_V1.json（fccd51fc…）。

我确认：另一主线今天没有动作，且从现在起至少 491 分钟内不会在服务器上有新动作；running=false，五项共存字段全部为 null；本机全程保持唤醒；read2-final-20261105-hold 继续有效，不释放；K 线当前没有其他真实条目在运行。

一、重新生成（仅限本地机械改动）
1. 将包内 training_request.json、spec controls、upload plan、task plan 中的包条目名和根路径一律改成 a4_codec1_bundle_20261106_v3，并重算由此引起变化的 SHA。
2. 最终 spec 的改动只有三项：status 从 DRAFT 改为 READY_FOR_SEPARATE_USER_APPROVAL，per_task_user_execution_authorized=true，以及任务专用的 policy 投影 pin。upload plan 的限额仍为 120 s / 2097152 B / output null。
3. 生成相对已复审草案的字段级 diff。只要出现以上三类以外的任何变化（四个清单 SHA、G1 plan d21c073d…、H、限额、训练参数、模块 SHA 都不得变），就停止。
4. 全文检查最终包、spec 和两份 plan，不得再出现 bundle_20261106_v1 或 _v2。
5. 在 policy 副本上用真实 gate/runner 依次走 upload v3 和 task，各走到注入的 SSH Popen；真实 v4 preflight 必须 PASS。以上全部 PASS 才继续。

二、上传 a4_codec1_bundle_20261106_v3（ATTEMPT1），一次
VPN 用无参数 rasdial 检查；连不上只允许执行一次 rasdial NEWSLAB442。时钟沿用有效记录，过期就按原方法测一次。先全锁 init 再 open，只对 runner v2 这一条命令申请 require_escalated，运行一次，然后先 close 再验收。32 项 SHA 全部一一匹配才算 PASS。失败就停止，不进入第三步。

三、codec-1 task：a4_codec1_task_20261106_v1（ATTEMPT1），一次
前驱为 D0 和 V0 两个角色的 PASS，加上 a4_codec1_bundle_20261106_v3 的 upload PASS。其余步骤与之前的 task 批准原文第 3–8 步完全相同：限额 28800 s / 16777216 B / 25165824 B，静默窗口 491 分钟，现场检查 GPU，忙就 exit 3 不轮询，先 close 再验收。

结果处理同前：PASS 就回报全部 SHA、所选 epoch 和双侧时间；BUSY、失败、超时或状态未知时，保留现场和 hold，交给我决定。不做 raw/output_only，不冻结 U。
