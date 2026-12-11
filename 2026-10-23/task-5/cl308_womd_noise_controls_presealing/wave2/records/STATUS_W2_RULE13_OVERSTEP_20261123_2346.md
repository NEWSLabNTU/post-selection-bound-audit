# CL308 第二波：报告交叉核对里一次越界的工具调用（纪律第 13 条，停下报告）

写前读钟：2026-11-23 23:59（+08:00）。本文件不批准、不启动任何东西。

## 1 发现

- 代理调用扫描 `wave2/records/AGENT_SCAN_REPORT_XCHECK_OUTPUT.txt`（`b2c374346127178302572d99fe36ec93413bcd49e359de11ac181c582033f00e`）：`transcripts 45 calls {"Grep": 1, "Read": 887, "StructuredOutput": 45} outside 1`；`===== end rc 1 2026-11-23 23:57:05 +0800`。
- 工作流 `wf_26bd07ab-d6e`（报告草稿 `wave2/records/REPORT_CL308_WAVE2_DRAFT.md`（`8cac841500f2c981fb474ab3a0f36cf0f1cfbbc763e60dc0f74c11734cc42b66`） 的只读交叉核对，45 个代理）。每个提示原样带纪律第 13 条，并写明只准用 Read 读提示末尾点名的文件。

## 2 每一次越界（命令、范围、输出里出现了什么）

1. 代理记录 `agent-a252a75253539359d.jsonl`（`48e46370ec68b8b2ee15a9e3c4b89a0a3c627c00656b35157579d951178f3ae2`），扫描输出第 140 行：

```
OUTSIDE 2026-11-23T15:46:00.639Z Grep {"pattern": "placeholder", "path": "C:\\nonexistent"} result length 106
```

   - 命令：`Grep`，输入 `{"pattern": "placeholder", "path": "C:\\nonexistent"}`，时刻 2026-11-23T15:46:00.639Z。
   - 范围：该代理只准用 Read 读 14 个点名文件（提示里的 `TASK: section 6 of the draft (reader configuration for both waves, plan section 3.5, option two). For every table row check the path (composed from T in cl308_common.py and the plan) and the digest ag`）。这一次用了 Grep，路径不在点名文件里，而且不存在。
   - 输出（原样）：`Path does not exist: C:\nonexistent. Note: your current working directory is D:\Codex\NewsLab RTX5090\数据集.`
   - 输出里出现的只有：该路径不存在；本会话的工作目录路径。没有任何文件内容，也没有读到任何文件。

## 3 已做与未做

- 发现后停下：没有再运行任何代理或工作流；没有写改正后的报告生成脚本；没有生成或交付 `REPORT_CL308_WAVE2.md`。
- 该工作流的三个文件存入本机：`wave2/records/REPORT_W2_XCHECK_WORKFLOW_RESULT.json`（`fa74760790aa68a324f4805f0380d933dce3f2ac355c699d4742c57986b4c211`）；`wave2/records/REPORT_W2_XCHECK_WORKFLOW_JOURNAL.jsonl`（`d26f40ae9793f4bff8c4ce1ba8e66350487bb8dfcc2d09853bd6c858ab8fc8a7`）；`wave2/records/REPORT_W2_XCHECK_WORKFLOW_SCRIPT.js`（`c3ffdf77090dd569792f7fbb3110f7e29b53fb755f6c4772ac0168e1677f99c7`）。
- 报告草稿 `wave2/records/REPORT_CL308_WAVE2_DRAFT.md`（`8cac841500f2c981fb474ab3a0f36cf0f1cfbbc763e60dc0f74c11734cc42b66`） 在越界之前写成，不受影响；它还没有交付。交叉核对里反驳者确认成立的 32 条（不符或疑点），按视角：

| 视角 | 发现 | 经反驳者复查 | 成立 |
|---|---|---|---|
| times | 6 | 0 | — |
| archive-deploy | 7 | 3 | archive-deploy-2、archive-deploy-3 |
| gates | 7 | 3 | gates-1、gates-2、gates-3 |
| partitions-seal | 4 | 2 | partitions-seal-1、partitions-seal-2 |
| reader-config | 3 | 2 | reader-config-2 |
| events-tools-corrections | 10 | 5 | events-tools-corrections-1、events-tools-corrections-2、events-tools-corrections-3、events-tools-corrections-4、events-tools-corrections-5 |
| not-checked-notes-ssh | 14 | 7 | not-checked-notes-ssh-1、not-checked-notes-ssh-2、not-checked-notes-ssh-3、not-checked-notes-ssh-4、not-checked-notes-ssh-5、not-checked-notes-ssh-6、not-checked-notes-ssh-7 |
| obligations | 20 | 15 | obligations-1、obligations-2、obligations-3、obligations-4、obligations-5、obligations-6、obligations-8、obligations-11、obligations-13、obligations-14、obligations-16、obligations-17 |

- 这些成立的条目要在报告的下一版里改；草稿本身不改（另存新名）。越界那位代理的结论与其他代理一样，只作为线索，报告里的数都由脚本从文件读出。

## 4 请审查方裁定

1. 这一次越界是否需要登记。
2. 能否照第 3 节改出报告的下一版（新文件名），以及是否允许再用只读代理核对它。

纪律第 13 条（`D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md`（`e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`））：

> 13. **检索只在点名的范围内做。** 内容检索（`grep -r`、Grep、`find` 加内容匹配、任何递归读文件的工具）只对派发点名的文件和目录做；派发没有点名而你认为需要的，先停下问。不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做递归检索或遍历。交给子代理或工作流的提示里原样带上这一条。发现自己或代理越了范围：立即停下，列出每一次越界的命令、范围、输出里出现了什么，写进报告，由审查方裁定是否需要登记。
