VERDICT: PASS（共卡 V3.2 增量的本地交付，0 blocking）

本次 PASS 不授权任何服务器动作。上传 `a4_codec1_bundle_20261106_v6` 和启动 `a4_codec1_task_20261106_v4`，都要由用户分别批准。

## 核对

1. **manifest。** 83 处 pin 全部校验通过。真实 policy（`a0a66a94…`）在测试前后不变；预注册（`d9d617a7…`）不变。
2. **6 个 diff，我逐行读过。**
   - plan gate v4：只删掉了 `cap == 4096`，整数检查和 256–32768 的范围检查都还在。
   - common v4：
     - CHAIN 和 REVIEWED 已切换到 v4/v6；
     - `training_request.json` 从静态包控制文件移到 `TASK_INPUTS`；
     - spec 的 policy 和 request 控制项都指向 task 根目录，并 pin 住 SHA；
     - request 从 task payload 读取；
     - 删除了 `cap == 4096`，五处一致性链条保留；
     - native producer request 改为指向 producer task 根目录（`pr`），并要求四个根目录互不相同。
   - remote v4：task 文件集合加入了 request，命令改为调用 stage v6。
   - runner v4：只改了导入。
   - stage v6：只改了 plan gate v4 的 REVIEWED 和导入。
   - calibration v4、boundary v5、run v5 保持原字节。
3. **复跑。**
   - Windows，`test_shared_gpu_v3_2_reuse_v1.py`，exit 0：
     - 真实 v6 preflight 结果为 PASS；
     - upload、task A、task B 各只触达一次 SSH Popen；
     - 静态包共 31 项；
     - task A 的拒绝证据保留，再次 open 会被拒（`one-shot action is not unused and locked`）；
     - task B 有独立批准，复用同一个 upload PASS；
     - 缺少 PASS、SHA 不符时都会被拒；
     - native producer task 的 request 绑定结果为 PASS；
     - 真实 policy 不变。
   - WSL，`test_shared_gpu_v3_2_spawn_v1.py`，exit 0，覆盖 10 类场景：
     - 4096 MiB 恰好处于边界时，合成运行完成；
     - startup 不足、未知、查询失败、多卡，以及 post_load 不足，都返回 exit 3；
     - OOM 返回 exit 2；
     - worker 的 startup cap 不一致时拒绝；
     - 查询超时；
     - 12 个 cap 负例全部拒绝。
4. **草案。**
   - G1 plan（`831ff947…`）：codec-1 的 limits 为 28,800 s / 16 MiB / cap 2048，margin 2048，U=19,200，四个 SHA 与预注册均正确，K 已 FROZEN。
   - request：cap 为 2048，`output_dir` 是 task_v4 根目录，数据 SHA 正确，`a4_plan` 指向 `831ff947…`。
   - task plan 的 payload 共 3 个文件；upload plan 共 31 项。
   - 旧条目名只出现在 `FIELD_DIFF_FROM_V2_V1.json` 这份历史对照里；其余草案只使用 `bundle_v6` 和 `task_v4`。

## 批准时允许的最终改动

只能是三类：
- (b) upload plan、task plan 和 spec 的 status 改为 READY；
- (c) spec 的 `per_task_user_execution_authorized` 设为 true，加上任务专用的投影授权；
- (d) 由 (b)(c) 机械推导出的 pin、路径和 SHA，包括 task plan 中对最终 spec、request、投影的 pin。

Codex 要把每个变化字段归入其中一类。归不进去的，停止执行。

## Non-blocking

- 显存上限 2048 MiB 是工程设定，合成测试里的显存数值不能证明真实运行能跑完。本次运行的实测峰值会成为第二阶段确定上限的依据。
- 真实 policy 里的 lab_resources 仍写着 cap 4096（V2 登记时的数值）。这一处只是文档性记录，不影响门禁；下次登记时顺带更新即可。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。只读了本地文件并复跑测试，没有连接服务器。
