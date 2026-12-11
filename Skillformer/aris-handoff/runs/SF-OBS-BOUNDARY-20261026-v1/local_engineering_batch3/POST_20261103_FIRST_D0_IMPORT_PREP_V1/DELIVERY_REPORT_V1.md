# 第3项本地请求准备

复用原metadata gate v3/runner v4及其固定V5请求、receipt tool/spec/acceptance决定，所有原字节不改。新增本次封面、原init未执行副本和true/false两个未授权模板；只读核对旧条目不存在，没有init/open或网络操作。WK V2 SHA已核对，true模板五字段逐字复制，false模板五字段全null。当前WK即时状态待用户确认，未擅自选择，不能执行。

test_first_d0_request_controls_v1.py实跑真实旧gate.read_approval：两分支未授权模板拒绝、填入明确合成授权后的元数据正例通过、任务名不符/false夹字段拒绝；没有调用gate写policy或runner。该测试只审请求控制，不冒充新的SSH或服务器执行证据。证据路径见同目录manifest所绑定test-evidence/FD0P_*。

没有改旧工具、不读真实数组/DB/地图/排除或WK状态、不用GPU，不改真实policy、init/open条目或连接服务器。状态REQUEST_DRAFT_CURRENT_WK_CONFIRMATION_PENDING / CLAUDE_REVIEW_PENDING；第4项历史D0 receipt缺口继续保留。
