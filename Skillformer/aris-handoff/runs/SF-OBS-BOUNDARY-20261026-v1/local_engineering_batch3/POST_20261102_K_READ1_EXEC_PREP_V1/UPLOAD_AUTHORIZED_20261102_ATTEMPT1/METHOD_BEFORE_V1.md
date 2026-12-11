# 本次 upload 执行方式记录（动作前）

用户仅批准 k_read1_sup upload 一次，启动截止为北京时间2026-11-02 23:21；read 未批准。
本地核对时间约23:05。policy初始SHA d80e087eb43a505f4c73f81633299f492151fb8876994dfc1ab28ca45df34265。
只为固定Python3.9.13 -I -B k_read1_runner_v1.py --policy execution_policy.json --plan BUNDLES_V3/sanity_upload_plan.json --plan-sha256 816e5126f2dfabe417fd022d778c63ab17ce05839cf5ef1b1d64500e0f9f84aa 申请require_escalated；不为gate/init/open/close/record-result申请提权，不设置宽泛prefix_rule。
先全锁init，再open；runner一次，返回或提权拒绝后先close，再读证据并record-result。记录实际tool调用、退出码、UTC与北京时间，以及服务器返回的起止；不可得则明示不可得。
服务器仅允许新建自己的 k_read1_20261102_sanity_v1 并上传10文件、逐个SHA回读，无DB读取、GPU、重试、清理或自动重连。
hold由用户担保，PASS且证据核对无误时按用户预先决定自动释放；否则保留。当前本记录不宣称runner已运行或提权已获准。
