# read唯一动作实际执行方法

唯一require_escalated调用是固定Python3.9.13 -I -B k_read1_runner_v1.py --policy真实execution_policy.json --plan BUNDLES_V3/sanity_read_plan.json --plan-sha256 87db335e7cbc6b4ea8b7aa88ff9476c0c86b5b0fc2456eeda151ae0f7243d8db。完整本机runner argv、SSH argv与payload SHA见KR1/k_read1_sur/ATTEMPT1/METHOD.json。

exec_command明确设置sandbox_permissions=require_escalated，justification限定一次read、13固定只读分片、自己的输出根、无GPU/无重试；没有prefix_rule。工具成功启动session_id=11653，后续仅轮询同一session，最终exit0；没有第二次runner或SSH。init/open/close/record-result均默认权限。

runner动作本地UTC15:13:36.997468–15:14:12.387847，早于北京时间23:29启动截止；服务器原始UTC15:09:35.716515–15:10:10.156073。runner返回后先close成功，才读取SUMMARY和回执、做离线校验，然后record-result PASS。

本记录如实记录外层工具调用，不声称runner本身能检测是否提权。无重试、清理或自动重连；离线验收没有新增服务器连接。全量未执行；本次hold按用户预定条件释放。
