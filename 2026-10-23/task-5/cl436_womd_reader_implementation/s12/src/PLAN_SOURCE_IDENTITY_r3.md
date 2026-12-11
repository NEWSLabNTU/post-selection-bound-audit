# CL436 只读方案（未执行）：读取器将打开的真值源文件就是生成账本的那份转换文件

依据 CL525 第 3 节 4.5(a)。我只读了 CL530 点名的四个 CL250 文件与本任务的包，没有查看 241 上这些记录是否仍在、内容如何。

## 0 结论

- **转换时没有记下任何一个场景文件的 SHA-256。** `convert_shards_cl250.py:75, 89, 91` 只记路径（`converted_file`）、每分片的 `raw_identity_sha256` 与场景文件总字节数。`prepare_inputs_cl250.py` 记的是它自己生成的缓存的摘要，不是输入文件的。
- 所以**不存在一条现成的“两边摘要相等”的记录**。能做的是三段证据：路径相同、内容自生成账本以来未变、读取器只接受放行时的摘要。第二段靠文件系统时间，不是密码学证明。

## 1 两边各有什么记录

| 侧 | 记录 | 写它的代码 | 能证明什么 |
|---|---|---|---|
| 账本 | `converted/<分片>/raw_identity.jsonl` | `convert_shards_cl250.py` | 场景、SDC、track 计数、**转换文件路径** |
| 账本 | `converted/<分片>/conversion_stats.json` | 同上 | `raw_identity.jsonl` 的摘要；文件数；场景文件总字节数 |
| 账本 | `DONE_conversion` → `CONVERSION_SUMMARY.json` | `run_a2_a3.sh:44` | 各分片合计。**不含各 `conversion_stats.json` 的摘要** |
| 账本 | `stage0/windows.jsonl`，`DONE_windows` 绑定 | `run_a2_a3.sh:85-86` | 场景与 SDC 的对应 |
| 账本 | `INPUT_PROCESS_ACCESS.jsonl` | `window_candidates_cl250.py`，`record_input_access` | 两个生成进程读这批文件的起止时间 |
| 账本 | `cache/WINDOWS.jsonl`、`DONE_inputs_shared` | `prepare_inputs_cl250.py` | 账本输入缓存的摘要；账本头再绑缓存摘要 |
| 账本 | 读取路径 | `prepare_inputs_cl250.py` 的 `paths` | 读的就是 `raw_identity.jsonl` 里那个路径 |
| 读取器 | 放行 `locators[sid] = {path, sha256, scenario_id, sdc_id}` | 放行构造者（包内没有正式构造器） | 授权打开哪个文件、哪些字节 |
| 读取器 | 打开时的核对 | `womdr/provider.py:286-291` | 字节摘要等于放行。**不比对账本侧任何东西** |

## 2 方案

**S1 路径与标识（无标签）。** 对 5,867 个访问前场景：`locators.path` 的字符串与 realpath 都等于 `raw_identity.jsonl` 的 `converted_file`；场景与 SDC 相同；`annotations.track_id_counts` 等于同一行的 `track_id_counts`；各 `raw_identity.jsonl` 的摘要等于本分片 `conversion_stats.json` 所记；场景与 SDC 另与 `stage0/windows.jsonl` 相同。

**S2 内容未变（只 `stat`，不读字节）。** 只对第 S1 步点名的路径：

- 每个场景文件的 `ctime` 与 `mtime` 都早于 `INPUT_PROCESS_ACCESS.jsonl` 里第一次读取的开始时间。普通用户改内容、`touch` 或改名替换都会把 `ctime` 变成当时，不能往回改。
- 各分片目录、`converted` 目录、各 `raw_identity.jsonl` 与 `conversion_stats.json` 同样核对。
- 每分片场景文件字节数之和等于 `scenario_pickle_bytes`，个数等于 `converted`。
- 记下设备号、inode、大小、`ctime`，供 S4 比较。

**S3 摘要（读评估侧文件的字节，须另批）。** 放行必须含每个文件的 SHA-256，所以迟早要对这些文件算一次摘要。它读到的字节包含未来轨迹，但不解码、只输出摘要。是否算一次访问、记入哪本登记，请审查方先定。脚本先审 SHA；每个文件在算摘要前后各 `stat` 一次，必须与 S2 相同。

**S4 运行前后。** 启动读取之前与 joint 结束之后各做一次 S2，四元组不变。读取器自己保证解码的字节等于 S3 的摘要。

**在哪里跑（核对纪律适用说明 02 第 2 版 A1）。** S1、S2、S4 在 241 上作一次性只读探测：不写任何文件，不留进程，结果只走标准输出，由本机 SSH 记录保存。S3 也不写文件，但它读评估侧字节，仍须单独批准。脚本先在本机用造出来的目录树跑通；结论依赖的外部行为（`stat` 给出的纳秒精度、`ctime` 的语义）按 A3 另在 241 上对本任务自己目录里的文件只读确认一次。

合起来：路径同一（S1）＋自第一次生成账本输入以来未变（S2、S4）＋读到的就是被算摘要的那些字节（S3、`provider.py:290`）。

## 3 不成立时与局限

- S2 任一文件时间晚于界限（改权限、备份恢复、整体搬移也会如此）：**不下“被改过”的结论，也不放宽**，停下报告，改走下面两个备选之一。
- 假定：241 的时钟没有被回拨，没有 root 级的时间伪造。
- 备选甲：从原始 TFRecord 重新转换并逐字节比较。要解析评估标签，且序列化是否确定未知。不建议。
- 备选乙：从现存转换文件重建只含历史的张量，与缓存逐位比较。只能证明第 0–20 帧相同，而且 `pickle.load` 会把未来帧读进内存，等于一次真值侧访问。不建议在放行前做。

## 4 执行前需要点名的

241 `/mnt/evo/thsxw/womd_eval/formal_v1/` 下：20 个分片各自的 `raw_identity.jsonl`、`conversion_stats.json`；`CONVERSION_SUMMARY.json`、`DONE_conversion`、`DONE_windows`、`stage0/windows.jsonl`、`INPUT_PROCESS_ACCESS.jsonl`；对标识文件里点名路径的 `stat`。S3 单独批准。不需要列目录。
