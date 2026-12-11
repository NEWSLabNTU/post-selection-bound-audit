# 实际执行方法记录（动作后）

唯一require_escalated调用为固定Python3.9.13 -I -B k_read1_runner_v1.py，完整runner argv与SSH argv见KR1/k_read1_sup/ATTEMPT1/METHOD.json。plan为BUNDLES_V3/sanity_upload_plan.json，固定SHA 816e5126f2dfabe417fd022d778c63ab17ce05839cf5ef1b1d64500e0f9f84aa。

exec_command调用明确设置sandbox_permissions=require_escalated，justification限定截止前一次upload/10文件/不读DB；未设置prefix_rule。该调用成功启动，工具返回session_id=80841；随后仅轮询同一session，最终exit_code=0，没有发起第二次runner或SSH。METHOD.json中的ssh_launches_max=1，shell=false。gate init/open/close/record-result都采用默认权限。

runner记录的本地动作UTC为15:06:58.929587–15:07:30.504089，早于本地23:21启动截止。远端原始UTC为15:02:58.194103–15:03:28.311179。先close成功，再读取服务器回执与本地证据，独立validate_result和真实record-result均通过。外层实际审批以本次exec_command工具记录为准；本记录不把runner本身当作能检测外层提权的系统。

未重试、未清理、未自动重连；未执行read；本地离线验收没有服务器连接。hold按用户预先决定在PASS且证据核对后释放。
