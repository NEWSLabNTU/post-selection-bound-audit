# CL999B 走查表：受保护构建的生产链（按将要运行的代码写）

执行会话「留出H5前提」。代码在 `exec_build\prod\`：
- 243 作业 `pb243_job_v2.sh`。演练时以 `pb243_job.sh` 之名发送，摘要 025c7a2e。
- 241 作业 `pb241_job.sh`，摘要 9de2e8ec。
- 启动模板 `launch_243.sh.in`、`launch_241_v2.sh.in`（v2 取代 `launch_241.sh.in`：v1 把 pullsum.out 末 25 行即场景文件名打回本机，v2 只打汇总行与不 OK 行数）。

演练根目录：243 是 `/mnt/disk1/thsxw/unitraj_av2_v1/cl999_build_rehearsal/v2`，241 是 `/home/thsxw/cl999_build_rehearsal`。

| 步 | 跑什么（文件:行） | 主机与进程 | 读 | 留下的状态 | 能在哪里失败 | 失败时丢什么 | 能否续跑 | 演练走到了吗 |
|---|---|---|---|---|---|---|---|---|
| 0 | 第一步核对 `pb_listcheck.py` | 本机，一次 python | 确认侧清单（只算摘要、比表头、数行），期望摘要文件，开发集表头 | 无 | 摘要、表头、行数任一不符 | 无，后面不开始 | 是，只读 | 用 3 行开发集清单走了；真清单没走 |
| 1 | 启动 `launch_243.sh.in:30`（载荷）、`:50`（setsid nohup） | 243，SSH 会话里的 bash；作业脱离会话 | 载荷；CL968 在 243 上的 5 份副本 | 根目录、`inputs/`（含清单副本）、`run/job.pid` | 根目录已存在；载荷摘要不符 | 无，不启动 | 续跑模式核同一批摘要后再启动 | 走了（#6173、#6174、#6177、#6178） |
| 2 | pre 段 `pb243_job_v2.sh:58` | 243，作业 bash | /proc、系统版本、df | `run/pre.out`（主机、CPU、系统、库版本） | 可用空间低于余量 | 无 | 每次都跑 | 走了 |
| 3 | list 段 `:66`，`pb_listcheck.py` | 243，python（转换环境） | `inputs/list.csv` 等三个文件 | `run/list.out`、`list.done` | 同第 0 步 | 无 | 是 | 走了 |
| 4 | allow 段 `:74`，`pb_allowlist_from_zips.py` | 243，python | 清单行指向的压缩包中央目录；不匹配的条目只比较、不留 | `allow/` 下 5 个文件，含清单录制的分片路径 | 某录制 0 个分片，或分片数与 db_shards 不符 | 无，不写输出 | 是 | 走了：3 段录制、4 个分片 |
| 5 | extract 段 `:82`，`s05_extract.py`，逐录制运行 | 243，python，ionice 空闲级 | 压缩包里获批录制的分片（按名字 getinfo） | `dbroot/` 下的 .db；`run/extract/<k>.done` | 分片不在包里、大小不符；某录制有文件却没有完成标记 | 已解出的文件保留，不清理 | 逐录制跳过已完成的；中断留下的文件让作业停下，由操作者处置 | 走了；N12 停点也走了（#6178） |
| 6 | maps 段 `:102`，`cp -a` 加三次快照 | 243，cp 与 python | 共用地图树（带 sha256） | `maps/` 副本（7 个文件，1,426,578,580 字节） | 共用树变了；副本不等 | 副本保留 | 是 | 走了 |
| 7 | taskb 段 `:117`，Task B 复制件 | 243，python | 分片清单、清单、`dbroot`、Task B 配置 | `task_b/`（`dev_anchors.csv` 等） | 录制集合与清单不符；录制数不符；读库出错 | `task_b/` 部分写出；没有完成标记 | 有部分输出而无完成标记时停下 | 走了 |
| 8 | taskd 段 `:128`，Task D 复制件 | 243，python | `task_b` 的 csv 与 run_result 计数、`dbroot` | `rows/rows.cbound.json`（转换清单）、`smoke.cbound.json` | 行数不符；读库时逐锚点核对不符 | 同上 | 同上 | 走了 |
| 9 | readers 段 `:141`，`readers_done.py` 依次跑枚举器与转换 | 243，readers_done 的 python 起两个子进程 | `dbroot`、分片清单、Task B 源与配置、转换清单、地图副本 | `enum/independent.json`、`out/`（场景）、`run/readers_done.json` 回执 | 任一读者非零退出；清单字节在读取中被改 | 部分场景；没有回执，所以不能删除 | 有部分输出而无完成标记时停下（转换入口拒绝非空输出目录） | 走了 |
| 10 | coverage 段 `:160`，`coverage_v1.py` | 243，python | 转换清单与枚举器输出 | `run/coverage.out`（比较器回执）、`identity_sha256.txt` | 遗漏、多余、重复或次序不同 | 无 | 是 | 走了；N8 被拒也走了 |
| 11 | sums 段 `:170` | 243，sha256sum | `out/` | `run/scene_sums.txt` | 场景数不等于转换行数 | 无 | 是 | 走了 |
| 12 | delchk 段 `:179`，`cl965_delete_extracted.py --check-only` | 243，python | 回执、删除清单、压缩包目录状态 | `run/delete_check.json`；删除 0 个文件 | 回执摘要与清单不符（退出码 3）、路径越界 | 无 | 是 | 走了；N9 被拒也走了 |
| 12′ | 真正删除（去掉 `--check-only`） | 243 | 同上 | 删掉本批 .db | 同上 | 删错不可收回 | 否 | **没走**：7b 批准不含删除，另须裁定 |
| 13 | after 段 `:188` | 243，python | 共用地图树 | `maps_after.out`、`newer_after.txt` | 共用树在作业期间变了 | 无 | 是 | 走了 |
| 14 | 启动 `launch_241_v2.sh.in:27`、`:43` | 241，SSH 会话里的 bash；作业脱离会话 | 载荷 | 根目录、`inputs/` | 根目录已存在；载荷摘要不符 | 无 | 续跑模式 | 新建走了（#6183，用 v1 模板）；全部完成后的续跑走了（#6186，用 v2 模板）；部分状态停点没在 241 走 |
| 15 | pull 段 `pb241_job.sh:47`，rsync（243 侧 nice 与 ionice） | 241 的 rsync，经 id_pull243 连到 243 | 243 上的 `out/`、`rows/`、`run/scene_sums.txt` 与身份摘要 | `scenes/`、`from243/` | rsync 失败；摘要或文件数不符 | 部分文件；没有完成标记 | 有部分输出而无完成标记时停下 | 走了：57 个文件全部 OK |
| 16 | plan 段 `:67`，`pb_make_plan.py` | 241，python | 转换清单、场景摘要、CL133 计划（d64482cc） | `inputs/plan/` 下 manifest 与 plan_a/b | 名字与摘要不符、键重复 | 无 | 是 | 走了：manifest 摘要 f008007e，等于 CL968 的 manifest_s07.json |
| 17 | c0 段 `:73` | 241，sha256sum | CL133 代码 13 个文件 | `c0.out` | 任一文件摘要不符 | 无 | 每次都跑 | 走了 |
| 18 | builda、buildb 段 `:76`–`:91`，`run_cl133_b1.py`（绑定写入器） | 241，python，单进程，CPU | 场景、计划、写入器 | `h5/`、`h5_b/` | 写入器返回非零 | 部分 H5，没有完成标记 | 有部分输出时停下；故障修好后同机整份重建（性质 7） | 走了：各 18.9 秒、18.7 秒 |
| 19 | bytes 段 `:93` | 241，sha256sum 与 cmp | 两份 H5 目录 | `bytes.out` | 0.h5 或 provenance 不同 | 无 | 是 | 走了；N10 被拒也走了 |
| 20 | elig 段 `:107`，`protected_eligibility.py`（不改） | 241，python；登记的两份源文件经环境变量传入，在进程内核摘要 | 转换清单、场景摘要、场景、h5/0.h5、身份摘要 | `safe/safe_keys.json`（只有 key 与 qualified）、`elig.out`（只有计数） | H5 摘要不等于写死的 1033df33；身份投影不符；位差不为 0 | 无投影 | 是 | 走了；N11 被拒也走了。**正式构建的 H5 必然不同，此步会拒，见报告** |

本次演练没有走到的：
- 用真清单做第一步；
- 清单怎么到 243：现在的办法是放进启动脚本的载荷，副本会留在本机 `ssh_log\NNNN\request.txt` 和 243 的 `inputs/list.csv`；
- 正式根目录：241 是 `/home/thsxw/cl999_heldout_build`（补充 01 第 1 项），243 的正式根目录还没给；
- 真正删除（第 12′ 步）；
- 241 上部分状态的停点（全部完成后的续跑走了，#6186）；
- 构建后实际输入清单摘要的追加。候选是 `allow/extracted_paths.txt`、`rows/rows.cbound.json` 与 `run/scene_sums.txt` 的摘要，要定哪一份；
- 批准记录第 5 节要求报 20 个名字与获批录制的重合个数，本派发没有这一项；
- 前向与账本，不在本件范围。
