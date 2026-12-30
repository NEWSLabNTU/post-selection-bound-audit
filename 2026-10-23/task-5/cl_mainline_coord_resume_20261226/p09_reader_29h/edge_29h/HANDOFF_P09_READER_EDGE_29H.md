# P09 独立回读二次登记交接　29H 第 1 项 [C201]
Tier 1 - 二次登记误认会让变更后的回体通过。保留首版，按增量证据复核 [C201][C206][C208]。
Action: none

联调入口为 cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/reader_edge29h.py，完整摘要见 C213。由本版提供 Permit 与 Reader，原 service_link 提供 Binding。构造 Reader(service, registry, principal)，向父端提供 identity 和 lookup(auth, kind)。独立登记源提供无参 current() 与 locate() [C207][C210][C211][C213]。

## 0　接收

七件点名材料与所给摘要相合，增量派发、原任命和首版交接三份回执均核填时正文摘要及末行 PASS。第 07 版两技能及纪律 v4 沿已读全文核同版。首版末段使用对象相等与授权真值判定。手例显示整数一和布尔真可使两份登记相等，未见与派发理由矛盾的原证 [C201][C202][C203][C204][C205][C206][C207][C208][C209][C212][C218][C221]。

## 1　供统筹接入

新版替代首版的读端接点。两次都检查登记和绑定类型、严格授权、目的、世代、主体、版本及目录字段。首次读取前保存 file29.pack(asdict(binding)) 的完整字节。取回正文后，第二份须通过相同校验、原编码和对象一致性比较，并核原路径、设备和 inode，再从独立源查址核实际目录。全部合格才交回原五元组。沿用独立授权与固定私目录前提，两个观察点之间短暂撤销又恢复仍需外部租约保障 [C206][C210][C211][C213][C222][N01]。

## 2　首跑与范围

在本目录以 python -IB -X utf8 check_edge.py 执行一次，退出 0。计划、两件新程序及三件原程序的前后摘要相同。有效例用重新构造的等价登记，回体逐项符合手工编码预期。七个单错例只改第二份登记，分别为世代换布尔真、撤权、授权换整数一、登记缺失、绑定缺失、成员整数换等值浮点数、目录 inode 改变。各例均检查二次取登记后拒绝。两个数值等价对照各自证实普通对象相等仍成立 [C214][C215][C216][C217][C218]。

本轮只验本机自造主件。旧例沿首版，主机仅静核接点。未接站、实物、日志、标签或评分。两端联合验证留给统筹 [C201][C207][C208][C214][C219][N01]。

## 3　前提和扫描

records/scope.txt 按本次 Codex 指令记录归一列出至首份输出回读的前提、背景、工具和直接调用。records/audit.txt 留存原扫描结果。所列命令及新增两程序的直接调用均未命中所查破坏性或远端操作。未展开库内部和动态间接调用。其后仅制备底单、审计程序及输出、差异、文证和相邻回执。门工具按既定功能读取所列普通绑定。无服务器命令或读数 [C203][C219][C220][C221][C222]。

```claims
C201 | sha | cl_mainline_coord_resume_20261226/takeover/P09_EDGE_29H.md | 2792a271956a46c8b41b7b295f8feb9308ae01b6515edaf221c438a307f46c92
C202 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_EDGE_29H.txt | 854e13bf16a7fc10e205d2b060e54730d5ec7ffd39a2ff4fafab8f9172332cd6
C203 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C204 | sha | cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md | 11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35
C205 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_P06_APPOINTMENTS_29H.txt | 73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57
C206 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/reader29h.py | bac5278d8caa5770d563a81625cbbef98409065d47560d1e38bdd4747e41bf0b
C207 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/host29h.py | 0bf6f698d1a90ae9a98bcbaabf81fba9d3c8b8a84b5b97fbf747204305c82525
C208 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/HANDOFF_P09_READER_29H.md | 55278e336c4f3dd5afd875bcea0c6453ae357195a8d39ebbaf64519b9e8ca7b9
C209 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/CLAIMS_HANDOFF_P09_READER_29H.txt | 4be40d0c8f6d1ee20267680877de141e39b9ae9a2ab09d87951470b749fb16ff
C210 | sha | cl1331_wf_nuplan_142/primary_29a/file29.py | a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205
C211 | sha | cl1331_wf_nuplan_142/evidence_link_pc_1228/service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C212 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C213 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/reader_edge29h.py | bf631bfed39ee001b532b4ad44a4dc50545807bc01cf1dbc7990d9a95bf408b5
C214 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/check_edge.py | 877b9e616afbca855b7d3689fcf3f68edf829f57e3a68ffd2818b0732042445e
C215 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/PLAN_EDGE.txt | 6d79d36c75ee09faa866776fe77d38ad3d097d17b65ad49a1e62694903aaf2b0
C216 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/records/before.txt | 1fa573bb7e2b9345f8bf7dde794dacd19437064a431ee56c55fd4abdc5f94e4a
C217 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/records/after.txt | 1fa573bb7e2b9345f8bf7dde794dacd19437064a431ee56c55fd4abdc5f94e4a
C218 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/records/first.txt | cca792f08299a1049e52e83e30392b6031c107727da1388676c7b1e58f034f16
C219 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/records/scope.txt | 5b23537232fd795d7ac88b65d76bea4433a2127876306ff4503fb404469eca62
C220 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/audit_edge.py | 740cec833eb90fad672b89ee987377493dcc6b7db50bf7ce0db2315cbe299665
C221 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/records/audit.txt | 530d696992b3ce2c41d213926bb15bf0c67a99bf20bfe755855e809da9bf92b3
C222 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/edge.diff | cbd4eb68f8768d48614a55d16545b7e687cb6c1a8ca68672c43e71db2864ee6a
N01 | nocode | 外部租约假设和联调职责范围。
```
