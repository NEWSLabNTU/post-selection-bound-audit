# CL815 派发：从 118 测 lab drive 的读写速度（CL776 第 3 项补做）

级别 1 - 写错的代价是按错的读速决定 WOMD 的 MTR 数据放不放 lab drive；恢复途径是重测，本派发不占卡、不训练、不动任何现有运行。
Action: read-only
写于 2026-11-30 23:46，CL776 审查会话（118 与 lab drive 线），skills 发布 `T5\cl635_skills_release_active`。收件：交出 `D:\Codex\2026-10-23\task-5\cl776_server118_survey\exec\DELIVERY_CL776_SERVER118_SURVEY_20261130.md` 的执行会话 [C01]。负责人发出本派发即为批准。输入：负责人已在 118 上用自己的账号挂好的 lab drive。写入目标：`/home/thsxw/labdrive_home/cl815_readtest/`（lab drive 上负责人自己的家目录内）；本机 `T5\cl815_labdrive_speed\exec\`。可能的花费：无 GPU；在 lab drive 上留下约 32 GiB 测试文件。

## 0 这份工作支持什么

CL776 的把关 [C02] 认为：118 要承担 WOMD 的三颗 MTR 种子，卡在数据放哪里。负责人 11-30 23:42–23:44 在 118 上用自己的 lab drive 账号挂好了两个目录，可用空间各约 20T，本账号都可写（他的终端截图，审查方看过，未落盘）。现在缺的只有一个数：118 从 lab drive 读数据能有多快。方案乙每个训练约需 41 MB/s，每条样本约 431,518 B [C03][C04]。

## 1 已有的状态（第 1 步只读核对，不符就停）

- 挂载：`thsxw@140.112.28.100:/home` 挂在 `/home/thsxw/labdrive_home`，`thsxw@140.112.28.100:/lab` 挂在 `/home/thsxw/labdrive_lab`，`thsxw@140.112.28.100:/` 挂在 `/home/thsxw/labdrive`，类型都是 `fuse.sshfs`。用 `/proc/mounts` 核对 [C05]。
- 这些挂载是负责人输密码挂的。你不要卸载、重挂或改动它们，也不要输入任何密码。测试中途挂载断开（读写报 `Transport endpoint is not connected` 之类），就停下请负责人重挂，不要自己重连。
- NAS 主机公钥指纹：`SHA256:7kzHGLhGUbALlG7QfQrfk+RtL5vS5bDM5TEXwrkGFn8`（负责人截图里的首次连接提示）。本派发不直接 SSH 到 NAS，这一行只作记录 [C05]。
- 登录 118 沿用 CL776 的专用身份与钉住的主机公钥 [C01]。第一条命令仍是 `nvidia-smi`。

## 2 要测的

所有测试文件写在 `/home/thsxw/labdrive_home/cl815_readtest/` 下。`/home/thsxw/labdrive_lab` 是实验室共享区，本派发只核对它的挂载，不在里面写任何东西 [N01]。

1. 写：8 个各 4 GiB 的测试文件，内容随机，不取任何已有数据。报每个文件的写入时间与合计写速。
2. 大块顺序读：先 1 个进程读 1 个文件，再 8 个进程各读 1 个文件，每次至多 60 秒。报 MB/s。
3. 训练式随机读：按训练的读法，每次从测试文件的随机偏移读 431,518 B 的一块。先 8 个读者（一个训练的加载进程数），再 16 个读者（两个训练同时跑），每次至多 60 秒。报总 MB/s 与每次读的延迟中位数和 95 分位。
4. 读第 2、3 项时同时记录：118 上 sshfs 进程的 CPU 占用（加解密的开销）、`eno1` 的收包速率，以及 118 到 `140.112.28.100` 的 `ping` 往返时间（10 个包）。
5. 第 2、3 项各做两轮，两轮之间至少隔 10 分钟；记下每轮的时刻（NAS 和网络也有别人在用）。

**缓存。** 报出的读速不能来自 118 自己的页缓存（118 有 125 GiB 内存，32 GiB 的测试文件刚写完时可能还在缓存里）。用什么办法绕开或清掉缓存由你定，但要写明办法，并用一次“不绕开缓存再读一遍”的对照证明这个办法确实起了作用。不能用 sudo。

## 3 科学约束（不可变）

- 不读任何真值、标签、开发集或留出集的分数；不打开 lab drive 上任何已有文件（只在 `cl815_readtest/` 里读写你自己生成的文件）[N01]。
- 不占卡，不启动 GPU 进程。
- 不删、不改、不移动任何已有文件；测试文件测完留在原处，在交付里列出，删不删由负责人另说。
- 不碰别人的进程，不 sudo，不挂载、不卸载。

## 4 验收（审查方列性质，执行方写验收计划，随交付回来）

按纪律 C 节写验收计划：每条性质一行，写检查脚本（路径、SHA-256）、预期值及来源、一个必须通过的用例、一个只改一个字段必须失败的用例；第一次运行前记下计划摘要 [C06]。

- P1 每个读速数字对应的读取没有命中 118 的页缓存。保护：不把缓存速度当成训练能拿到的速度。必须失败的情形：同一文件刚读过、不清缓存再读，那次的数被当作结果。
- P2 第 3 项每次读的块大小与 431,518 B 相等，偏移是随机的。保护：测的是训练的真实读法。必须失败的情形：块大小用了别的值，或偏移按顺序递增。
- P3 本会话在 118 与 lab drive 上的全部写入都在第 0 节点名的写入目标之内。保护：负责人的家目录与实验室共享区。必须失败的情形：命令记录里出现写到点名目录之外的命令。
- P4 每个 MB/s 数字可以由原始日志里的字节数和时间重算出来。保护：报告与原始输出一致。必须失败的情形：报告里某个数与原始日志重算的结果不符。

可以另加至多三行“未列的性质”，写明各防什么损失。

## 5 授权与停下

- 工程问题（脚本写法、超时、解析）在约束内自己解决，事后记录；纪律 E 节适用 [C06]。
- 停下照纪律 A 节。另外：挂载不在或中途断开、需要密码、空间不足，就停下问负责人。
- 子代理与工作流可以用：代理的结论不直接采用，进交付的每一点由保存的脚本重新得出，并打印观察值与预期值；交付附代理工具调用的范围记录；代理同样受纪律 D 节约束 [C06]。

## 6 交付

`T5\cl815_labdrive_speed\exec\DELIVERY_CL815_LABDRIVE_SPEED_<日期>.md` 一份。内容：第 2 节各项的结果表（每项附原始日志路径）、缓存办法及其对照、测试文件清单、验收计划与结果、纪律 C 节的前提文件节与破坏性命令扫描、所有脚本的路径与 SHA-256。不需要你给建议。交付后停下 [N01]。

```claims
C01 | sha | cl776_server118_survey\exec\DELIVERY_CL776_SERVER118_SURVEY_20261130.md | be340c9e7ed8356b187f6fd5b510900726b6e833ab4d37424d156b04955a3a3e
C02 | sha | cl810_gate_cl776\GATE_CL776_DELIVERY_AND_118_RECOMMENDATION_r2.md | 9fe949b297636cc0c99b7182ec2c6e4cb4e87939963f68eedcdf2d2c3427ece2
C03 | line | cl722_mtr_trial_dispatch\GATE_SUPP04_AND_DECISIONS_MAP_SCHEME_WOMD_HOST.md | 47 | contains "Each 乙 training needs about 41 MB/s"
C04 | line | cl722_mtr_trial_dispatch\GATE_SUPP04_AND_DECISIONS_MAP_SCHEME_WOMD_HOST.md | 10 | contains "431,518 B with the manifest"
C05 | server | 负责人 11-30 23:41–23:44 在 118 上的三处 sshfs 挂载与 NAS 主机指纹（来自他的终端截图） | executor verifies in step 1
N01 | nocode | 这几句是给执行方的写入范围与交付要求，不是对任何代码行为的断言
C06 | sha | cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
