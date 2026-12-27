# 验收计划 CL1135：预检 b、起跑脚本、放行生成脚本、总日志脚本

对应派发 `DISPATCH_CL1135_MULTIOBJ_WOMD_PREFLIGHT_B_AND_LAUNCHER.md`（a75232e0…）第 1 节 P-1 到 P-9。

次序说明（如实）：本文件原定在第一次运行之前写好并记摘要。写它的脚本报错，部署却已随同一条命令发出，预检 b 第一遍于 2026-12-13 23:57:52 起跑，早于本文件。本文件写下时，第一遍只显示到读账本，没有任何 P-1、P-2 的判定。判据写死在脚本里，脚本摘要在起跑前已由 241 打印。因此第一遍只算试跑；本文件摘要记下之后，用同一份脚本、新目录再完整跑一遍，以第二遍为准。起跑脚本与放行脚本的演练排在预检 b 第一遍之后，晚于本文件。

判定脚本打印期望值与观察值；P-1 到 P-8 取回的输出统一由 `check/check_rehearsal.py` 再判一遍。

| 编号 | 检查脚本 | 判据 | 判据出处 | 必须通过的例子 | 必须失败的例子 |
|---|---|---|---|---|---|
| P-1 | `code/preflight_b.py` | 标签进程自己的 `run()` 用正式配置走到开标签那一行；此时阶段次序为 environment、inputs、child、before_access，九个打分模块已在，原生代码不在，热身已做；随后登记的 `_prepare` 第一次运行，返回 `Stage0Dataset` 与 `CausalLabels`；原有模块的文件没有被换掉 | `wmo_label.py` 的 `run`；`provider.py` 的 `_prepare` | 正式次序的那一次加载；分叉进程里不放假模块的对照 | 分叉进程里先放同名假模块 `omegaconf`；另一次放 `causal_labels_pb2`：都必须以 Stop 结束 |
| P-2 | 同上 | 登记的 `scan` 函数体原样运行，加载与扫描在同一次调用里；训练分片 00008、00020 各 100 个场景全部通过取标签程序的核对；有效位与源文件相同；与独立写的第 20 帧变换最大差 < 1e-3 m | `provider.py` 的 `scan`；读取线补充 03 报告第 2 项（那次实测 3.8e-6 m） | 200 个场景，加两份清掉一位的副本走“不合格”分支 | 一个场景改一位：文件改而摘要不改，须停在 source_authentication；摘要也改，须被看出与登记的有效位不同；原生输出的掩码改一位，须停在 mask_identity |
| P-3 | 同上 | 审计钩子拒绝计数为 0；运行目录没有 ACCESS 文件；取标签对象构造数为 0；`formal/` 不存在；服务器侧访问日志不存在 | 派发 P-3 | 整个预检 | 开头对评估集场景目录一次打开、一次列目录，都必须被钩子拒绝（钩子在打开之前拒绝，没有真的打开） |
| P-4 | `check/check_launcher_text.py`；`remote/chain_cl1135.sh` | 起跑命令与交付第 6.2 节草稿逐个词相同；位置参数只有三个；演练时真实进程的命令行与期望逐词相同；演练版与正式版只差 7 行字面量 | 交付第 6.2 节 | 正式版脚本全文；演练一次 | 正式版字节：参数 0、1、2、4 个、摘要不是 64 位、放行文件不存在，都以 3 退出并且不启动；文字检查另用一份把 nice 19 改成 18 的副本，须判不同 |
| P-5 | `remote/chain_cl1135.sh` | 运行目录已存在或空闲显存低于门就不启动，写明原因，不等待 | 派发 P-5；交付第 6.4 节 8,192 MiB | 演练一次起跑 | 起跑后再起一次（运行目录已存在）；门改成 40,000 MiB 的副本（高于整卡） |
| P-6 | `check/check_rehearsal.py` | 起跑前、运行中、结束后三份读数；文件清单与预期的 10 个文件一致；END_FACTS 的摘要与取回文件相同 | 证据清单 E-5、E-7、E-11 | 演练一次 | 派发写明无 |
| P-7 | 同上 | 读回进程号、命令行、日志第一条；与文件一致 | 派发 P-7 | 演练一次 | 派发写明无 |
| P-8 | `code/make_release.py`；`check/check_release.py` | 正式入口自己的 `verify_release` 接受生成的文件 | 交付第 6.3 节；`wmo_gate.py` 的 `verify_release` | 演练版生成的放行文件 | 多一个字段、少一个字段、换运行目录、错摘要，都必须拒绝；生成脚本的四种拒绝 |
| P-9 | `check/test_shared_log.py` | 旧内容是新文件的前缀；打印的摘要等于所写那一行；字段与次序等于交付第 7 节草稿 | 交付第 7 节 | 开始、结束各一次；被杀的一次 | 没有开始行就写结束行、重复写、摘要不符等 |

停下的条件：P-1 或 P-2 不过；钩子计数不为 0；原因说不清。

未列而加做的一项：起跑脚本另看 `/mnt/evo` 可用 ≥ 70,000,000,000 字节、可用内存 ≥ 25,769,803,776 字节，与标签进程自己的环境检查同值。它防止因盘或内存不足白白用掉一个运行目录与一份放行文件。

脚本摘要（换行统一为 LF）：

```text
47f56f6a9fb29b63479184b66804cd6bdccd35c589eaf6e5417d3289c1e068ae  code/preflight_b.py
4a43f9c348ab18ef06f2348d29ba0a8fb50d0b5eb76353d610f20950fd20a34b  code/launch_formal.sh
4d0d4759ab4b9fe2d2bab88afcd4d72378e7413ab16729ecf1f3e181ea62220b  code/make_release.py
5c0b0b65ef3d75698f4886f838f08e3c744c20fddd7790347fa97f2c8f1ab4c0  code/shared_log_start.py
9d6e80fd2c77d58d0b4e7d56623cb9bfdc2de52e21a827fb7aa6bc9f5b3d00d8  code/shared_log_end.py
a9720638e2f4ca6f55aa52dbbe575fe9c218e983435fbcfdcab23f9b9f3c4387  check/check_release.py
5615ffcf3494a42f2bf3b561fc0e419bfb642fe9ae810a6131b4ff9f87cb612f  check/check_launcher_text.py
ab999fa4f461a00d068af4401cafc58493d85f8b186bda4e81e42a4fb3706008  check/test_shared_log.py
5589410d8cce37f028f030e5a95416cc51de596cdf355c0b4f1c71fe74e31a1a  check/check_rehearsal.py
3c907b25a1c4bb64fc805d09b2090da54be6905be962d3313e94beb46dd277ea  check/build_rehearsal.py
0791cef0a574800930aa37a58ccb43dddd338df262f40b9b48a25cee29fee1e2  remote/chain_cl1135.sh
c133736bfc0855faf1ccd5a8a1570f400a5a7d94177f93aa65f62cc33ef14974  remote/c_deploy.sh
```
