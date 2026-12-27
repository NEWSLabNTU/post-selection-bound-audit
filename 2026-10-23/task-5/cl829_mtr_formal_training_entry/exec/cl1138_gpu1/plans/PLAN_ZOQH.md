# CL1123、CL1124、CL1132、CL1133 甲节验收计划（Z-1 至 Z-5，O-1 至 O-5，Q-1 至 Q-5，H-1 至 H-3）

执行方写；首次在服务器上运行之前记摘要。写于 @NOW@（PC 时钟），会话「MTR WOMD（241）」。
性质取自 CL1123 r3（adcd14c2…）、CL1124（e62b1c88…）、CL1132 r3（f4e4b1ed…）、CL1133（90dba0e1…）各自的性质表。06 在 241 GPU1（CL1138），07、08 在 133 与 139，程序相同。

| 行 | 检查脚本与摘要 | 判据与出处 | 必须通过的例子 | 必须失败的例子 |
|---|---|---|---|---|
| Z-1 | `zero_share.py` @sha:cl1123_zero/zero_share.py@<br>`verify_zero_seg.py` @sha:cl1123_zero/verify_zero_seg.py@ | V 臂整本：由 V 的输出重建的正式分片，其摘要等于正式账本那一行的摘要。跑的时候逐窗查，存下的文件再查一遍。出处：CL1123 Z-1；附件 W 的 V 门 | 零幅、同分批 | 一位改变；缺一个键 |
| Z-2 | `verify_zero_seg.py`、`sum_zero.py` @sha:cl1123_zero/sum_zero.py@ | 键集合等于正式账本的键集合，没有重复；八段合起来 3,150,786 个动作 | 整段 | 多一个键；一个键出现两次 |
| Z-3 | `zero_share.py`、`verify_zero_seg.py` | R 臂每一行对正式 S0：六条返回轨迹的 x、y 最大差 ≤ 1e-3 m（正好等于也过），Top-1 相同；报最大概率差；大于 1e-4 m 的行计数并写原因。出处：WOMD 补充 04 的 R 门，前 30 帧 | 差 2e-5 m；差 0.5 mm | Top-1 变了；差 2e-3 m |
| Z-4 | `verify_zero_seg.py` | R、V 的程序、检查点、配置、分批与正幅各臂相同；START 记录里的代码摘要等于绑定值 | 批 128 加尾批 | 换一种分批；换一个程序摘要 |
| Z-5 | `k_tags.py` @sha:cl1123_zero/k_tags.py@<br>`run_k.py` @sha:cl1123_zero/run_k.py@ | 每个键写入自己的标签，经正式分批、存储、读回之后仍对应自己的键；后面的批次和尾批都在比较里 | 整颗三个臂 | 两行对调；尾批丢掉 |
| O-1、O-2 | `order_ledger.py` @sha:cl1124_order/order_ledger.py@<br>`verify_order.py` @sha:cl1124_order/verify_order.py@ | 送进模型的历史、掩码、两个位置字段，等于把第 o 个对象移到最后一个已占槽位、其余依次前移的结果；对象集合不变。送进去之前查一次，存下后按摘要再查一次。出处：CL197 第 3 节 A、cl205 登记第 4 节第 6 项 | 正确的重排 | 改一个历史值；o 不在最后；少一个对象；掩码与历史错一帧 |
| O-3 | `verify_order.py` | 检查点、代码、配置、分批与该颗正式账本的头相同 | 同一份头 | 换一种分批；换一个程序摘要；换检查点 |
| O-4 | `verify_order.py` | 键（窗、槽、原对象）等于由输入名单独立列出的键；每颗 148,468 个动作 | 全部键 | 缺一个；一个键两次 |
| O-5 | `verify_order.py` | 字段名、类型、形状等于正式分片的头 | 正式分片的字段 | 少一个字段 |
| Q-1、Q-2、Q-4 | `verify_ordercert.py` @sha:cl1132_ordercert/verify_ordercert.py@ | 键集合等于该颗正式顺序账本；每次模型调用只有一个动作；字段同主证书分片 | 整本 | 缺一个键；多一个键；两个动作进一批；少一个字段 |
| Q-3 | `verify_ordercert.py` | 检查点、代码、配置、输入名单与该颗主证书的头相同 | 同一份头 | 换检查点；换输入名单 |
| Q-5 | `order_ledger.py`、`verify_ordercert.py` | 正式顺序账本读回并核过之后才起孪生；各有回执 | 先后正确 | 正式账本未核就起；孪生没有回执 |
| H-1 | `zero32.py` @sha:cl1132_ordercert/zero32.py@<br>`host_check.py` @sha:cl1132_ordercert/host_check.py@ | 该机、该卡、该颗 32 窗零幅核对逐位相同，两个负对照被发现。起顺序账本前在本机新做一次 | 32 窗全同 | 一位不同；有一个负对照没被发现 |
| H-2 | `cert_check.py` @sha:cl1132_ordercert/cert_check.py@<br>`make_ref_cert.py` @sha:cl1132_ordercert/make_ref_cert.py@ | 该机逐个动作重算该颗主证书的 32 窗，全部存储字段逐位相同 | 同上 | 同上 |
| H-3 | `host_check.py` | 核对与开算用同一台机器、同一张卡、同一环境、同一检查点与配置；开算的进程自己核 | 什么都没变 | 核对之后环境变了 |

- R 只跑一次，供 N1 与 N1b 共用。依据：两台机器上 T_FULL 的 5,858 窗、39,416,958 行，两臂零幅的输入 0 行不同。
- 起跑顺序：133、139 的新队列等现行 80 行队列写下 `SQ_NONE_LEFT` 和它后面的 `SQ_DONE`；K 不用卡。
- 停：V 有一位不同、R 的 Top-1 变了或超过 1e-3 m、K 的对应变了、H-1 或 H-2 不过。H-1、H-2 不过时只停这一台。
- 队列与领取：`zero_queue.py` @sha:cl1123_zero/zero_queue.py@，`claim_row.py` @sha:cl1123_zero/claim_row.py@。
