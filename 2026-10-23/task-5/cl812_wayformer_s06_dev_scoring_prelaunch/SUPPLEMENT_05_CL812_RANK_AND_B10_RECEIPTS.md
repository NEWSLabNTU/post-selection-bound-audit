# CL812 补充 05：名次检查与 B10 同步门回执的来源、格式与演练用构造回执

Tier 1 - 写错的代价是入口在打开前核的回执格式与 CL807 真实写出的不一致，到真实访问时才发现前置核对过不了或核了错的东西；恢复途径是本补充把回执格式绑到 CL807 写回执的代码行，演练用构造回执照此格式。本补充不涉及标签读取。
Action: run [cl807_wayformer_noise_production/code/run_cl807.py]
写于 2026-11-30 23:59，审查会话“Wayformer装批修订审查(2)”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：CL812 执行会话（最近收到补充 04 [C02]）。

## 1 真实回执还没有

- 20261006 的名次检查与 B10 同步门由 CL807 写出，代码是 `run_cl807.py` 的 access 阶段 [C03][C04]。
- CL807 目前还在 CPU 阶段：142 上最近一次只读回执里，CPU 作业仍未退出 [C05]。access 阶段尚未运行，两份真实回执都不存在，所以本轮没有路径和摘要可给。
- 真实回执产出后，我在放行记录里绑定它们的路径与摘要。入口把这两项作为参数接收（路径加摘要），不写死。

## 2 回执的格式（照 CL807 代码）

**两份回执的位置与公共字段：**
- 都由同一个函数写出，位置是 CL807 工作根下的 `records/production_B10.json` 与 `records/production_RANK.json` [C06]。
- 字段：`gate`、`status='pass'`、`binding`（含种子与检查点摘要）、`window_set_sha256`、`scope`、`evidence` [C07]。

**各自的 evidence：**
- B10 的 evidence 含 `informative`（有信息的置换条数）、`order_sha256`、`raw_sha256` [C08]。
- RANK 的 evidence 是按动作种类的计数 [C09]，覆盖 production 范围的全部窗。

**为什么不另核“通过与否”：**
- 名次检查在任一动作的重建输入摘要不符时直接报错，不写回执 [C10]。
- B10 在没有任何有信息的置换时直接报错，同样不写回执 [C11]。
- 所以回执存在，就意味着该门通过。

**入口打开前对两份回执至少核这几项：**
- 文件摘要等于参数给的摘要；
- `gate` 分别为 `B10` 与 `RANK`；
- `status` 为 `pass`，`scope` 为 `production`；
- `binding` 的种子为 20261006，检查点摘要等于正式账本头部记录的检查点摘要；
- `window_set_sha256` 等于按 CL807 的定义 [C12] 对本次正式账本全部窗号算出的值。

## 3 演练用回执

- 在一次性根目录里，按第 2 节的字段构造两份回执，绑定演练所用的正式账本（四窗或 20261006 完整账本），文件内标明“构造，只供演练”。做法与补充 01、04 构造处置记录和 F3 回执相同。
- `window_set_sha256` 用 CL807 的同一函数计算，不另写一份。
- 必须失败的情形，每种单改一个字段：
  - `scope` 为 `rehearsal`；
  - 种子不是 20261006；
  - 检查点摘要不符；
  - `window_set_sha256` 不符；
  - 文件摘要与参数不符。

## 4 其余不变

派发 r2 与补充 01–04 的其余约束、验收、停止条件不变。继续构建两入口与验收计划。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\SUPPLEMENT_04_CL812_PROPERTY9_SPLIT_AND_F3_RECEIPT.md | 7a155aa56b8f64f6bbc9df51ce31c0048586505ed44ffe19b1edbd5065e05aa8
C03 | sha | T5\cl807_wayformer_noise_production\code\run_cl807.py | 1d3daf719b049ca00a2ce4dfeab642dca78d9d352cfec52b8e2d24a4a360c057
C04 | line | T5\cl807_wayformer_noise_production\code\run_cl807.py | 33 | contains "ACCESS_GATES = ('B10', 'RANK')"
C05 | output | T5\cl807_wayformer_noise_production\records\CL807_S3_CPU_TERMINAL_04_RAW.txt | regex "terminal_exit": null | exactly 1
C06 | line | T5\cl807_wayformer_noise_production\code\run_cl807.py | 120 | contains "json_new(self.records / f'{scope}_{name}.json', data)"
C07 | line | T5\cl807_wayformer_noise_production\code\run_cl807.py | 119 | contains "data = dict(gate=name, status='pass', binding=self.binding, window_set_sha256=ws, scope=scope, evidence=info)"
C08 | line | T5\cl807_wayformer_noise_production\code\run_cl807.py | 310 | contains "self.gate('B10', dict(informative=result['informative'], order_sha256=self.manifest['b10_orders_sha256'],"
C09 | line | T5\cl807_wayformer_noise_production\code\run_cl807.py | 316 | contains "self.gate('RANK', dict(types), scope)"
C10 | line | T5\cl807_wayformer_noise_production\code\cl807_gpu.py | 147 | contains "reconstructed input SHA differs"
C11 | line | T5\cl807_wayformer_noise_production\code\cl807_gpu.py | 246 | contains "need(any(row['informative'] for row in results), 'B10 checkpoint has no informative order')"
C12 | line | T5\cl807_wayformer_noise_production\code\run_cl807.py | 106 | contains "self.all_sha = digest(canonical(list(self.wids)))"
C13 | exec | T5\cl807_wayformer_noise_production\code\run_cl807.py | 1d3daf719b049ca00a2ce4dfeab642dca78d9d352cfec52b8e2d24a4a360c057
```
