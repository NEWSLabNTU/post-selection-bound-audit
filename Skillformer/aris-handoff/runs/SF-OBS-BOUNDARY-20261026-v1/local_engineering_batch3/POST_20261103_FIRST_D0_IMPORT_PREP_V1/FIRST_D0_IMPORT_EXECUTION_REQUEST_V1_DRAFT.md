# 第3项：历史首个D0回执导入执行请求草案（不可执行）

对象固定D0 `2021.05.14.00.01.18_veh-30`。按已复审first-D0 metadata工具准备，不重提取，不打开数组/DB/地图/模型/GPU，不运行K/A4/训练。v0b04收尾前不得init/open任何真实条目、不得连接服务器；本轮没有执行任何policy操作。

原固定请求仍为POST_20261102_CLOCK_METADATA_NEXT44_AND_GENERIC_COEXISTENCE_V1/FIRST_D0_METADATA_RECEIPT_READONLY_REQUEST_V5_DRAFT.md，SHA `1df92be5dd7a0546b4221e1acdf6fea3756eb397de3aef0dab6e1be8e6a9c2f8`。本文件是本次共存/互斥的本地准备封面，**不修改或冒充门禁绑定的原请求字节**。原gate v3 SHA `487d99f68c9b0f348d88319f71ca7fef5044c4fc9cfeec66179d01d4b09384c5`，runner v4 SHA `48525288dc93d1197ee82c91fb4d88087f280e4bf1c240d3f7b988f4b6409714`；未来唯一条目仍first_d0_metadata_receipt_v3_generic_20261102，准备时只读核对该条目尚不存在。

INIT_SOURCE_UNEXECUTED_COPY_V1.json只是原全锁init草案逐字节副本，不是已初始化记录。两份approval模板字段集严格取原gate：review_status=NOT_REVIEWED、review SHA和用户批准原文空、hold/VPN/awake=false、窗口未填，均不能open。

- WK仍运行：使用WK_RUNNING_TRUE_APPROVAL_NOT_AUTHORIZED_V1.json；绑定WK V2决定 `b66107563a3516a8dab4e485502af6255d605d49f9782394a78182db07745a58`，job=WK，原文逐字取该JSON，回复SHA `37d21c65add7bbe1d8ab9f1441a5d0042c0c69b14ff52474bb79039343f1378d`。不读WK状态或其他部署文件。
- WK已结束：使用WK_ENDED_FALSE_APPROVAL_NOT_AUTHORIZED_V1.json；running=false、五项全null，不能夹带旧WK字段。
- 当前已向用户询问WK即时状态，尚待回复；CURRENT_BRANCH_UNRESOLVED_V1.json保持selected_approval=null，不能按时长或旧快照擅自选择。实际open前还须按当时事实确认，不因本地草案锁定未来状态。

未来需用户明确互斥解除、占用窗口未释放、另一主线下一preflight/launch至少20分钟、VPN/awake、具体起止/时钟与唯一runner动作批准。唯一待批准命令为Python3.9.13 `-I -B aris-handoff/tools/first_d0_metadata_receipt_runner_v4.py metadata-receipt`，只对此命令申请require_escalated，不授权其他命令或重试。原四阈值30秒采样/最多1800秒等待、工具600秒、远端2520/本地2580秒、只在原自己的唯一remote_work写入、只读固定JSON/文本证据和数组lstat、一次SSH/不重连/不清理全部不变。

实际批准后全锁init→open→runner一次→先close→查证据→原验收/登记。回执必须真实ENGINEERING_ACCEPTED、父日志/角色/manifest SHA及资源身份等全部通过，再按现有ledger import原子规则导入；不能因为此请求存在就把第4项catalog缺口填满。失败/未知/超时停止并保留hold，不重提取、不读数组、不借用其他批次权限。
