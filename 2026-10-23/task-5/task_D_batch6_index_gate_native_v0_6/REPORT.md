# v0.6 本机启动根绑定收尾

已将实际 deploy_once.py 的 ROOT 从误留的 v0_3 改为新的 v0_6_attempt1；remote_run EXPECTED_ROOT、C/E 请求、复制目标、独立账本/endpoint、索引/H5输出及 registry 的当次引用同步绑定该根。旧 v0.5 和所有历史输入保持原样。没有 SSH、部署、服务器运行、生产账本写入或 HELD 操作。批准标志继续为 false。

## 实际入口与路径

本机实际入口是本目录 deploy_once.py。它在任何 SSH 调用前读取 candidate_chain.check_candidate() 的结果；READINESS 的 execution_authorized=false 仍会拒绝执行。部署到服务器的候选根为：

`/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_D_batch6_index_gate_native_v0_6_attempt1`

部署入口实际 ROOT → stdin BODY 中 ROOT → package/supervise_once.py → package/remote_run.py → C/index_only_entry.py → reports/VALIDATED_INDEX.json → E/run_dynamic_autobot_sample.py 是本次检查的命令链。supervisor/controller 的根由各自真实部署位置 parents[1] 得到；controller EXPECTED_ROOT 与部署 ROOT 精确相等。E runtime 仍由同次索引验收记录生成。

当次路径分别为 source_snapshot.sqlite3、test.sqlite3、s、artifact/index、autobot_sample、work/{tmp,cache,mpl,home}、reports、controller.stdout/stderr 和 CONTROLLER_EXIT.json。复制、五条 registry request/record、C plan/request、E runtime template 均重算哈希依赖。未新增远程回收程序；读取结果的位置由实际 supervisor 和 controller 的写出表达式绑定。

CHAIN_PATHS.json 按旧 v0.5 中的具体 JSON 文件和字段位置登记 43 个当次路径、1694 个历史只读路径出现位置。检查时不能把旧历史路径拿来充当新的输出根。原 v0_3 inventory、CL51b 原始快照、原回执及生产场景引用保留原值和原哈希；不是按 PROJECT 大前缀笼统允许。

## 实际本机测试

tests_suite_02 是最终整套结果：test_local.py 40/40；test_chain.py 11/11；test_final.py 副本及绑定检查通过。三个 OS 退出码均为 0。该轮执行前后全部实现、测试源码、包内容和启动清单哈希一致。没有沿用 v0.5 的 38+2 合并结果。

11 项整链用例包括最终候选正例，以及实际 deploy_once.py 中还原 v0_3 ROOT 的负例、supervisor 旧 controller 命令、remote EXPECTED_ROOT 错配、退出回执外部路径、E 错 runtime 参数、endpoint/ledger/复制目标/E输出/内部registry旧根。均调用同一个实际静态检查函数，修改只存在于内存负例中。

tests_suite_01 原始记录保留：40项旧回归与副本检查通过，新整链检查因在整模块查找 argv 时同时看到 ident() 内局部 argv 而拒绝。修正仅限新检查器将 scheduler argv 取值限定在 remote_run.main() 作用域，更新启动清单后以全新 tests_suite_02 目录重跑整个套件。C/E、预算分类、SQLite读法、四预算公式及运行生命周期未因此改变。

真实硬链接与 SQLite 文件均只在本机合成目录创建。原分类/WAL/继承/冻结副本/C original_commit 的测试仍用实际被测函数。四闸部署边界是记录调用参数的桩。启动根检查只解析实际 Python AST/JSON，不运行部署、服务、SDK或H5。因此本轮结论只覆盖本机静态绑定与合成回归。

## 尚需现场确认

Linux真实目录/链接/文件身份、原 CL51b 主文件与当前 source 输入、当前 WAL 事务与未写承诺、实时 df/四闸、生产服务身份和唯一写者、完整部署 SHA 以及 C index-only → E 原生H5/checker 仍未在本轮实际运行。原历史来源风险和生产授权范围不因本轮变化。现场执行与放行由主会话另作决定，本交付不作放行裁定。
