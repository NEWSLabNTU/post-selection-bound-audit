# 补充 CL1017-25：服务器上的删除规矩 [C01]

Tier 1 - 判错的代价是服务器上把不该删的文件永久删掉；恢复途径：按这条规矩删除之前必须有负责人的原话 [N01]。
Action: none

写于 2026-12-12 14:14，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP17_TRIGGERS_RECORD_20261212.md` 的「MTR WOMD（241）」会话 [C01]。

- **先说明：** 139 上 07 噪声段四段本地副本的删除，负责人 13:09 批准过，你是照批准做的，没有越权 [C02]。统筹之前没查到这次批准，错在统筹。
- **从现在起，任何服务器上的删除都要满足两条：**
  1. 有负责人的原话，原话里写明主机和路径。只说"本机""本地"、没写主机的，不算批准删除服务器上的文件 [C03]。
  2. 删除前，把这句原话和它的出处写进删除记录 [N01]。
- **执行方式不变：** 照 13:09 那次附的做法办。先列清单存档；每个文件的 NAS 副本 sha256 都一致才删，有一个对不上就整批不删；只按清单逐个文件删，不用通配符，不删目录；删完再复核 NAS 副本 [C02]。
- 这条规矩只管以后的删除，不追溯已经做完的删除，正在跑的任务也都不动 [N01]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP17_TRIGGERS_RECORD_20261212.md | b85feabf3febe12c386699161df90f1d4db0f33858c207e1e9508eac2d37ead9
C02 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261212_1413_139_DELETE_CORRECTION.md | 4 | contains "批准，但是注意不要删错了"
C03 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261212_1413_139_DELETE_CORRECTION.md | 5 | contains "以后服务器上的删除要有我写明主机和路径的原话"
N01 | nocode | coordinator's standing rule for server deletions
```
