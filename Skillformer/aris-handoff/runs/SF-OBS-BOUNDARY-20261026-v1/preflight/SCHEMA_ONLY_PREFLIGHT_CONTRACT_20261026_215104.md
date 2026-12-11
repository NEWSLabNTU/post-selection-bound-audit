# 实验室 DB schema-only 预检执行合同（待批准）

合同：`SF-OBS-BOUNDARY-20261026-v1`。状态：`LOCAL_IMPLEMENTED / REMOTE_EXECUTION_NOT_AUTHORIZED`。日期：2026-10-26。

## 目的

只确认一个既有 nuPlan DB 的 SQLite 普通表及字段结构，判断后续 anchor、历史输入和 mask 可用性预检应如何设计。该步骤不读取任何表数据行，不调用 nuPlan builder，不读取 future/label，不生成 map/cache，不训练模型。若数据库含视图、虚拟表或无法保守识别为普通表的对象，探针会在任何字段 introspection 前直接失败。

## 唯一目标

`/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_vegas_1/2021.05.13.17.53.42_veh-35_00005_00645.db`

该路径目前是唯一预声明候选；本地证据未保存它对应的 allowlist 明细行，因此合同不预先声称其成员资格。实际探针会在打开 DB 前读取五个固定登记 CSV，逐一核对已登记 SHA-256，将精确 `member_path`、登记字节数和 `recording_id` 绑定到该候选，并确认它恰好属于 train/development 之一且不属于 confirmation/sealed20。任一核验失败即不打开 DB。本次不枚举目录、不自行挑其它文件。

## 允许的数据库操作

- SQLite URI：`mode=ro&immutable=1`。
- `PRAGMA query_only=ON`、`temp_store=MEMORY`、`trusted_schema=OFF`。
- 受 SQLite authorizer 限制地查询 `sqlite_schema` 中 table/view 的名称、类型及受长度限制的 `CREATE SQL`，只允许读取 `sqlite_schema` 的 `type/name/sql` 字段。
- 先完整检查所有对象；发现 view 或其定义不能保守匹配普通 `CREATE TABLE` 即失败。只有全部对象通过后，才逐表调用直接、转义后的 `PRAGMA main.table_xinfo('...')`。
- 每次字段查询安装独立 authorizer，仅允许该表的 `table_xinfo` PRAGMA；任何业务表或影子表行读取均拒绝。
- 输出单行 JSON 到 SSH stdout；服务器不保存结果文件。

禁止 `SELECT COUNT(*)`、时间戳范围、token、轨迹、pose、future、label 或任意业务数据行查询。禁止加载 SQLite extension。

## 执行限界

- 全新脚本：`tools/lab_schema_only_probe_v2.py`；旧探针不复用。
- 单一显式 DB；脚本内置同一字面路径白名单，拒绝目录、通配符、`..` 别名、其它 DB、任一路径组件为 symlink 和越界路径。
- 登记输入固定为一次既有 registration run 的五个 CSV；每个文件一次性最多读取 8 MiB+1，并对同一份 bytes 做长度拒绝、硬编码 SHA-256 核对和最多 10,000 行解析。不会列目录。
- schema 上限：最多 128 个对象、每表 128 列、对象名 512 bytes、单条 CREATE SQL 65,536 bytes、最终 JSON 262,144 bytes；超限失败。
- `python3 -I -S -B -`，阻止 site 初始化并禁止 `.pyc`。
- `nice -n 19`、`ionice -c3`、单个 Python 探针 worker；SSH 与 `timeout` 另有监督进程。
- 内部 alarm 10 秒且覆盖登记核验、SQLite、JSON 序列化和 stdout flush；SQLite 另装 progress handler；外部 `timeout` 30 秒。超时或任何异常立即非零退出，不重试。
- 不运行 `find/sort`，不扫描项目或解压目录，不启动 nuPlan/map 代码，不接触 GPU。

## 无法完全消除的副作用

尽管 SQLite 以 immutable/read-only 打开且不创建 journal/WAL，读取仍可能引起内核 page cache 变化，挂载策略也可能更新文件 atime；SSH、`timeout` 与 Python 进程本身会占用少量 CPU、内存和磁盘读带宽。`nice`/`ionice` 只降低调度优先级，不构成资源配额或严格磁盘读取字节上限。因此这是“最小、限界、无显式远端写命令”，不是物理意义上的零干扰。

`immutable=1` 的前提是该提取 DB 在探针期间没有并发写入者，也没有需要处理的活动 journal/WAL。脚本在 DB 读取前后拒绝同名 `-journal/-wal/-shm` sidecar，并比较 device/inode/size/mtime；这些措施能发现一部分活动状态、替换或修改，但不能证明不存在瞬时原地修改或完全消除路径竞态。如另一主线可能修改该 DB，本命令不得执行。必须由用户事前批准。

## 计划命令（未执行）

```text
cmd.exe /d /c "type aris-handoff\tools\lab_schema_only_probe_v2.py | ssh.exe -T -o BatchMode=yes -o ConnectTimeout=10 -o StrictHostKeyChecking=yes -o ForwardAgent=no -o ClearAllForwardings=yes thsxw@10.4.42.243 timeout --signal=TERM --kill-after=2s 30s nice -n 19 ionice -c3 python3 -I -S -B - --timeout-seconds 10 --db /mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_vegas_1/2021.05.13.17.53.42_veh-35_00005_00645.db"
```

实际调用时由 Windows OpenSSH 传输脚本源码；不会在服务器落地脚本。stdout 若通过 schema 校验，将只保存到本地 handoff 的独立时间戳结果文件。仅当 SSH 返回 0 且 stdout 可解析为完整、受版本约束的 JSON 时才接受证据；空输出或截断输出均失败。Windows `type` 失败仍可能导致远端收到空 stdin，因此本地收集器必须同时验证 JSON，不能只看进程退出码。

## 放行条件

1. 本地单元测试通过。
2. fresh reviewer 确认无行数据读取、无隐式应用/cache 初始化、失败非零退出、范围严格限界。
3. 用户看到本合同后明确同意执行该唯一命令。

未同时满足三项时，远端执行保持关闭。
