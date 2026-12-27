# DenseTNT-CL1330-T1-a01 六量核验候选

仅 PC 合成。没有实件入口、外发、运行许可或登记。沿原保管人和已有受限通道。两端的同号、权限、实退及主补验收均由原岗先核。不得由受验材料替代已认证的行政凭据。

## 接口

两端按相同顺序注入 Pins(receipt, complete, go, reader, config)，均为已认证的完整小写 SHA-256。分别取 #10458 同号 exit241.json 原字节摘要（不是带 T1_ADMIN 行头的 stdout 摘要）、#10457 complete_sha、原 J、J 的 reader、原 bind241 的 configuration。已核 PC 行政记录提供这些绑定。现场不另读这些文件。

1. 若另获批准，原 PC 保管人以原同号收件的内存原字节调用 pc_digest(receipt_raw, pins)，只交单一摘要。先核收件摘要和规范原字节、同号成功退出、returned、detach 及主表结构。补表验收沿用外部既有凭据，不另取补表值。
2. 241 原保管人只在原五汇总同次获准的内存中调用 match241(expected, pins, summary_raw, joint_raw, seed_raw, closed)。前三种汇总分别对应 restricted/restricted_summary.json、restricted/joint.json 和按 20261006、20261007、20261008 排列的 restricted/<seed>/seed.json 原字节。三条 Closed(attempt, grant, config, stage, body, done) 由原岗分别投影 reader-journal/closed-<seed> 的同号身份、正文摘要和对应已核标记，done 必须是真布尔。不得枚举、打开标记目录内容或读取其他日志。三份 seed.json 各自原字节摘要须等于该条 body 和 joint.receipts 对应值。仅核这三条记录的一致性，不能据此宣称重新验证了它们到 complete 的整条链。
3. 只接受 True。失败只交 Hold 的静态字段名，不转发异常上下文、逐值或分项摘要。现场两份六量互异时可指明字段。两者一致但总体摘要不匹配时只能报 six_sha256。不得补读、重算或重发。

## 规范

SHA-256 输入为 ASCII 紧凑 JSON 数组，分隔符为逗号和冒号，无空格、BOM 或尾换行。顶层依次为 DT-T1-six-v1、运行号、上述五摘要数组、DenseTNT、F0-29、mm、字段名数组和四个分组组成的数组。分组各为 [类别,整数成员数组,六个编码值组成的数组]。前三组类别 seed，按 06、07、08 各单颗，第四组 joint 按同一顺序三颗。必须三颗通过且联合存在。字段顺序 C_eval、N6、S、W1、W2、W4，对应主表 B、N6_S0、S_S0、W1、W2、W4。取原 point 和主表 r[8]，逐项编码为有限 IEEE 754 binary64 大端八字节的小写十六进制字符串，保留负零。无取整、容差或差值反推。联合只取原联合量。

## 本机代码来源

相对同级上层 join30。tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main_candidate_CL1318.py 第234–252、265–291、303–315、358–378行给出视图、范围、三颗原字节和双汇总。该目录 paper1309.py 第8–10、37–54、65–80行及 tree/t1_receiver24.py 第29–45行给出六量和主表行。outer30_r2/summary30.py 第7–8、21–46、92–101行给出受限出口。tree/registrar24.py 第84–105、161–172行给出 closed 身份和摘要。上层 admin30_s5/closed_pc.py 第84–96行给出原收件与行政绑定。不得调用原 accepted、project、exit 或任何生产入口来核此候选。

纯合成命令为 python -IB synthetic.py。合成独立写死浮点比特参照，未核真实数据、ACL、受托环境或传送。
