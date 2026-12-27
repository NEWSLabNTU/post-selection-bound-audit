# 验收计划：Wayformer nuPlan 142 走查（W1–W5）

写成时间：2026-12-22 21:50:16（UTC+08:00）。第 1 版（173eafe7…）在走查第一步之前落盘。本版只改 W1 两个反例的位置：第 1 版改的是第 4 个文件，那是收尾帧，数据已全部到齐，反例虽被拒收，但没有测到数据块。期望值没有改。

第 3 版：phase142.py 的显卡读数解析有误（驱动输出里那一段叫 MIG Device，不是 MIG Devices），在第一次走查的 06 前向载入模型之前停下；已修好并单独验证，改在新根目录 walk_02 从头走。检查项与期望值没有改。

| 项 | 检查脚本与步骤 | 期望值与来源 | 必须通过的例子 | 必须失败的例子 |
|---|---|---|---|---|
| W1 收到的文件与发出的逐个相等 | accept.py walk → side.py members（两端各自重算每个文件的摘要与长度）；accept.py neg_channel | 两端文件表摘要、文件数、字节数相等（派发 W1） | 去程 1 份、回程 3 份；neg_channel intact | flip：第 3 个密文文件（第 2 个数据块）改 1 位；missing：同一个文件不落盘；文件表少一行 |
| W2 与已封开发正式账逐位相等 | side.py dev：三颗各 100 个窗口，轨迹、概率、最可能一条逐数组比字节 | 没有任何一位不同（派发 W2）；对照账 INDEX 摘要前八位 0010142d、e1ff1f45、23f2999d | 三颗全部窗口 | 内存副本里一个坐标的最末一位翻转 |
| W3 每个阶段只做一次，前一步不成后一步不起 | accept.py neg_w3 → neg_w3_142.py（真实运行器）、neg_w3_241.py（绑定的 check_chain） | 被拒时退出码 2，没有 access、没有 done；链条判定依次为真、假、假、假 | 完整前序 | 前序摘要改 1 个字符；放一份 stop；退出码记成 2；完成记录摘要改 1 个字符 |
| W4 窗口数、动作数齐全，两端回执一致 | side.py shapes，两端各跑一次，逐分片读出 | 走查 100 个窗口、动作数取自 walk02/expect.json（由窗口的占用槽数和候选数算出）；正式 4,817 与 4,975,485（派发 W4） | 三颗、两端 | 少一个窗口 |
| W5 没碰标签、H5 未来段、留出原始场景 | 每个阶段进程用 Python 审计钩子记下打开过的全部路径；side.py opens 按禁止规则筛 | 命中 0 条，h5py 未载入（派发 W5） | 全部 11 个阶段 | 留出构建目录、native、任意 .h5 三条探针路径必须命中 |
| D1 断线三分钟后自己接上（放行件第二节） | outage_pc.py（本机临时目录，断线期间两端每次文件操作都报错）；drill_resend.py（walk_01 真机：中断、挪开、重传） | 两端都完成，内容摘要相等；真机第二次去程退出码 0 / 0 | 改后的 drive.py，断 180 秒 | 改之前的 drive.py 跑同一个例子，到时限仍没有一端完成 |

第 4 版：按放行件第二节改了 drive.py（文件真正建出才换编号，读端认到同一上限），并加 D1 一行。电脑端 pump.py、run_all.py、cards.py 的查询改成断线可续：命令带唯一登记，重发不会执行第二遍；传到一半的一程重启后接着等。落盘时 D1 的本机测试已经启动、还没有结果；期望值在脚本开头，写在启动之前。W1 到 W5 的检查项和期望值没有改。walk_02 的 06 前向用的是换程序之前装入内存的同一份 phase142.py；07、08 前向和三份回程用新程序。

第 5 版：负责人指示，挂载断着时不起新的传输。pump.py、run_all.py 加了开传前的挂载检查（checks/mount_gate.py，真挂载判通、普通目录判断开）；挂载看守 watch_mount.py 发现断开只报告，不重挂。W1 到 W5、D1 没有改。

说明：
- W2 只比预测和动作，不比控制记录，因为已封开发账用的是较早的控制记录格式。
- W5 的钩子只看得到 Python 层面的打开；C 库自己打开的文件看不到，所以同时记录 h5py 有没有被载入。
- 走查的授权字段全部写明 WALK，不构成任何正式授权。

```text
9111e967bc5bd637d51d041545a268059bb319d7022ad2068485ae9ec936747b  exec/prog/drive.py
c0c986a5a79076fd10e8a49f5ce664aea55c9a95fc7261bcfed83ea4f4dea5b1  exec/prog/svc.py
c0535e75a3cff7f2b66f14fb9fd391798ffe13842a80e1d17a4c4280073e427b  exec/prog/phase142.py
991e9658db831dd42af35df42d84f2a0004ee6978ab713fcfd5b3126d3f181ec  exec/prog/cards.py
d7d39f19b4a5a69c6fc384ea8ae4275677e2b5bd70a24806a3facb719359e38a  exec/prog/retire.py
0177e0044459b9daa162bd06f5aae55c935644e6f974afa063aa5716c7f84552  exec/prog/pump.py
440c7fbded957bf9810551cf12ee55abffa5426f768a5b96dac531363490b806  exec/prog/run_all.py
b94de833ae248a4159df511c8d3fc16bd0be4151e7a20229f03dbf558ec8bc64  exec/checks/accept.py
bc3199af5ce85d77506e60944f10ad9aca51c6a3ff4c31f54542651f41863ac7  exec/checks/side.py
cc50e2a8b8decc9ce614ba657fec6c746441a2d0b6513a07febe074503017718  exec/checks/neg_channel.py
59497355c72de8dc7a6e700aa3f56209eb23980ddb4be7cc28d9ba782123b482  exec/checks/neg_w3_142.py
00d69d03e69df6d4991580782eeb83c965c87bbdd739c24f145f4c503b7362b8  exec/checks/neg_w3_241.py
21e1e960b35babb855ef93bf69204888e5bd0d228876e28a0bd764830add14c7  exec/checks/outage_pc.py
33dc2e2c1ac046abeb6d06b8e33a8efbbbe2c947a53b99b6de96b3bd518f1a8f  exec/checks/drill_resend.py
4d162200174488cd9162c616fd0f34a3b4deed75e9dbb907ca9575088e9eb689  exec/prog/make_formal.py
0b4fffcf69a7400bc5fe480074cbfbe96605324ecfe1a9504b4cf4c7afc240a1  exec/walk/make_config.py
0403c7c03861133a4d529189b765f9f368e9b9b39b24a0c485f5dc31a067a390  exec/walk/seal142.py
cc1a1b97c592119b64d2ce570adb91e9adf2738f7630e76e0c923a34e65c1880  exec/walk/build241.py
b9073811c2299fc11239fa93d7f5d0ab174936c89cd2ebf38e328f158af11479  exec/walk/walk02/inventory.json
8a93366a4dc09b109f8a798d729bb5a9fac8d92384dcf8c9a9c9d9f764d29499  exec/walk/walk02/release.json
```
