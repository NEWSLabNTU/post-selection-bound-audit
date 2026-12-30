# P09 主机与写端　29L 第 2 项　生产方同代预约 [C1602][C1618]
Tier 1 - 重复领取会破坏原窗的一次交接。仅以本机人工目录验证新增程序，可按原差异复核，旧件不变 [C1602][C1619][C1625]。
Action: none
台北 2026-12-29 12:14。**补充分析，非登记终点。** 两个独立进程争用同一人工锁时，首个 head 之前、取窗以后、交还以后及持锁方异常离开后，竞争方均未能再次领取。领取后两处撤回都阻止了正文回调。交付仅供原持有人接入前审查，实际生产权和现场同锁仍待外部证明 [C1602][C1618][C1621][C1625][N01]。

## 0　第零步与第 3 项分界 [C1601][C1602][C1609]

相邻派发回执存在，登记的填时后摘要等于收到的原单摘要，末行为 RESULT: PASS。前次 29K 交接与回执同样核符。沿第 07 版 research-core、research-analysis 和纪律 v4。仅核本岗点名的原任命、普通软件及相关行政资料，不下追另外两项实物 [C1601][C1602][C1603][C1604][C1605][C1611][C1614][C1620][C1636][C1690][C1691]。

逐项反查派单理由。原 29K 的一次性限制属于同一进程内的同一对象，人工回调不能证明另一进程无法重领。保管方 29J 的 Mutex 提供可跨进程的短锁，原持久领取与确认只涉及独立读端。这两份交接均未提供生产方首次 acquire 之前的跨进程预约实现。未见与上述分工或缺口相反的证据 [C1606][C1608][C1609][C1610][C1611][C1612][C1613]。

本岗只在生产方预约目录新增 p09.source.reserved。独立读端继续管理 .taken、.ok 和主件核回，本岗不领取主件、不接读端 Store。双方只需约定同一主机、同一锁文件和锁协议，由保管方分别注入短锁。第 3 项人工交件无需本服务，已过的独立保管验收和原游标用例均未复跑 [C1602][C1608][C1609][C1611][C1618][C1634][N01]。

## 1　原进程可采用的接点 [C1612][C1615][C1618]

reservation29l.py 第 14–107 行新增 bind，差异见 reservation29l.diff。将下式返回值接原 producer29i.Run.run_once 的 acquire 参数。调用时点仍由原 _Feed.check 在 before_attempt 的 current 放行后决定。此处只说明接口，无现场动作 [C1607][C1611][C1612][C1615][C1618][C1619][N01]。

```python
acquire = reservation29l.bind(
    order, scope, mutex=mutex, source_root=(directory, device, inode),
    observe=observe, reserve=reserve, head=head, from_live=live29j.from_live)
```

- 原保管方在各进程分别交同一把锁的 acquire、release 接口，沿 mutex29j.Mutex 的用法。source_root 是保管方独立绑定的本号本代唯一私有源目录，路径、设备号和 inode 逐次复核。所有进程必须共同使用且不得换址、删除或替换预约，不能按调用人另选目录。该程序不创建目录或签发凭据 [C1608][C1609][C1617][C1618]。
- observe() 在锁内独立返回原 binding、已认证调用写端身份和该代当前仍获准的布尔值。最后一项须覆盖原生产方资格、有效期及撤回。第 39–54 行逐项核同型绑定、原代次、原身份与读写分离。第 102–107 行在调用原 29K acquire 前，以原 file29.once 排他写入绑定标记并核回。已占或状态不清时不补领。标记仅用于防重，不能自证身份或交还成功 [C1605][C1612][C1617][C1618]。
- 第 56–97 行将源租约和 head 包在短临界区。头部核准与正文调用之间允许撤回。正文调用与最后一次检查在同一把锁内完成。锁只覆盖单次受托操作，转换、主机投递和独立核回不持锁。reserve、head、read、valid、release 必须是有界的本地操作，不能重取该锁、等读端或反向投递。撤回后保留归还操作，归还或异常退出都不清标记 [C1607][C1608][C1612][C1615][C1618][C1625]。

**实接仍缺**原持有人对授权服务和同代原绑定的独立认证、同机不可替换的互斥文件和唯一生产目录、与该锁同步的实时撤回来源、可在短锁内完成的原同窗回调及实际软件装载证明。现有接点不提供这些身份，不能从旧账或标签补建。若实际回调依赖读端放行，须先由持有人提供无此依赖的原子取窗边界。未测现场、跨机、断电恢复或实际读端联合运行 [C1602][C1609][C1611][C1618][N01]。

## 2　验收计划与首轮输出 [C1621][C1622][C1625]

PLAN_29L.tsv 八行逐项列性质、来源、脚本及摘要、基准和单项扰动。首次运行前固定计划，首轮外退 0，七件运行前后摘要不变，32 组观察与预期吻合。两名参与进程分别按运行前摘要加载 file29、cursor29k、live29j 和本次新增件，只用人工代次、人工租约与内存占位引用。人工互斥器在 Windows 对同一文件首字节加锁，与原 Mutex 的 acquire 和 release 签名对应。原读端模块只静核，未实例化或重验实际保管服务 [C1607][C1608][C1612][C1617][C1618][C1621][C1622][C1623][C1624][C1625][C1626][C1627][C1636]。

|records/first_29l.txt 行|观察|
|---|---|
|5–9|A、B 进程号分别为 36792、38272，控制进程另计。两端核同一人工锁的设备号和 inode。外部代次不符、写端换为读端均在首次落标前被拒 [C1621][C1625][C1627]。|
|10–17|A 进入原 reserve 时标记已在。B 首次遇锁忙，取得锁后在首个 head 前被 occupied 拒绝。A 取窗一次。归还前后 B 再用独立接点均被拒，源回调记录为空 [C1625][C1628]。|
|18–26|B 在 A 领取后直接取得短锁撤回，A 未进 head。在另一代头部已核、正文未取时 B 也能撤回，A 仅到 head。两次均未调用 read，均能归还 [C1625][C1629][C1630][C1632][C1633]。|
|27–34|A 在人工 head 内持锁并按计划自行退出 23，未走清理。B 从锁忙到实际取得锁，原预约仍拒绝重领，B 退出 0。子进程标准错误为空。该反例只证明进程离开后保留防重，不认定异常号已归还 [C1621][C1622][C1625][C1626][C1631]。|

## 3　前提和破坏性命令扫描 [C1604][C1634][C1635][C1636]

records/commands_29l.json 取本次 Codex 第零步至首证读回的命令原文、返回、补丁和输出路径。十四次本机命令、三次补丁新增五件，三十五个文件逐行列用途和支撑节。应有本机件无缺，不需列目录。第零步记录末尾保留工具的长输出显示提示，file29.py 的完整摘要另见运行前后记录。原样扫描见 records/audit_29l.txt。审计退出 0，程序摘要前后相同，新增差异逐行相合。无远程命令、服务器时点或 SSH 记录 [C1617][C1619][C1620][C1623][C1624][C1634][C1635][C1636][N01]。

扫描覆盖命令头、两份新增程序的语法树及人工文件记录。手工补齐动态调用。check_29l.py 第 43 行只编译四件已核软件。第 52–53 行的 send 只向本机管道打印。第 231–234 行由控制程序启动两个同脚本独立解释器，第 169 行仅让人工参与者自行退出，第 327–334 行等候退出。未发送终止信号。第 192、261–267、274、344 行仅在人工目录和本机记录目录新增。未展开解释器、原模块内部和门工具内部。快照后新增底单、审计及输出、本文、原 v6 门记录与相邻回执，只按绑定核验及读回，门按原设计核相邻版本名。未使用真实许可、研究输入或评分程序 [C1616][C1617][C1618][C1621][C1625][C1634][C1635][C1636][N01]。

SUPERSEDED-OK CLAIMS_P06_P09_NEXT_29L.txt 本次填时后派单相邻回执 [C1601]。
SUPERSEDED-OK P06_P09_NEXT_29L.md 仅沿本轮第 2 项及共同条款 [C1602]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 取派单指定的第 07 版技能身份 [C1603]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 取原核对纪律 v4 全文 [C1604]。
SUPERSEDED-OK owner_primary29h.json 核原主机及写端任命的行政依据 [C1605]。
SUPERSEDED-OK P09_ENDPOINTS_29J.md 只沿上游原角色范围 [C1606]。
SUPERSEDED-OK live29j.py 复用原同窗转换字节 [C1607]。
SUPERSEDED-OK mutex29j.py 仅静核保管方既有互斥接口 [C1608]。
SUPERSEDED-OK HANDOFF_P09_MUTEX_29J.md 取原保管方短锁和领件边界 [C1609]。
SUPERSEDED-OK P06_P09_ORIGIN_29K.md 沿前单的本岗范围 [C1610]。
SUPERSEDED-OK HANDOFF_P09_ORIGIN_29K.md 原游标的已核交接 [C1611]。
SUPERSEDED-OK cursor29k.py 保留原接头字节和调用次序 [C1612]。
SUPERSEDED-OK first_29k.txt 仅作原人工验证范围的依据 [C1613]。
SUPERSEDED-OK CLAIMS_HANDOFF_P09_ORIGIN_29K.txt 与该游标交接同次核回 [C1614]。
SUPERSEDED-OK producer29i.py 复用原生产方的 acquire 参数位置 [C1615]。
SUPERSEDED-OK gate_all.py 沿原 v6 文稿总入口 [C1616]。
SUPERSEDED-OK file29.py 用原私有目录、独占写入与绑定标记实现 [C1617]。
SUPERSEDED-OK before_29l.txt 首轮验收前的七件身份 [C1623]。
SUPERSEDED-OK after_29l.txt 同次外退与七件运行后身份 [C1624]。
SUPERSEDED-OK first_29l.txt 两进程人工原证，和外退记录并用 [C1625]。
SUPERSEDED-OK audit_29l.txt 扫描原始输出，与首轮记录互补 [C1636]。

```claims
C1601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_P09_NEXT_29L.txt | 60c1075f9176c34cac588d54ee70499f00c0adb2010fe1b649283aadd69e9fa9
C1602 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_NEXT_29L.md | 9878618d2c98e1c4a3213b0df53872c6cfcc8bf1b83f2f7d383c015ee8af8363
C1603 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1604 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1605 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C1606 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_ENDPOINTS_29J.md | 7bd627ae2da17daa26db511337fbb61b826ecf4fcffaf33a59906204adcaf936
C1607 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\live29j.py | 3a7a76306ecbb4e457ffbc5cec4da46541dfbf47bf479d7b47279a90186859b8
C1608 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29j\mutex29j.py | 5fd370a78e160377bb6e6c96a2bde18045e79566208c7657bcae6ddc9c25aa41
C1609 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29j\HANDOFF_P09_MUTEX_29J.md | 90ee24434f2eb88ed150263991a90597bf04da7ba538d5b4f958d068c1135bf3
C1610 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_ORIGIN_29K.md | 1c499e9671f60f26cbda58f5e810cf26cc6a15fb1a7e8a86b7d69baaf863976d
C1611 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29k\HANDOFF_P09_ORIGIN_29K.md | 7a830f1731610e4f521b72e9c6f017b372286ed06901c89a09c5b7b0e3b1d8e9
C1612 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29k\cursor29k.py | d9440c4dcf77c086121fa5bcbff373bc5e1397ac1194e90c962ff4883136ce29
C1613 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29k\records\first_29k.txt | ca91afa39de8c0449eaa4c1798ff6c7c7c2a342add328411375f2ab87afbe7d2
C1614 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29k\CLAIMS_HANDOFF_P09_ORIGIN_29K.txt | b895eac957d3058743c7fcebaae2dbad7c797f33db69c70ca90c4038d20a59c0
C1615 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\runtime\producer29i.py | ae6ea17f37f6341559a1850064d3c526bec769790de6d64ed71351eab9c77bd4
C1616 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C1617 | sha | T5\cl1331_wf_nuplan_142\primary_29a\file29.py | a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205
C1618 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29l\reservation29l.py | 2eb884796c862338652709a0c494e17f95b9f157fcca3f93d0077edccfddc797
C1619 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29l\reservation29l.diff | 4df05f9813b019818688aee7a93feb4f2cd0556b362770ed1e10e6b26922481d
C1620 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29l\records\step0_29l.txt | 2448d17b39e9f10989887d7d9151f9b6d856958fa369599639f15fa26bfb0039
C1621 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29l\check_29l.py | 656122949a0e01e042ae9f105dc6571447e659dae6c5d2cdd2071059ea0e8e91
C1622 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29l\PLAN_29L.tsv | 905164ce7ef1514fd08c5dae7e1701a21d3a9cf121ce005349a8d33d50d53bbb
C1623 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29l\records\before_29l.txt | 163ec2db819ce06aa9f489a6f727ece319beadc91616ebc1d56d7b35192bcfdf
C1624 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29l\records\after_29l.txt | adb5d48a490a5d9b4845afafa6603544c8fe6384fd8ea0273f9f4d6ce9a30022
C1625 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29l\records\first_29l.txt | 4b573fd58c1ef1142f4b21b3f89f524b9ac56312ec54660dcd0164d19d1a2a4a
C1626 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29l\records\children_29l.err | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C1627 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29l\records\manual_29l\shared.lck | bb7208bc9b5d7c04f1236a82a0093a5e33f40423d5ba8d4266f7092c3ba43b62
C1628 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29l\records\manual_29l\11\p09.source.reserved | c58e2dc27435947934fa992c40def5a32fbbb49dd26ae5090c06770887b3c00b
C1629 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29l\records\manual_29l\12\p09.source.reserved | d7bce0e5bf76711868f33fb743b458010639469a4004816243759c17e5d49198
C1630 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29l\records\manual_29l\13\p09.source.reserved | d6938db9e6ef068a546923d4b7759f4674f4471d9c47cf1240b495f9ca7ab746
C1631 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29l\records\manual_29l\14\p09.source.reserved | 7f5b7288ce6290c7d380108f2f8f204e00d9f89266b0fee5a5c04bde469e64d0
C1632 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29l\records\manual_29l\12\withdrawn | 36bde66f289a35683683b041c6d8f418a5f36607b547da25d00ad55891e80b88
C1633 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29l\records\manual_29l\13\withdrawn | 36bde66f289a35683683b041c6d8f418a5f36607b547da25d00ad55891e80b88
C1634 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29l\records\commands_29l.json | 59a41ff86330f55a454248edc8010743a944204f7f1894cae486673ac92f762f
C1635 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29l\audit_29l.py | 93db7966a36623e846144948247b20c9c9b8b24fec9d5fb205e05f8939adf1a8
C1636 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29l\records\audit_29l.txt | 3e6e71ebfbe80dadf7a18d5d06c425ba4c5faea28f7a4de20ea004b92912835d
C1690 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C1691 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本机工程分工及未覆盖范围。没有现场操作、真实工单、研究实物、实际源持有人认证、读端领取、评分或对外转发。
```
