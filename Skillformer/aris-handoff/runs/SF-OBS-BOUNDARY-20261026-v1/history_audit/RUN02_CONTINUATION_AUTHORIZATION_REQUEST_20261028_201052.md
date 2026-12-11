# run02 续跑执行授权申请（待用户明确批准）

记录时间：2026-10-28 20:10:52，北京时间。当前 policy 继续上锁。本文件本身不是执行批准。

## 1. 已决定的门槛与证据

- 用户已批准修改 H2c-0 门槛：退出码 0、stderr 空、db_files=64；db_bytes 只记录。
- 直接沿用已完成的 census：64 个 DB、14,351,183,872 B；不重跑 H2c-0，不重扫 H1′/H1b′。
- 旧门槛 FAIL 与停机记录保留；新门槛验收单独记录，不能覆盖旧证据。
- 决定：`AMENDMENT_DECISION_20261028_201052_census_gate.json`，SHA-256 `69b15f6fc89a1d16b72f2df9142bfc4cfedb0bd0998fd0cf3e419116eef02157`。
- 修订合同：`RUN02_CONTRACT_20261028_201052_r1.md`，SHA-256 `35382b9523704c5f09a431b2549be155b00a7d53bb76f719fd0c733df7847069`；固定副本 `RUN02_CONTRACT.md` 相同。
- 工具、两份配置、第 4/6 节命令全部不变。

## 2. 请求的新时间范围

**从用户明确批准并记录新版 policy 时起，到 2026-10-28 23:00:00（北京时间，UTC+08:00）止。**

此截止时间覆盖下列两次读取及后续本地步骤，待批准后才生效；不是继续使用旧的 22:17:30 授权，也不是现在自动开放权限。不会因晚批准或编码耗时而自动顺延。开始下一读取前要给其完整 1,800 s 及 5 s 终止宽限留足时间；来不及则停下。截止时仍未完成的工作停止，保存状态并上锁，等待新批准。

## 3. 两条原命令（按顺序，各执行一次）

执行位置：这台 Windows 电脑的 Ubuntu-22.04 WSL。本次只读本机 mini 的编号列、`log.logfile` 和必要普通表 schema，并读取已经生成的 run02 hits；不重新读主项目树或 R2。

mini：`/home/thsxw/Wayformer-Nuplan-dataset/nuplan-v1.1/mini`。
已有输出与新输出：`D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\history_audit\run02`。

### H2c：主项目树编号映射

命令记录 `aris-handoff/tools/run02_commands_20261028/H2c.sh`，SHA-256 `566498d7401f20cee84c3309f63217bcad2c6889a1731aba2b11f1c1e6bbf581`。记录不是新代码，原位保留。

```text
MSYS_NO_PATHCONV=1 wsl.exe -e bash -c 'M=/home/thsxw/Wayformer-Nuplan-dataset/nuplan-v1.1/mini; O=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run02; [ -L "$M" ] && exit 11; [ -d "$O" ] || exit 10; cd "$O" || exit 10; for f in map map.stdout.json map.stderr.txt; do [ -e "$f" ] && exit 9; done; timeout --signal=TERM --kill-after=5s 1800s nice -n 19 ionice -c3 /usr/bin/python3 -I -S -B - mini-map --config /mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/audit_config_v7.json --config-sha256 a8f60e1253c691719d85780a68f219ed7fdf738c35991ee266878c7584182c42 --mini-root "$M" --hits "$O/scan/hits.jsonl" --out "$O/map" --tool-sha256 f6e6b32e44f341fe06aebdc035bbe04c05bb25c4f7aa3183e880855fcb68ae09 < /mnt/d/Codex/Skillformer/aris-handoff/tools/history_audit_v2.py > map.stdout.json 2> map.stderr.txt'
```

### H2c-b：R2 编号映射

只在 H2c 通过修订合同第 5 节门槛后运行。命令记录 `aris-handoff/tools/run02_commands_20261028/H2c-b.sh`，SHA-256 `e6b27ff5b59a5118d7148da37706863153582592ac9012deca92aa449bd5df52`。

```text
MSYS_NO_PATHCONV=1 wsl.exe -e bash -c 'M=/home/thsxw/Wayformer-Nuplan-dataset/nuplan-v1.1/mini; O=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run02/r2; [ -L "$M" ] && exit 11; [ -d "$O" ] || exit 10; cd "$O" || exit 10; for f in map map.stdout.json map.stderr.txt; do [ -e "$f" ] && exit 9; done; timeout --signal=TERM --kill-after=5s 1800s nice -n 19 ionice -c3 /usr/bin/python3 -I -S -B - mini-map --config /mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/audit_config_v7_r2.json --config-sha256 8d535d170dabe6cd0ff1c28bfda64d9724eed5b03253e020c05eab796f344553 --mini-root "$M" --hits "$O/scan/hits.jsonl" --out "$O/map" --tool-sha256 f6e6b32e44f341fe06aebdc035bbe04c05bb25c4f7aa3183e880855fcb68ae09 < /mnt/d/Codex/Skillformer/aris-handoff/tools/history_audit_v2.py > map.stdout.json 2> map.stderr.txt'
```

每次仍限 1,800 s、8,192 MiB；低优先级、串行、失败停止，不重试、不放宽。两次读取最多合计约 60 分钟，加各 5 s 终止宽限。Budget 按每个 DB 完成后检查进程 rchar 增量，可能多读当前 DB 后退出 2；外部超时通常退出 124。两种情况都停止。

执行前核对第 0 节绑定哈希与已有验收记录，并确认两个 map 目录及对应 stdout/stderr 尚不存在；已有 scan 与 census 保留，不再要求整个 run02 为空。每一步前检查有效 policy，结束后验收；两条读取完成或任一步停止后立即关闭这两条原始数据读取权限。

## 4. 随后请求授权的本地步骤（依次且有条件）

1. 两次映射均验收通过且读取权限关闭后，严格按交接文件第 7 节编写 C1–C3 核对脚本及合成测试。只新增带版本号的两个脚本；不得修改已复审工具或配置。
2. 在 Windows 与 WSL 跑合成测试，并进行最多两轮 fresh 独立复审，保存完整审阅记录；同模型家族须标 provisional。第二轮仍 BLOCK 就停。
3. **复审 PASS 且脚本哈希冻结之后**，才运行修订合同第 6 节原命令 H3′、H3b′，每一步验收后再往下；PASS 之前不运行两次分级，不打开任何 grade 输出（包括旧 run01）。
4. 按第 6 节原合并命令合并；运行已冻结 checker，完成 C1–C5 和合并验收；核对不一致或执行失败即停，不自动重试。checker 的确切命令、输入 SHA 和自身 SHA 须在运行前记录进 policy/tracker。
5. 写本地审计报告、更新 tracker/MANIFEST/events 与修订请求；保留不完整、负面结果与历史排除。报告后停下来交用户决定。

后续本地步骤只处理 run02 审计输出、合同绑定的本地参考文件和合成临时数据。两次读取后保持原始数据读权关闭；每个本地执行步骤再记录其相应的有限权限，全部完成、失败或到期后关闭。

范围不包含服务器、GPU、B 数据（B 是留作正式测试的 91 个候选父日志）、解压、缓存初始化、角色冻结或正式实验，也不手动打开历史结果表。R2 cache 登记及完整读取/行数条件沿用已批准规则，无须再次批准。

## 5. 请用户确认

是否批准在 **2026-10-28 23:00:00（北京时间）前**，按上述固定命令先执行 H2c、H2c-b，再依上述门槛完成本地编码、双平台合成测试、最多两轮复审，以及 PASS 后的分级、合并、核对和报告；并确认自 19:51 以来主项目树、R2 与 mini 没有写入、接下来两次读取期间仍无写入，现在适合低优先级读盘？

本次请求来自用户本轮明确要求“再向我请求……执行授权”；规则变更决定没有被当作读取批准。
