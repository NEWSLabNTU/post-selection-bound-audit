# EVIDENCE CL1020：MTR nuPlan 07、08 自动续训要留下的证据 [C01]

Tier 2 - 判错的代价是续训后说不清从哪个检查点、为什么续；恢复途径：看守在续之前写运行记录，原检查点只读 [C01]。
Action: none

写于 2026-12-12 15:13，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

| 用途 | 证据 | 由谁写 | 只在何时能取 | 状态 |
|---|---|---|---|---|
| 附录逐颗写尝试谱系 | RESUME_RECORD.jsonl 每次续的停因、证据摘要、起点、归档证明 [C02] | 看守，续之前写 | 续之前 | 运行自带 |
| 续训从对的检查点接上 | 第一步的轮次与步数，对起点比 [C03] | 看守 | 新尝试第一步 | 运行自带 |
| 新尝试的科学绑定不变 | 派生程序用入口自己的函数重算绑定，不同就停 [C04] | 派生程序 | 派生时 | 运行自带 |
| 登记件不改、只追加尝试号 | 入口补丁只认追加尝试号的续件 [C05] | 入口 | 启动时 | 运行自带 |
| 卡型不变 | 事实件里的卡号与启动器相同 [C06] | 看守 W1 | 启动时 | 运行自带 |

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\auto_resume_142.py | 594409ad4d83473246a385f4b4fbb52227a39127bab90a124f99cac2f954736a
C02 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\auto_resume_142.py | 311 | contains "stop_cause_before_resume"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\auto_resume_142.py | 344 | contains "good = r['epoch'] == origin['epoch'] + 1"
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\derive_resume.py | decde9e5984f99ff6728e0d42b31c409dce6f625f8129dce162c4b959b08ab3e
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\mtr_runtime.py | 79049d728e6cbf13a0a49c5eb5dff508016b128c1a35cf2863b4416f2d09514a
C06 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\records\check_real_facts_out.txt | regex "paths_equal_config": true | exactly 2
N01 | nocode | coordinator's evidence inventory
```
