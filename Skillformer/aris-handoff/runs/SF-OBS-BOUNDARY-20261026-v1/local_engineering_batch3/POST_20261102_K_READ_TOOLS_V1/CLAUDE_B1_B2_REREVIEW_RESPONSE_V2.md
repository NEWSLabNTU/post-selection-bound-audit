VERDICT: PASS（B1、B2 已关闭，无新的 blocking）

本 PASS 只针对工具交付，不授权读取一、读取二或任何服务器动作。两次真实读取都属于第 3 级，各自要用户单独批准；批准前还要交付 runner、gate 和执行请求，并做一次复审。

原回复 SHA 已核对：`9c9d57ff0989a2c3375ea7738fe0be85fadf8ca2c15c57db7548d52c275863d8`。本轮新增的 6 个原件 SHA 都与请求一致。旧的 reader v1、adapter v1、bridge v2、assembler v1、certificate v1 都没有改动。

## B1：CLOSED

- reader v1→v2 的 diff 只改了三处：action schema 名、`max_seconds` 21,600、`max_db_files` 4,096、`max_timeline_rows` 20,000,000（后三项同属上限这一处）。读取规则、只读方式、身份绑定和 D4 门禁一行都没变。
- **用真实范围验证。** 我没有沿用 Codex 测试里的合成尺寸，而是用冻结 stat report 里真实的 352 个父日志、3,295 个服务器 DB 路径、大小和 mtime 构造了 spec（`9af86641…74fe`），在 WSL 里用 `sf_server_cu128` 的 python 跑真实 CLI：
  - reader v2 停在第一个 DB 的 `lstat`（`[Errno 2] No such file`，本机没有 `/mnt/disk1`），exit 2，没有被任何上限拒绝；
  - 对照组：把同一 spec 改成 v1 的 schema 和上限后跑 reader v1，按预期报 `DB file scope differs`。
- 修复报告写明，真实运行要先按 SANITY_FIRST 用少量父日志测速，再按实测速率申请全量时间。

## B2：CLOSED

- 新的 `formal_lidar_proxy_build_v1.py` 做了以下几件事：
  - 用固定 SHA 的 adapter v1 鉴别 D2 报告；
  - 用固定 SHA 的 certificate v1 重放原 action，要求结果和提供的 certificate 逐字节相同；
  - 用 filter v4 逐网格重算判定，并核对 `lidar_decision_sha256`；
  - anchor 从 D2 原样复制，如实声明 `server_file_read=true`、`array_read=false`、`exclusion_file_read=false`；
  - 最后再交给 v1 的 `_validate_source` 做全部行和覆盖检查。
- bridge v3 新增的 `D2_AUTHENTICATED_METADATA_LIDAR_PROXY_V1` 模式只允许 `LIDAR_PROXY` 使用。D1 来源仍然只限 `FULL_TIME_RULE`。
- **全量真实时间线验证。** 我对全部 307 个冻结 D0/V0 父日志，在 4 个真实固定 timeline 上依次跑了：真实 certificate（0.8 s，exit 0）→ 按 certificate 网格构造的合成 D2（167,476 行）→ 真实 builder（2.6 s，exit 0）→ bridge v3 `LIDAR_PROXY`（1.3 s，exit 0）。结果：
  - 输出 167,476 行，其中 138,706 行合格；
  - anchor 全部来自 D2；
  - 判定 SHA 全部和 certificate 一致。
- 反例：D2 少一个网格时，builder exit 2（`D2 and certificate grids differ`）；把 proxy 来源用在 `FULL_TIME_RULE` 上，bridge exit 2。
- 正例测试改成两侧都由真实工具生成：D2 → adapter/builder → bridge v3 两次组装 → comparator v2。

## Non-blocking（只登记）

1. builder 通过 `import formal_anchor_inventory_assemble_v3` 按目录导入 bridge，没有像 adapter 和 certificate 那样固定 SHA。它和 builder 放在同一个已交付目录里，影响小。以后做 runner 时，建议把 bridge 的 SHA 也列进执行请求。
2. 上轮的 non-blocking 1–5 仍然有效。其中第 1 项（runner/gate/请求尚未交付、还不能走到 SSH 边界）是真实运行前必须补上的。
3. `run_synthetic_tests_v2.ps1` 仍然调用 PATH 上的 `python`。

## 实际运行

- `python -B -m unittest -v test_k_read_tools_v2.py`（Windows Python 3.9）：9/9 OK，exit 0。
- 我的走查脚本 `r190.py`（Windows Python 3.9 `-I -B`）：certificate、builder 和 bridge v3 的 CLI 都 exit 0，两个反例都 exit 2。
- WSL `sf_server_cu128` python `-I -B`：用真实范围 spec 跑 reader v2，exit 2，停在第一次 `lstat`；reader v1 对照组 exit 2，被上限拒绝。
- 临时文件都放在我的 scratchpad 和 WSL `/tmp` 里，`/tmp` 下的已删除。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。作者是 Codex，属于 cross-family。会话不是 fresh，延续上一轮审查的同一 Claude 会话。

**没有做：** 没有连接服务器，没有读真实 DB、数组或排除文件。stat report、parents CSV 和固定 timeline 都是已存的本地元数据。没有改 policy，没有用 GPU，也没有运行 K、A4 或训练。
