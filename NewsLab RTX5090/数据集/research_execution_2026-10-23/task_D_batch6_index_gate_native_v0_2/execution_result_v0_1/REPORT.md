# 本轮实际执行结果：预算读取阶段停止

状态：STOPPED_BEFORE_INDEX_RESERVATION。不是 C/E 原生接合通过。

## 已执行

新的直接用户消息核验后，同一被拒部署命令重提一次获准。原拒绝文件保留；没有改变原包、命令、目录或预算。单次部署42文件（41登记文件及FILES.json）完成逐文件SHA校验，启动控制器 PID1353121 / start_ticks640247945 / SID1353121 / TTY0。

控制器 start_ns=1792925182443167787，finished_ns=1792925184876874610，记录运行时长2.433706823秒。后续新只读SSH中该PID已不存在。部署SSH exit0、读回SSH exit0；控制器OS退出码没有单独持久化，不能把源码预期返回1当作观测退出码。

## 实际失败点

原文：sqlite3.OperationalError: no such table: reservations

调用链：
- remote_run.py:108 main → global_gates('before_index', ...)
- :47 遍历项目 isolation 下已有 *.sqlite3，调用 dbrows(path)
- :32 按 reservations/artifacts/events/budgets/metadata 五表查询，首表不存在时报错。

这是D本轮预算采集代码把发现的所有SQLite都假定为相同账本schema的前提未成立，不是索引writer或E/H5执行错误。错误记录未保存当时循环中的具体path，所以现有本机证据不能指出缺表文件名；没有追加服务器调查、跳过缺表文件、改预算逻辑或重跑。

失败发生于Linux链接负例、来源快照复制、测试调度器启动以及任何预占之前。没有新测试SQLite、token、index、H5、转换、场景新计费或失败残留预占。没有服务需要停止；没有发SIGTERM或清理文件。

## 生产只读前后证据

两次规范业务SHA完全相同：
53ea93eac51f2bce94bf5f18703c3793e30809489f00034707a09cbc29ecb771

两次计数完全相同：355 reservations、357 artifacts、46718 events、3 budgets、2 metadata。

生产服务仍为PID893054 / start_ticks629264735。未结集合两次相同：
- 973eb53b534e4845af2ae608751484f2：HELD，reserved1,073,741,824B，actual0。
- 0c32815340eb493787ceeb2b2bb9c852：HELD，reserved38,092,800B，actual36,777,984B。

观测free：执行前8,304,910,299,136B；执行后8,304,910,254,080B。这不是四预算闸PASS：外部隔离未写承诺采集未完成，故未产生完整预算判定。其他用户磁盘活动不能从这两个free值分离归因。

FINAL写出前的本轮隔离树allocated观测为13,668,352B，主要为部署包和取证文件；该数不包含随后写出的FINAL自身，不能冒称退出后精确最终总占用。文件全部保留，没有删除。无GPU计算；仅按要求读取nvidia-smi。

## 尚未执行

Linux symlink/hardlink拒绝测试、C真实index-only、新VALIDATED_INDEX、E原生H5/checker、859目标/21ego/24sdc实测、索引/H5实际提交均NOT_RUN。这些数字仍只是冻结期望。部署完成不等于数据链已验收。

本轮在失败后停止。未改C/E/SDK、未修改运行包、未降低空间/阶段阈值、未关闭任何HELD、未续跑。后续需要父会话决定如何处置这个具体采集接口问题；D未自行修复或提出放行判断。

## 原始证据

- ../DEPLOY_ATTEMPT.json、../DEPLOY_RESULT.json、../deploy.stdout、../deploy.stderr
- ../readback_01/STATE.json、RUN_META.json、FILE_MANIFEST.json
- ../readback_01/files/reports/FINAL.json（完整traceback）
- 同目录 production_before.json、production_after.json、nvidia.json
- ../readback_01/files/DEPLOYMENT.json、LAUNCH.json、controller.stdout、controller.stderr

原顶层REPORT/HANDOFF是“审查拒绝时”历史状态，保持不覆盖。当前状态以本 execution_result_v0_1/HANDOFF.json 为准。
