# CL1183 留出集多对象准备与合成演练交付

Tier 1 - 若把合成演练误当正式结果，会误导放行决定。本次只复核已有记录，可重做 [N01]。
Action: none

供协调方及科研（9）记录。五个有效情形符合预期。严格版原始结果保留两次失败，按本次明确的双侧数字规则，两处均归为数值巧合。这个结论只覆盖准备和演练，不判读真实效果，不授权正式访问 [C01][C02][N01]。

## 五种情形

下表来自终态、事件和两版逐项检查。时间为程序报告秒数，字节为运行目录实测。每个有效情形的读取器各打开合成标签一次，共五次。旧 a 至 e 均在打开前拒绝，合计零次。十份采证均完整。这里按运行报告的 label_openings 计数，不含制作合成参考的程序内部文件操作。真实配置仅预检，真实标签文件只查元数据，本次接手复核没有打开任何标签 [C01][C02][C03][C04][N01]。

|情形|退出码|合成打开|秒|字节|验收依据 [C01][C02]|
|---|---:|---:|---:|---:|---|
|a2|0|1|2554.4|76389886|完整成功，主表先封存，可选文件 75397390 字节，用时 4.5 秒|
|b2|4|1|2067.8|25543|Q-5 反例仅第二系统 N6−C-med 点值不同，未产生主结果 [C01]|
|c2|4|1|2205|882644|主封存后在描述性前向注入停止，主表与 a2 相同|
|d2|4|1|3702.3|882954|更换供体随机序列，三系统均不一致，描述性打分停止，主表与 a2 相同|
|e3|0|1|1791.5|993812|一次子进程退出，可选步骤注入失败，主表和描述性表仍与 a2 相同|

## 逐项依据

- Q-1 通过。每系统抽取 500 窗逐位相同，错槽、错候选、错窗各 10 窗均检出 [C05][C06]。
- Q-2 通过。每系统 4817 窗，单动作出手、动作和输出差异均为零，四种符号反例均检出 [C05][C06]。
- Q-3 通过。重算与封存包一致，换系统的 N6 和 C-med 均检出差异 [C05][C06]。
- Q-4 通过。合成参考三系统各 4817 窗，四个方法误差逐位一致，错一帧仅目标窗不同，未跳过 [C07]。
- Q-5 通过。a2、c2、d2、e3 各 24 字段一致，b2 如上预期拦截。仅验证合成参考 [C01]。
- Q-6 现有检查通过。文件白名单、数组维度、子进程配置均符合。a2 探针对合成标签不可见且拒绝访问。可选文件含逐动作一维数组。检查器未独立逐字节审计所有管道内容 [C01][C08][N01]。
- Q-7 通过。四个生成主表的情形均核对封存和顺序，三组与成功基准对照一致 [C01]。
- Q-8 通过。六个对比各四行，两条带及两个参照位置齐全，无判决词，植入词检出 [C01]。
- Q-9 通过。a2 和 e3 三系统供体比值均重现，d2 三系统均检出错误 [C01]。
- Q-10 按下节处置通过。运行文件权限 600，逐窗文件留在 241。缓存清单正对照检出 4817 个窗口键。H5 组名沿用原检查器每隔 50 行取样的词表，未扩大为全量证明 [C01][C08]。

## Q-10 例外记录

a2 首次未通过后，原执行会话才用 edit04 生成第二版，缩小了纯数字日期的匹配范围，没有删除输出内容。原定位显示匹配在小数尾数内。按协调方本轮处置，两版都运行，严格版每个命中必须左右紧邻数字，单侧数字也不接受。下列偏移按文件起点从零计，不输出命中值或相邻值 [C09][C10][C11][C12][C01][N01]。

|241 相对路径|字节偏移|左|右|严格版|修改版 [C01]|
|---|---:|---|---|---|---|
|reh/a2/root/RESULTS_DESCRIPTIVE.json|101582|数字|数字|失败|通过|
|reh/e3/root/RESULTS_DESCRIPTIVE.json|101582|数字|数字|失败|通过|

其余三组两版均通过。两处仅为长数字串内的八位子串，按授权规则归为巧合。修改版保留各类植入检查，正常非数字边界下，连字符、点分隔、纯数字三种写法各检出 86/86。A 段、配置、参考日志和十个启动采证目录两版均零命中。另对本机 records 保存的 27 份本任务 SSH 回显副本在原主机内存计数，两版均零命中，范围见逐文件摘要，不涵盖共享 SSH 日志库中其他会话或未保存的请求。首次内存文件接口不可用，未进入计数，保留报错后改用字节流 [C01][C13][C14][N01]。

## 无标签描述与工程记录

A 段耗时 3463 秒，子进程失败零次。按系统 20261006、20261007、20261008 顺序，每格为与 S 输出不同的窗数和至少两次替换时真实轨迹与可加近似轨迹的平均距离（毫米）。没有使用真实未来 [C06][C15]。

|k|第一系统|第二系统|第三系统 [C15]|
|---|---|---|---|
|2|3297 / 19.2|2299 / 27.4|3264 / 19.8|
|3|3414 / 26.7|2380 / 36.4|3366 / 27.9|
|5|3521 / 33.8|2455 / 46.6|3463 / 35.6|

A 段目录 106469937 字节，合成目录 21704907 字节。a2 采样中同账号单进程显存最大值 7010 MiB，可能混有同账号其他任务，不作为本任务独占峰值。访问日志工具 12 项情形通过，真实日志摘要未变 [C09][C16][N01]。

初稿交付检查因 b2 行缺独立证据标记被拒，补引同一逐项记录。初稿和拒绝回执保留，验收内容未改 [N01]。

## 修改与交接

- 原会话生成新读取器，区分首次与第二次目的及封存绑定。完整差异另附。起始行增加摘要核对，供体反例接入替代序列，日志工具支持未起跑收尾 [C17][C18][N01]。
- 旧队列摘要夹带回车，去除后重排。合成放行单及起始行迁入合成根内，重生成启动脚本。e2 按前向数配置有误，未采用，e3 恢复按请求数 2000 注入。原失败记录保留 [C02][C18][C19][N01]。
- 接手新增双版调用与逐命中定位脚本，以及 SSH 回显内存计数输入生成脚本。仅将检查器报告输出接到本机，未改两版检查器、读取器、判据、阈值或登记计数，未启动新演练、训练或正式读数 [C01][C18][N01]。
- 文件清单列出本机路径和 SHA256，包括验收计划、运行前摘要、初查输出、读取器差异、程序、启动脚本和原始复核记录。241 根目录为 /home/thsxw/cl131/cl1005_multiobj/heldout，服务器摘要见清单开头。此处停止 [C02][C18][N01]。

SUPERSEDED-OK check_run.py 依处置必须同时保留修改前的严格版 [N01]
SUPERSEDED-OK SSH_COPY_CHECK.txt 此为首次接口不可用的记录，第二次计数另列 [N01]

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\Q10_DUAL.txt | 627c3de7456b3d80b34d3bd10013ed6739e50789739cfba23559cf6c11db288e
C02 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\REH_STATUS.txt | 8dfc25c9f79e7be4a3fd87fca7aee5b027586c5b1ff72eb0e2dd157bcae3241c
C03 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\P2B.txt | ea5901493af8c87cc0a5e40462be667b2215dc918b2d31a64530d5d5d4c67f54
C04 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\P5_REL.txt | 759d9f00809f3ec2e7bb51f896a78ab5ec87855d29f077755d78984d18dde839
C05 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ACCEPTANCE_PLAN_CL1183.md | af8fffbdde31423cc450ab5d867cd44c5a186ef24c74b5df23ec2ef668a98a70
C06 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\SUMMARY_a1.json | c4ea34986b093bfb429e77e344a8e49390309f8c688ddf75ee40c9a74234e796
C07 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\P2_WAIT.txt | 505395042a74bc8242e9af913d723800e43eb42de8d5c6b806b1ca4f6ecbe609
C08 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\reh\check_run.py | c681579f4bbe5bb72c9d252c469063c3386dd1dd2d9fde2ed8b4f31e85f83b9f
C09 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\C1.txt | a5c72620c3db4a2bf80fe400d795b9eee26e6961f37cacd2acdd2d07292745f8
C10 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\C2.txt | 4dedc5efbb8ac6e7950008e329141940bdd7086c8fcf5cbe759b0d21c039cd29
C11 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\C3.txt | 8c938cfb6026c240ceb773f063f57688d56ba01cc6d5ae13ab403fc65e8200e7
C12 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\check\edit04.py | 966a91a001778b24d85a6a48baf6ee72ec7b2666e966c090fda9187dd7e60a89
C13 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\SSH_COPY_CHECK2.txt | c79cbd9c62dfad6218a4c2da460ade3ceed838c0f6d6f7c49a54b12cf8e2f65f
C14 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\SSH_COPY_CHECK.txt | e0bfca5f75163891c4f59eb76bddd9364548ef50b569112ee3b9ebbfde50c8c5
C15 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\SUMMARY_READ.txt | 8c73527875c62f10dc43fe8066bdbf74d225b77e38bddfff1be29bbe539503a6
C16 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\LOG_CASES.txt | 3f8751d63d8fb56dafd67f38054118a779e9161cf28932c183bdc7da81e41c33
C17 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\READER_DIFF_old_new.diff | 2a69c2cf5a988b55bfa5425f285ffa8f084b22b4fb78021c8ef82f31958363f7
C18 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\SHA256_CL1183_PREP.txt | 8dfec75e0a57555487621aab146589c09bdd799f6b49c5d4a28d4076e2984f2e
C19 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\P5A.txt | 963ebc507b022bb894a49c490ac35b5a8bb5622b59e777a2abef622319aec36c
N01 | nocode | 任务处置、执行说明、限制与判断
```
