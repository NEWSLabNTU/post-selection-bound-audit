# P09 独立保管方跨进程互斥　29J 第 2 项 [C801][C831]
Tier 1 - 不同进程若未共用同一把锁，撤回与登记可能交错。仅本机 Windows 人工竞争已核 [C801][C835]。
Action: none

供保管方接入的新增普通程序是 29j/mutex29j.py。无需更改既有 critical29i、claim29i 与读端。变更原文见 records/addition.diff，原始竞争记录见 records/first.txt [C809][C812][C831][C835][C848]。

## 0　第零步 [C801][C802]

七件点名输入摘要相合，本单和前次临界区交接的相邻回执均核填时正文摘要及末行 PASS。统筹收件记录对上原交接。沿第 07 版两技能和纪律 v4 同摘要全文，按既有独立职责承接。未见与第 2 项理由相反的原证 [C801][C802][C803][C804][C805][C806][C807][C808][C822][C847]。

## 1　缺项和接入 [C809][C831]

在点名的十件普通程序中，原临界区接收外部 mutex，原手例用线程锁，读端另有本地防重及永久领取文件。所核程序未给出可供无关进程分别打开的锁实现。新增适配复用标准库系统锁和原管理目录绑定 [C809][C810][C812][C813][C814][C815][C816][C817][C818][C819][C830][C831]。

- 各进程由独立保管方分别装入同一版本，传入 mutex29j.Mutex(store, path, device, inode) 作为原 critical29i.Custody 的 mutex。store 是原 claim29i.Store，后三项是独立核定的同一个既有专用文件的绝对路径、设备号和 inode。须为该管理目录直接子文件、普通单链接且至少一字节。程序不创建、不截断该文件，核目录、文件与已开句柄身份，取锁后再核 [C809][C812][C817][C831]。
- 领取及最终确认仍经 critical29i.load 与其私有 finish。保管方撤回与其他同号状态变更仍在 with critical29i.exclusive(c) 内完成，释放前变更须对后继可见。实时来源、原父端投影及写端只收读端口的约定不变。不要持锁派生子进程。默认阻塞取得，人工竞争用 blocking=False 观察被占。锁释放不会清除 .taken 或 .ok [C806][C809][C812][C813][C815][C831][C832]。
- 本机 Windows 用 msvcrt.locking 锁首字节。另附 POSIX 的 fcntl.flock 分支，未运行。须由保管方确认同一主机、同一锁协议、同一不可换址管理目录和文件，所有参与者共同遵守，并独立落实身份、授权、撤回可见性和异常处置。人工锁及撤回文件仅在测试程序里创建。未核现场、跨主机、存储断电或部署，不提供真实资格 [C801][C809][C831][C832][C835][N01]。

## 2　验收计划与首证 [C832][C833]

预先固定四行计划及摘要，Windows Python 3.9.13 以 spawn 启动八个子进程。主检查一次退出 0，标准错误为空，34 对观察与预期相符。每组双方均为独立解释器，持锁时竞争方实际尝试立即取锁均返回 False。人工构造器仅准备本轮对象，未执行旧测试 [C814][C832][C833][C834][C835][C836][C844][C847]。

- 错 inode 被拒。领取进程 11340 在 .taken 已写且尚持锁时按计划直接退出 23，不走清理。竞争进程 18048 随后可取得同一把锁，仍被原领取记录以 occupied 拒绝，无回执，保持 UNCONFIRMED [C812][C832][C835]。
- 撤回进程 36560 先持锁，确认进程 41500 不能抢入，随后失权且未取回执。新进程 39132 同样观察到撤回，历史为 UNCONFIRMED [C832][C835]。
- 确认进程 4936 末次采样至落盘期间，撤回进程 41196 不能抢入。确认只取一次回执，撤回进入时看到 CONFIRMED。新进程 19612 失权且保留原确认历史 [C832][C835]。

## 3　工具修正、前提与扫描 [C804][C845][C847]

按纪律 E 单列两处本机辅助工具问题，验收脚本、输入和预期均未改，竞争测试未重跑 [C804][C834][C835][C844][C847]。

- 源码定位命令在参数绑定时收到两组嵌套数组。原命令及工具错误段见 C823、C824，原值诊断见 C825、C826。先留原因，另版仅合并成同十项平数组，匹配式不变，执行一次。差异和输出见 C829、C830 [C823][C824][C825][C826][C827][C828][C829][C830]。
- 运行后摘要采集受末尾 Select-Object 的前三行限制，原文件保留。诊断见 C838、C839。记录原因后，仅将输出改到新文件并去掉显示条数限制，重取一次原十三件摘要。三条与原清单前三条一致，完整清单与运行前逐字节一致。两份首版脚本均为原命令加相关路径定义的留档 [C834][C837][C838][C839][C840][C841][C842][C843][C844][C847]。

records/commands.txt 按本轮 Codex 直接操作至补全摘要和取得扫描模板归一，列明角色和节号。records/scan.txt 原样附人工文件底单、六份 PowerShell 和两份 Python 的直接调用扫描。所列破坏性或站端动作无命中。手核 os._exit 只结束人工领取子进程自身。未展开解释器、库和间接调用。快照后仅本机制作与核验扫描、差异、交接和回执。门工具按设计读取普通绑定。无站端操作、实际凭证、研究输入或评分 [C801][C832][C835][C845][C846][C847]。

SUPERSEDED-OK parent.py 仅引原人工构造器使用的父端类型 [C806][C814][C819]。
SUPERSEDED-OK first.txt 为本轮竞争首证，argument_first.txt 是定位工具的独立报错段 [C824][C835]。
SUPERSEDED-OK reason.txt 与 pin_reason.txt 分别记录定位工具与摘要采集，互不替代 [C827][C840]。

```claims
C801 | sha | cl_mainline_coord_resume_20261226/takeover/P09_ENDPOINTS_29J.md | 7bd627ae2da17daa26db511337fbb61b826ecf4fcffaf33a59906204adcaf936
C802 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_ENDPOINTS_29J.txt | 8c9b7983911cf169a6bb74345d6bda5525eb14ab0ece56b9e07807f8de58f276
C803 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C804 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C805 | sha | cl_mainline_coord_resume_20261226/takeover/NEXT_RUNTIME_PRIMARY_29I.md | d8b20984fcd6ff5f6c5e1351d893b7e7d03a41460291acb314881ff354557a96
C806 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/HANDOFF_P09_CRITICAL_29I.md | dc5431f6f675fe77fb2e73165b0cbd467500178e6ff50d60a34a6c1696428b6a
C807 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/CLAIMS_HANDOFF_P09_CRITICAL_29I.txt | e3d15063af8203cc6c1876a6bcc31e475ee64409e192eaef41fe5fb3c303a36a
C808 | sha | cl_mainline_coord_resume_20261226/takeover/records/verify_primary29j.txt | 96bd876c4f08105a7604a42205d2cdbd1e2265966c2ec9e9a3fd15576e65fde2
C809 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/critical29i.py | d7c987a67c7f9495278c2035203a89104528634a4671b0f8eba6dc71cc7e8665
C810 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/check_critical.py | fcdd782924885badddb4a49e24ee14ce728a899428e3eacdee5d152c025f6540
C812 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/claim29i.py | 332b76f5f3024964ef14f55fcadfec84a260549e8d67f16832e013d169948d3a
C813 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/supply29i.py | ffd2d810b250f9d543de76752061b1cd07ca6f4ce9d011b41a485330c306306f
C814 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/check_supply.py | 190b22c9bc14c9f80d2078f945f2c615ef8282faec90e3ed08bb75b8fefdd3df
C815 | sha | cl_mainline_coord_resume_20261226/takeover/reg29i/registry29i.py | 6817457af0714ab7a617b98e3224180884636d5e00b4170f321c5d30a810a722
C816 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/reader_edge29h.py | bf631bfed39ee001b532b4ad44a4dc50545807bc01cf1dbc7990d9a95bf408b5
C817 | sha | cl1331_wf_nuplan_142/primary_29a/file29.py | a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205
C818 | sha | cl1331_wf_nuplan_142/evidence_link_pc_1228/service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C819 | sha | cl1331_wf_nuplan_142/pc_parent_1228/parent.py | 0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd
C822 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C823 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/argument_first.ps1 | c00d8aa8f12e012d09832c60a6fa72980bb48d4d981fc1a746bbfc284d64ff64
C824 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/records/argument_first.txt | 051308c8eb28bb0acf836c17dda8fabe29766a414d78b5d2fc47d8932f2fd979
C825 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/argument_values.ps1 | 7b567946ae577cfbf698bc132d1aff245695cd7a0dc69d1a0a36602a0ec528bd
C826 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/records/argument_values.txt | c1e1d15865d243e8217d8fbf97b584cea26da2df645d21bad2fff809bf8c5dfb
C827 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/records/reason.txt | 5a3d2b11dac3176dc402dd2801cdddbb39b4ef7184efb868f6ecd124d9b2d7d9
C828 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/argument_fixed.ps1 | ae9b9f15cc4dca743e2ebfba04a08f5f8bb6885253a4e4764f00f3058da97f16
C829 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/records/argument.diff | 6efc3db6e7f93e5e621f0c57794e92d95fd628691da58481cec0856b4ffdf522
C830 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/records/argument_fixed.txt | fc26291ad7f7a27e8d0d1fcaa62b08c3b62532aa765eca39dfde0693faa5f868
C831 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/mutex29j.py | 5fd370a78e160377bb6e6c96a2bde18045e79566208c7657bcae6ddc9c25aa41
C832 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/check_mutex.py | 7a022d56a2badd57061894a8854d80de23a744b3007cfab0a3d82b1d4f602ce2
C833 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/PLAN_MUTEX.txt | 0f76526520c9b0920d421595d94b2f0c1010d18d85bd4adabd7578726a634c95
C834 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/records/before.txt | 4f62d2ba3bdafc93bd14a72e381b4ec54639c6564b1d2173449737059009dd3b
C835 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/records/first.txt | 5c2d32cb49c4e3f49e7df4d741543bd91db087cbb80a59f275088d5a18136d12
C836 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/records/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C837 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/records/after.txt | fd84b104f41b15c2d2cf9c64098f5ae99c373f681101ef6134065f95a943697c
C838 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/print_pins.ps1 | 3a4954ea1452c3d56b72131d75dfce00da3f978341f991818ba64b2973ba39a9
C839 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/records/print_pins.txt | dfad4f6ee4afe9c03bbf0603945cf218c022cfc94263713abf137581442069ec
C840 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/records/pin_reason.txt | 269ab8f05aa4da75e60fbcbfcd257e1e9113b2439aaf1254139592fe26a9ab04
C841 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/pin_first.ps1 | f14e8b335fa8b2ed852b12e394fca1b8f4207b2e6b13672db50cf52f63e7a877
C842 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/pin_full.ps1 | 43361db2c2e6435131743e1fefad79ed887150e2fde6942355c91f49cf4f7e5b
C843 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/records/pins.diff | 7ed2a428ac38e0d2251960e15745075fc8a2c576fddfa88b4b8969012b5c7900
C844 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/records/complete.txt | 4f62d2ba3bdafc93bd14a72e381b4ec54639c6564b1d2173449737059009dd3b
C845 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/records/commands.txt | 6a69fb1803f133b8927251ad6b18309176713f216dd1fc9bf4ff0c05dde9c0aa
C846 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/scan_mutex.py | b88fbd974632c0dfa8fbe95880ca7460a355ce30ed27ab35ef9929d5e0997cd8
C847 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/records/scan.txt | 8209b4566cf302a52cb9faaae3aad43354a9d6000a6cdbd99c558fc3b22e4321
C848 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/records/addition.diff | 5a6ba1e3277503216ec53e7231750af5f68cb215263561728c48bf837a7a80f3
N01 | nocode | 现场受托主体、固定锁文件、平台语义及参与方履约均未核。
```
