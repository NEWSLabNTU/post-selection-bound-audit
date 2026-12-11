# 091 后规模化准备：参数与边界核对 v1

状态：本地静态核对和合成测试记录；不是自审结论，不是服务器执行授权。

## 1. 全量 stat 请求的来源与计数

`build_full_stat_request_v1.py`（SHA `cae4d27812abef8f321099e1903791b9f24603ed2b345d74b50dd556f9fb5ac1`）只读以下已保存文本证据：

- 冻结 `parents.csv`：`ff525b696b2e1cae5876a0576ba560f8c578712e47b5f44ac4bcf67b1424b4ca`；
- capture 1–4：`9188c1516e122c675e8316bce16dab208bba5ff6f16dc84da47bb2e5be108f67`、`8d5e4dd6cd8fd506677ce42881b6f75751e9e55d23c18926c76cb5d771a85eba`、`d79eda1069980a6ff8f0a2b9ffb8d70f8f421649cb23a94589e110bcb50ee5da`、`b4ef3c41efb5e53b7ababc7bed5086c615fb9dda08871c826957f2a722daa4c8`；
- 已保存地图报告：`6d153b1032fd603884385a137c4e53f949f8818a7dfa617812ef5059f9efa30d`。

生成的 `FULL_STAT_REQUEST_V3_20261031.json` 为 canonical JSON，650,308 B，SHA `098d537442ecb117abe9461a546e59bff1049a0f552d6a4aebd6374c22c01647`。本地构建审计 `FULL_STAT_REQUEST_BUILD_AUDIT_V1_20261031.json`（SHA `5f8094ce286c77cd046f0062c0e2f841bf63b9385e4d66dbe1cc92794a275d7f`）核对：

- 冻结全集 443 个父日志；请求只选 D0 174、V0 133、A 45，共 352；B 为 0；
- 城市计数 Boston 71、Las Vegas 104、Pittsburgh 85、Singapore 92；
- 3,295 个 DB 路径，路径全局唯一；每个父日志路径已排序，分片数与冻结表 `db_shards` 相等；
- 历史 DB 大小合计 335,370,305,536 B；4 个 GPKG 合计 1,282,191,360 B；
- 请求未读取 DB 或地图内容，也未连接服务器。

## 2. `stat_parent_shards_v3.py` 参数核对

工具 SHA：`19f4238a5b6e62d0206ce92bd97e068b37063ab39e493c89f59ebc1974e66009`。

- CLI 明确只接受 `REQUEST REQUEST_SHA256` 两个参数；`full_stat_execute_v1.sh` 恰好传入这两个参数。
- 请求字段集合严格等于 `{schema, contract_id, parents_csv, parents, map_files}`，生成 JSON 与之相等；schema 为 `skillformer_parent_shard_stat_request_v3`。
- request 必须位于本线 `WORK_ROOT`，普通文件、单硬链接、≤16 MiB、SHA 精确且 canonical；服务器上传脚本将其固定为 mode 400、单硬链接。
- helper `formal_frozen_parents_v1.py` 与 stat 工具同目录，SHA `fd4dd9f0fa9abf2055d28f546df89542a57c521929e394d96514f893cc2f7377`。它在任何 DB/map identity 操作前核对 frozen parents.csv 的 SHA、角色、archive、city 和分片数。
- 父日志角色只允许 D0/V0/A；B 会拒绝。DB basename、archive 目录、`.db` 后缀、固定大小和父日志前缀均被核对。
- map 行要求固定 location/version/path/大小/批准 SHA；工具不重新散列 GPKG 内容。
- 实际 identity 操作为固定路径上的 `realpath/lstat`；不 `open` DB/GPKG、不列目录。报告明确写 `data_opened=false`、`map_content_opened=false`、`directory_listed=false`。
- stdout 是 canonical report；执行器逐父日志和逐文件比较固定路径/大小，不只比较总数。

## 3. 上传与调用参数核对

- 三个工具上传到同一个**新目录** `tools_post091_v1`，prepare/finalize 分开；只写 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1`。
- 工具和 request 的 finalize 都先核对完整 SHA、非符号链接、单硬链接，再设 mode 400；最终 stdout 再回读 SHA/nlink/mode。
- `scaleout_server_request_runner_v1.py` SHA `eec570b62df6d6bb7795f113f4b6eb22fd233de57519d34c114d99f3f78f9930`；复用冻结的 v3 raw-stdin/直接 argv 传输层（SHA `2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87`）。所有 Windows 子进程 `shell=False`。
- stat 的服务器 Python argv 明确含 `-E -s -B` 且不含 `-I`；`PATH=/usr/bin:/bin`，`PYTHONDONTWRITEBYTECODE=1`，外层 `nice -n 19`、`choom -n 1000`、`timeout -k 5 900`。
- map v4 本轮只上传、不执行。它的 CLI 是 `REQUEST REQUEST_SHA256 OUTPUT`，以后生成地图动作时必须传 `.json` 输出并另行批准；本请求没有暗含地图读取。
- 三个动作使用三个独立 policy 开关和新记录目录；full-stat 还要求工具上传与 request 上传状态均为 PASS。runner exit 0 仅表示传输/本地解析路径成功，最终仍需按请求文档逐项验收。

## 4. 本机 `-E -s -B` 拒绝路径启动检查

命令记录：`POST_REVIEW_091_REJECTION_STARTUP_CHECK_COMMAND_V1.sh`。它用与未来请求相同的 `nice → timeout → env -i → choom → Python -E -s -B` 结构，在本机 WSL 对 stat v3 和 map v4 各执行一次无参数拒绝路径，不连接服务器、不读数据集。

有效证据目录：`POST_REVIEW_091_REJECTION_STARTUP_CHECK_ATTEMPT1`。

- 解释器：`/home/thsxw/skillformer_envs/sf_server_cu128/bin/python`，CPython 3.9.25；
- stat v3：exit 2，usage refusal，helper import PASS，无 `ModuleNotFoundError`；
- map v4：exit 2，usage refusal，helper import PASS，无 `ModuleNotFoundError`；
- wrapper exit 0；summary SHA `aa23b69fa52a81ee080fffdd420f5faae6032c42d3ba28f39a77a645e2b47127`；
- 两个 stderr SHA 分别为 `6bcf8dc4efacac861ec682d0a574c2e078c3f5932028ab4e7e1f7975d5166612`、`8113bf52ae084191770e88a8aab76e7bdabfce9b497847909768ece483beedb1`。

第一次从受限沙箱启动 `wsl.exe` 在进入 WSL 前被 `WSL_E_ACCESS_DENIED` 拒绝，没有产生证据目录、没有执行工具。随后在已授权的本机 WSL 权限下只运行上述唯一有效检查；未连接服务器。

## 5. 静态检查结论

- runner、request builder、driver 和 driver tests 均可由 Python 解析；
- 6 个命令记录及合成测试命令记录均通过 `bash -n`；
- request JSON 可解析、canonical、SHA 与 runner 内置值一致；
- 脚本中服务器 Python 调用只出现 `-E -s -B`，没有 `-I`；
- 未来服务器动作仍全部锁定，尚未执行。
