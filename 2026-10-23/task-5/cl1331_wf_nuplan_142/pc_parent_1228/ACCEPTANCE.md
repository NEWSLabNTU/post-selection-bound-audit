# 142 父端接线验收计划

预列两项见 PROPERTIES.md（5f16f8ad7a192638ca57c0ae2185341c6c99239501fb45277ba25ee1544de12f）。派发第 7–9 行，原受托落盘服务不在本单；本计划仅论本机合成内存接口。目录 T5\cl1331_wf_nuplan_142\pc_parent_1228。执行 python -IB -X utf8 exercise.py 一次，输出 records\exercise.txt，首错保留原样。各行使用下列同一套文件。

* exercise.py 134fbd73f629dfa1be83f1783d3cbf2b08715fe3d53aceb64736abd60cfb2c53
* parent.py 0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd
* sample.py 988e1e4f21558b590ca29d49a65b7328121e42dc5a90a26d899e317cfcb01a41
* 由 C2772 载入所需的 19 件源码，由 C2763 至 C2765 成组载入三件，运行前按原始字节核。输入由样本程序独立生成，每例新建同构批，使用原 Capture.push 和 P7，主机及保存服务均用替身。新造十个窗口，每窗三颗系统，检验调用与故障传播，不推断实物效果。

|项|脚本|预期及来源|正例|每次只变一处的反例|
|---|---|---|---|---|
|P1|exercise.py 同上|派发第 8 行及 C2764 的 Batch.run、原 after_host22.complete 和 post.Capture.complete。主件提交先于独立按批及用途回读，身份、字节、行键和借用期全部相符才允许进入预测、分析和写回。原列表清空后保持只读借用至两支完成，最后一次释放。|normal 走一次完整顺序，主件与三组写回各自独占且分别核回。|row 只替换一个捕获行键应在主件前停。identity、payload、epoch、buffer 分别仅替换回读批号、回读内容、确认时世代、同值目标缓冲，各自只到主件一次写读。后续预测与写回均为零，发生 Stop 且原因分别对应。|
|P2|exercise.py 同上|派发第 8 行及 C2765 的 after_primary，原算术失败仅把本支标缺，主件、原输出及另一支均不变。独立回写失败或权限、撤回不得按算术缺项放过。|共用 normal，另只令最终 forced 归约抛一次 ArithmeticError，原状态应为 unavailable，主件原字节不变，逐结构对照原输出和 bilateral，分别核写回。|permission 只改预测权限，save_permission 只改原 retention 权限，各以原 PermissionError 停在该口。ack 只改 forced 回执用途，revoked 只在 bilateral 提交前撤回，均应在最后一支写入前 Stop。旧写不重送，无追加尝试，释放一次。|

拒绝事件仅限各例点名的预期异常。原校准故障不注入，旧套件不执行。所有服务只持有新造值，记录只打印事件、结构及比较，禁止研究输入、现场和实物操作。
