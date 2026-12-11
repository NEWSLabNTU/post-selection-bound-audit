# 读取一 read唯一动作：实际方法记录（动作前）

用户单独批准k_read1_sur，启动截止北京时间2026-11-02 23:29；全量未批准。本地初始核对时间23:12，policy SHA cce3a984afa4ef8c99d8f6f8917c1c6108c817952389ac8e6b997f608f59c1db。
固定request cf89b05c…c031、read plan 87db335e…d8db、gate c3c98b18…5a28、runner94e86130…3776与用户指定值匹配；前置upload已PASS，同root同spec。只为固定Python3.9.13 -I -B k_read1_runner_v1.py --policy execution_policy.json --plan BUNDLES_V3/sanity_read_plan.json --plan-sha256 87db335e7cbc6b4ea8b7aa88ff9476c0c86b5b0fc2456eeda151ae0f7243d8db 申请require_escalated，不设置prefix_rule；gate命令默认权限。
真实policy全锁init/open后runner一次；返回或提权拒绝先close，再读证据，最后record-result。13分片只读，无GPU/B；仅自己的已上传root写report.json和reader.stderr。无重试、清理、重连。exit0或exit3且证据核对无误均按本次用户决定释放hold，exit3明细交用户后停止；失败/未知保留hold。
当前未宣称runner已启动或提权获准。动作后补全实测本地/服务器时刻、退出码、reader总时长及平均片/帧耗时；既有reader没有逐片独立计时，不将均摊耗时冒充逐片实测。
