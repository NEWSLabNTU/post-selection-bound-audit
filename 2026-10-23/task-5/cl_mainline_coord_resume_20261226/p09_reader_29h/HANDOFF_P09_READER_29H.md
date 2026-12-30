# P09 29H 主件独立回读岗交接 [C101][C104]
Tier 1 - 误接目录会使父端依赖错误的提交。原件与增量分存，可由统筹按本机证据复核 [C101][C103]。
Action: none

## 0　认领及依据

按 29H 第一节第 2、3 项接独立读端。点名八件与来件摘要相合，29H、29A、29D、29G 四份相邻回执均核填时正文摘要和末行 PASS。第 07 版两技能与纪律 v4 已按同摘要全文核读。对所核岗位指定、独立预期和增量范围未见冲突 [C101][C102][C103][C104][C105][C106][C107][C108][C109][C110][C113][C114][C115][C116][C129]。

## 1　交统筹的接点

读端在独立受信上下文构造 reader29h.Reader(service, registry, principal)。service 用原父端相同的 service_link 模块实例，principal 由读端认证环境提供。对接面为 reader.identity 和 reader.lookup(auth, kind)。返回顺序为独立登记的 Binding、用途、commit 摘要、正文摘要、原字节。跨进程时需在接收侧按原 Binding 类型还原。原父端第 83–94 行核引用、身份、摘要和逐字节相等，成功后才进入 confirmed。写端在此处确认，原长度计量只借返回体 [C107][C108][C111][C112][C115][C117][C121]。

登记端独立提供两个无参只读方法。current() 给 Permit(binding, purpose, directory, device, inode, authorized)，含当期授权、完整绑定、用途、规范绝对目录及预登记目录身份。locate() 给本号实际查址。读端先核双方身份、授权、用途、域、批次、世代、包、日期、有序键、三成员及软件和外部版本。来请求仅用于比对。读取前后核目录与身份，返回前复核授权。file29.observe 以登记绑定核 attempt，独立读 commit 与正文，按实测长度和摘要重建标记。读端接口没有写入、重启或推进操作 [C107][C111][C118][C121][C129]。

## 2　增量首跑

PLAN29H.md 在首跑前固定程序、来源及单错预期。命令为本目录 python -IB -X utf8 cases29h.py。首跑退出 0，五件前后摘要一致。合成约定见 cases29h.py 的 fields 与 fixture，两个目录分别使用不同原始字节并各自提交完整标记。四用途均返回登记对象及手算编码对应的五元组。独立核回岗只测本端，未接入写端或运行原演练 [C119][C121][C122][C123][C124][C125][C126][C129][C130]。

- 仅改请求世代，读端在查址前以 request binding 拒绝。单改软件版本、有序键也各自拒绝。用途错误、预先撤权和返回前撤权均拒绝 [C121][C122][C126]。
- 第二个目录使用相同身份绑定和不同正文，单独核其提交成功。只改 locate 的返回地址，读端以 unregistered address 拒绝。另只改登记 inode，以 directory identity 拒绝 [C107][C121][C122][C126]。

本机用手造登记源和普通目录。真实独立登记、认证通道、只读权限、命名空间全程不可替换、租约和原域资源仍需原域接入。目录前后核对不能证明中途从未替换。写端故障项由原岗交，联合验证由统筹另排。本件仅供本机接口对接，未接站、触及真实输入、评分或封存 [C101][C104][C106][C121][C122][C123][C128][N01]。

## 3　前提与扫描

records/scope.tsv 按本次 Codex 直接调用归一记录至首跑输出回读。records/audit.txt 保存前提摘要、调用名和扫描原输出。delta29h.diff 覆盖两个新增程序。扫描对所列命令和新增程序直接调用未命中所查破坏性或远端操作，未展开解释器、外部模块内部和动态调用。快照后仅新增底单、本机审计及其输出、差异、本文和相邻回执，沿用已核门工具按设计读取绑定材料。无站端命令与读数。未接项按第 2 节留待统筹 [C103][C120][C127][C128][C129][C130]。

```claims
C101 | sha | cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md | 11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35
C102 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_P06_APPOINTMENTS_29H.txt | 73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57
C103 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C104 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C105 | sha | cl1331_wf_nuplan_142/primary_29a/HANDOFF_P09_29A.md | 9d28590e250b80f4eec0f9692a05fa2979a29b4aa8c1b6af6a9334655cf1839d
C106 | sha | cl1331_wf_nuplan_142/primary_29a/resource_29g/HANDOFF_P09_29G.md | bc3de955319e7c3c91102a797cf9a3b818ef68ccc77471ad0fa69235a4b986b7
C107 | sha | cl1331_wf_nuplan_142/primary_29a/file29.py | a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205
C108 | sha | cl1331_wf_nuplan_142/primary_29a/connect29.py | 60170290a8ee6080e64b887a62488619043ba5ff7a8e16e3628c8cb1d96ab623
C109 | sha | cl1331_wf_nuplan_142/primary_29a/CLAIMS_HANDOFF_P09_29A.txt | 84f52ecdb7efc51ea78e63100b828c0d605d3782ccb68f1540e1f8f369263445
C110 | sha | cl1331_wf_nuplan_142/primary_29a/resource_29g/CLAIMS_HANDOFF_P09_29G.txt | ee363e52930e55acafddd4a9bd2e64328d21dcfbe5e3c94c4311f161b6119e79
C111 | sha | cl1331_wf_nuplan_142/evidence_link_pc_1228/service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C112 | sha | cl1331_wf_nuplan_142/pc_parent_1228/parent.py | 0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd
C113 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C114 | sha | cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C115 | sha | cl1331_wf_nuplan_142/primary_29a/writer_29d/HANDOFF_P09_29D.md | 8558a3c5e1a1c53d51236657ed463cc0af3ed9630c6d52163bd5f180c2ed4cd5
C116 | sha | cl1331_wf_nuplan_142/primary_29a/writer_29d/CLAIMS_HANDOFF_P09_29D.txt | 457cae1609b9a7e88559f88a3c3967c2bf42335e6f3bb79eb352d1478fbde848
C117 | sha | cl1331_wf_nuplan_142/primary_29a/writer_29d/writer29d_py39.py | e6b345e1fb1efdd564a9cc0429123964cf693f930b5e9031082eae24eefbc300
C118 | sha | cl1331_wf_nuplan_142/primary_29a/reader29.py | 39dc00b46e41c3830265c53e66bc8772dee5cfd513790c08c1c7db5ad094876a
C119 | sha | cl1331_wf_nuplan_142/primary_29a/exercise29.py | 4b8d26888c1dfe0f5e289edc5821a31c4ae059caffcfa21be5cd3528f4545e33
C120 | sha | cl958_reviewer_tools_v6/r3/gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C121 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/reader29h.py | bac5278d8caa5770d563a81625cbbef98409065d47560d1e38bdd4747e41bf0b
C122 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/cases29h.py | 9a1d41a2f07f247e8f6511afc804f4b89e5cdebf11f23c9812b5aa89bbb1afc5
C123 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/PLAN29H.md | 9626a8f7a05ca31f0ff200b8ed1e23984f56dc73e5177138bb1d8a50ce498e76
C124 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/records/before.txt | e244c004097d0a29c1912d0cae9f40600d9cf21f5b31136915fd41de4623690c
C125 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/records/after.txt | e244c004097d0a29c1912d0cae9f40600d9cf21f5b31136915fd41de4623690c
C126 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/records/first.txt | 84f4f8726be21bd3c6d2896f8808771f14a745313a9e7ba9cce08fb4a4e67096
C127 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/audit29h.py | cd4365bf9a10fe83e3c375a05b9320aec0e08ff889dcf562d2bdfeb9de240e70
C128 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/records/scope.tsv | 78237946bce9e86c344e8aa19ec0b94d15e1b695ea4070dd8cb84ebbe8a96414
C129 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/records/audit.txt | 15f40470fa2d4cce34a844eb4498838796abd6ae513dd6b90d3d084b1e8ed843
C130 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/delta29h.diff | 401482ccf45fd2ce171dee1eb23d7d51a8ffaaaafe6b3676539c7632d136076b
N01 | nocode | 只说明独立登记与部署的外部前提和本轮范围。
```
