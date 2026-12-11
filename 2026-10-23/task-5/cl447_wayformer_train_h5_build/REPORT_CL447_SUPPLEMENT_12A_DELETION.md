# CL447 补充 12 第 5 项：142 测试目录的删除记录

- 依据：`PROMPT_CL447_SUPPLEMENT_12.md`（`0c56fd439b983241d1ed872f43a512b1c601e93d9cf7aa986cf9ebd5e2465c9b`）第 5 项；`PROMPT_CL447_SUPPLEMENT_13A.md`（`b09a5eeb1d750cd29a7eeb61fbeb69516deeae19324f85de98ea920883c8322e`）第 1 条；**用户在对话里对“永久删除、不可恢复”的确认：“Yes, delete it”。**
- **状态：已删除。** `/tmp3/thsxw_wf/cl447_b142` 于 2026-11-22 17:13:15–17:13:20（142 时钟）删除，退出码 0，删后查为不存在。
- 取代关系：本文件只取代 `REPORT_CL447_SUPPLEMENT_12.md`（`67bf8e81e8d3d66b78eff68f4d5e5a3439155d17be98a5266e2fbb2a12b9d3e3`）中关于第 5 项的状态与第 8 节的“保留”，以及 `REPORT_CL447_SUPPLEMENT_13.md`（`5b58c466e74e7cc04fbcfaff48dc77d5be1af6b08c8ea3b2daff1e64d69d3afe`）第 7 节的“未执行”。两份原文件不改。补充 12 的最终报告与本文件合起来，就是 13A 要求的“取代删除前版”的交付。

## 1. 删除之前的核对

| 核对 | 比较了什么 | 结果 | 原始输出 |
|---|---|---|---|
| 本机归档与交付物 | `SHA256SUMS_SUPPLEMENT_12.txt`、`SHA256SUMS_SUPPLEMENT_13.txt` 列出的全部文件；归档可读 | 相等，rc 0 | `raw/s12a/local_check.txt` |
| 241 上取走的镜像 | 1,456 个输入文件逐个 SHA（17:10:34–17:11:39） | 相等 | `raw/s12a/c1_241.txt` |
| 目标身份 | 真实路径、属主 thsxw、inode 147849236、设备 2080；不是符号链接 | 相符 | `raw/s12a/c2_142.txt`；删除脚本内又核一次 |
| 内容未变 | 完整目录清单 1,680 项的 SHA | `7a044d362c33cdf9c3d9aa44480a2f878479a72d62ea6ba8178d5100bae0c394`，与已报告的相同 | 同上 |
| 没有牵连 | 别人的文件、目录内符号链接、其下挂载点 | 均为 0 | `raw/s12a/c2_142.txt` |
| 没有在用 | 本账号全部可读进程的 cwd、exe、fd、maps | 没有 | 同上 |
| 没有被引用 | `/tmp3/thsxw_wf`、`/home/thsxw/cl464`、`/home/thsxw/wf_train` 内的符号链接；CL471 两个代码目录内的 py、sh、json、yaml | 没有；别处没扫 | 同上 |

## 2. 删除前

```text
28717740032  /tmp3/thsxw_wf/cl447_b142            (du -sh: 27G)
28713926656  /tmp3/thsxw_wf/cl447_b142/mnt_disk1
    3727360  /tmp3/thsxw_wf/cl447_b142/runs
      77824  /tmp3/thsxw_wf/cl447_b142/tools
/tmp3 可用：4067414102016
```

- 完整目录：`raw/s12a/listing_at_deletion.tsv`，1,680 项，SHA-256 同上。
- 父目录 `/tmp3/thsxw_wf`：`cl447_b142 cl471 data ddptest dry gates pilot pilot2 pilot3 repack tools xfer`。

## 3. 命令

```text
timeout 240 rm -rf --one-file-system /tmp3/thsxw_wf/cl447_b142
```

路径是字面值，没有通配符。脚本 `remote/s12a_d1b_delete.sh`（`f6e6366b459475dc4eace1525ba294c3ddafc32527daa7254a8af66a5e79b050`），运行前记入 `FROZEN_SHA256SUMS_S12A.txt`。

第一版脚本 `remote/s12a_d1_delete.sh` 被本地 SSH 包装拒绝，没有发到 142：包装把 echo 里的标签 `rm rc=` 当成了一条越界的删除命令（`raw/s12a/d1_delete.txt`）。改法是另存新文件，只把这个标签改名；包装与删除命令都没有改。

## 4. 删除后

```text
ABSENT
ls: cannot access '/tmp3/thsxw_wf/cl447_b142': No such file or directory
du: cannot access '/tmp3/thsxw_wf/cl447_b142': No such file or directory
/tmp3 可用：4096131842048
```

- 父目录：`cl471 data ddptest dry gates pilot pilot2 pilot3 repack tools xfer`。只少了 `cl447_b142` 一项，其余各项在 `ls -la` 中的时间与链接数不变（只看了这一层）。
- 可用空间增加 28,717,740,032 B，恰等于删除前的 `du`。
- 目录外的 243 参照产物 `/tmp3/thsxw_wf/data/train-s02-batch-0001-wayformer-full-a2/`：删除后重算 5 个文件的 SHA（含 `0.h5`），全部相等（17:13:33–17:15:21，`raw/s12a/c3_142.txt`）。该目录里其余文件没有重算。
- CL471 的两个守护进程（297606、978136）仍在跑。
- 前后原始输出：`raw/s12a/d1b_delete.txt`。

## 5. 现在还留着什么

| 内容 | 位置 |
|---|---|
| 被删目录的工具、运行记录、候选除 H5 外的小文件 | 本机 `evidence/s12/cl447_b142_evidence.tar.gz`（`30a0c840390ceaaa2d5f3cb5b3547e83dc56a1ebcdb0df6d492cd2e3ed6a87c2`） |
| 输入镜像 1,456 个文件 | 241 `/mnt/evo/thsxw/cl447_s13/mnt_disk1/`；原件在 243 |
| 参照产物 | 142 `/tmp3/thsxw_wf/data/…`（未动）；241 `cl447_s13/reference/` 有比较所用 5 个文件的副本 |
| 142 建的候选 `0.h5`（`6c8732e064f4eb36f0fc42b1dcddb0076650c3557c6c23fc64e4230349a6415b`） | **已删，没有副本。** 补充 11、12 中要读它的检查，须先在 142 重建才能重跑 |
