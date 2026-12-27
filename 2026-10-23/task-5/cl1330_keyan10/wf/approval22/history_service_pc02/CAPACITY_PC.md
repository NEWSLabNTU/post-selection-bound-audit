# Wayformer 首段双端容量与动作数证据补记
Tier 0 - 本机拟议外层差异。无签发、访问、定额或现场作业。
Action: none

按原规程保留首稿、原验证和投影终收。原模拟票缺 required_free_bytes 与 required_inodes，旧 check_permit 未核这两项，若照搬票形会在原 241 的 phase.py 第 155–156 行失败。本稿修订本机外层接口，原双端程序、原号及旧测试不动。[C01][C02][C03][C04][C05][C10][C18][C19]
采用本目录新 history.py 配原 bindings.py。history.diff 逐行列差异。模拟器沿用虚构的订单和公件占位，只执行容量差异与原容量表达式的隔离测试，不把此前连通性结果写作新版端到端验证。[C04][C05][C06][C07][C08][C09][C17]

## 本地预算与外部证据

双端各自的阶段许可携带 required_free_bytes、required_inodes 和 capacity_sha256。前两项严格为正整数，拒布尔值和浮点值，分别等于本段待新增量加本卷其他尚未体现的承诺。本段如需额外临时空间或安全余量，应明确计入待新增量，不再扣除已落盘的历史、前序动作、已交还的预留或本号自身已留的额度。[C01][C06][C07]
capacity_sha256 指向本端另经核准的规范预算字节。预算绑定 issue、host、spec_sha256、根的 dev 和 ino、增量依据 basis_sha256、两类增量与未体现量及 commitments_sha256。预算不引用尚未形成的本票摘要，避免循环依赖。两端预算经各自原票摘要进入同一 order。独立核准的增量依据、管理岗即时核回的同卷承诺与原根即时实测三者分别取得，两串不同的摘要本身不能证明来源独立。[C06][C07]
发送端不重建缓存。原 access、ack、transport、done 至少对应 4 个新增项。接收端按批准的正文上限预留正文并另计写入开销。最低文件数按成员数再加 11，含 cache 目录、intent 和 ACK、重建的 common_windows、SPEED_WINDOWS、B10_ORDERS、inputs、project142 及接收侧 access、transport、done。原首段成员 4818，对应下界 4829。该值未覆盖其他管理、日志、临时文件及异常保全，不能作为核定额度。跨卷开销须单独核算。本次未指定实际容量。[C01][C06][C10][C11][C14][C15][C16][C17][C19][C20]

## 时点和失败处理

supervise 在本号排他登记后、子进程启动前调用 admit，先核本端预算、独立承诺及原根实余。双端 GO 等待结束后，每端在本端 spent 前再核，不能复用启动时数据。原岗提供 capacity_lock，按本卷串行核算并在锁内调用 retain_once，保留成功才独占落 spent 并读回。原号占用、容量保留和实际写入分别记账。[C06][C07]
241 的原 phase.py 第 155–156 行依然用可用块乘分配单元与可用 inode 做即时检查，未经改动。142 在已核销后、写 receive_history.access 和交付句柄前重核承诺、保留状态与实余。不能重复对本号收取未体现量。两端应将首段管理开销和已落位部分分开核实，保证原固定阈值在进入原程序时仍满足。[C06][C07][C10]
现场须由获准原岗在受托保护下提供 authenticated_increment、authenticated_outstanding、stat_bound_root、retain_once 和 retained。实测须来自同一个已认证根的文件描述符，在当前调用内取本机单调时点。服务负责根身份、认证、并发保留和故障留置，不能把内存替身当作实装。预算或来源不符、样本过期、额度改变或缺失均停止。核销后的异常保留 spent，另一端和 PC 也各按已到时点保留，不能假定一侧未用代表全段未用。[C01][C02][C06][C07][C08]
外层仍待独立授权原文、真实受托服务、时限、两端依赖、专属二进制句柄及退出核定。容量检查本身不授予发布、访问、传输、前向或标签权限。[C01][C02][C03][C06][C17][C19]

## 动作数的证据边界

142 的 lock_controls 逐窗调用 verify_compaction 和 window_counts。后者核单窗占用、候选数及 S0、D、R 的计数关系。原 projection142 核窗口数及动作总数为正，返回的 actions 沿用 project_pin。外层对回同一字段。4975485 是原 241 投影凭据值，没有取得 142 独立加总的证据，不据此声称全动作已由接收端重新计数或完成前向。[C06][C11][C12][C13][C19]

## 合成差异核验

本机差异测试退出 0。241 的等额样本通过，初核拒 28、核销前拒 10。142 的等额样本通过，初核拒 29、核销前拒 10，已核销到访问前拒 10。另以模拟 statvfs 运行原 241 两行容量条件，等额通过，字节或 inode 各自跌破时均拒。样本包括旧票、错误类型、承诺变化、错卷、过期、保留失败与保留丢失。未取真实空间、研究材料或重新运行旧链路。[C05][C06][C07][C08][C09][C10]

```claims
C01 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\SCOPE13.md | 88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031
C02 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\HISTORY_PC_r3.md | 9be826fb51bd1104fede067ba10b7d074c84ae1229caf1cc26fc6bc3560ce2b6
C03 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\CLAIMS_HISTORY_PC_r3.txt | 36392694eb44eac5cc24cedb53d030d49921b712002bb52e3a5479074e6eb122
C04 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\history.py | 40d1ef120f9eb091c1c5582bf24de0158a403f08a1ce62256fb66b164684836a
C05 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\synthetic.py | a625a7f3e7f8fb11f706319fee44e9a7a343a340a910bdd690e7882343920eaa
C06 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc02\history.py | 14cdfc93fcaa760f746bd115f09a401543ff080c5f93f6431cd67fd5509ed960
C07 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc02\history.diff | e0588c2777771d793a504b81684997a550403451207323b79a487197ef1841e6
C08 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc02\capacity_delta.py | bae2a91acf944ab21cb9c8e6d51a51e8284837568bcf230a4e98b155c80f0fa4
C09 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc02\capacity_delta01.txt | 76899d64f4398dcee9dbbe875c3ba963c8ca77c40ce6f9c34f675f3a3ba3cb1b
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\phase.py | 0e5b94b219a6e4971a8fdb0c57658ecc47931c892b3ea6160ca9daa7923263fa
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\mig142_pc_r1\joint_lf\forward142.py | e37f483ba6d8101e3b8584fdcba9449e9e1ed4787fce623b6f3f55cf3311ca88
C12 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\preflight.py | bf9ff5ca60316a7da9fd128f114f93cc04af7e3c44f76e0223078ab32c49a3a2
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\split.py | 7f2121a5217c4adacd0ff6788b01dd2a6c918db0da06f6feaa38a25b0a9552f3
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\receive.py | e219a97b2543d74b7c6a04a8ae257966948a8179862ab3ee3ec905a36f28bd54
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\mig142_pc_r1\site142_r2\attach142.py | 7faead7c1ee838394f67381e432df84890876c876c39bc14d44964ab24908549
C16 | sha | T5\cl1302_keyan10_preparation\wf142\r3\code\control04.py | a0634055767746c77481681c0c78d0423182408c922e30b84eeb92f49b32de00
C17 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\bindings.py | 6dd04a52f8e9fe031da34228ab0bc59a73c09dd7f49f2bf9d30549cdbc7db121
C18 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C19 | sha | T5\cl1330_keyan10\wf\approval22\link_pc01\history_project_admin01.txt | a944c186c320c1f8fc5447118e3cbff387dc5880104782e53afbb49b8c55e81b
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\attach241.py | f111a1cb17a03967637c5481a561c12854a5258bf2d80a3720dea26a43cfa527
```
