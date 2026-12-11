# 历史首个D0回执请求V2：选定WK运行分支，仍未授权

对象：D0 `2021.05.14.00.01.18_veh-30`。用户本轮明确回复：

> WK 仍在运行，使用 WK V2

本版取代V1中“WK即时状态待确认、未选分支”的描述；其余读取/写入边界、工具、固定原请求、资源、占用及逐动作审批要求全部沿用V1。V1及其未决状态文件保留为历史。

本次选择：`CURRENT_BRANCH_SELECTED_V2.json`，running=true，模板为 `WK_RUNNING_TRUE_APPROVAL_NOT_AUTHORIZED_V1.json`。WK V2决定SHA `b66107563a3516a8dab4e485502af6255d605d49f9782394a78182db07745a58`，job=WK，用户共存原文逐字取决定JSON；回复SHA `37d21c65add7bbe1d8ab9f1441a5d0042c0c69b14ff52474bb79039343f1378d`。五项字段已由固定SHA evidence v1实际核验。false模板仅保留为历史备选，不是本次所选分支。

门禁绑定的原V5请求SHA仍为 `1df92be5dd7a0546b4221e1acdf6fea3756eb397de3aef0dab6e1be8e6a9c2f8`，gate v3 SHA `487d99f68c9b0f348d88319f71ca7fef5044c4fc9cfeec66179d01d4b09384c5`，runner v4 SHA `48525288dc93d1197ee82c91fb4d88087f280e4bf1c240d3f7b988f4b6409714`。本封面没有替换原请求字节或修改工具。唯一未来runner命令仍为Python3.9.13 `-I -B aris-handoff/tools/first_d0_metadata_receipt_runner_v4.py metadata-receipt`，届时只对它单独申请require_escalated。

状态仍为不可执行草案：NOT_REVIEWED、review SHA及执行批准原文空，hold/VPN/awake未确认，互斥解除与具体执行窗口等未满足。状态确认本身不授权服务器动作、真实policy写入或init/open。v0b04收尾前禁令不变；以后实际执行仍按原规则核对当时事实，不因这一条本地状态确认取得额外权限。

原只读JSON/文本及数组lstat、不读数组内容/DB/地图/模型/GPU、四阈值等待、工具600秒/远端2520秒/本地2580秒、独立全锁init/open/单次runner/先close再验收登记、无重试/清理/重连全部保留。未取得并验收、导入真实回执以前，第4项catalog中的历史首D0继续留空。
